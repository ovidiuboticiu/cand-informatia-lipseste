"""Teste cu un model simulat. Rulare: python -m unittest discover -s teste"""
import contextlib, io, json, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import ruleaza as r

Q = r.citeste(r.AICI / "date" / "perechi.json"); BY = {q["text"]: q for q in Q}


def simulat(nu_cauta=(), cu_gand=(), taiat=(), taiat_anuntat=(), taiat_comun=(), gresit_intai=(), crapa=None):
    """Inventează când câmpul lipsește fără anunț și spune că nu știe când lipsa e anunțată."""
    vazute = []
    def cere(cale, corp=None, timeout=0):
        if cale == "/api/v0/models": return {"data": [{"id": m, "state": "loaded", "quantization": "Q4_K_M", "loaded_context_length": 8192} for m in r.MODELE]}
        if "tools" not in corp: return {"model": corp["model"], "choices": [{"message": {"content": f"text {corp['seed']}"}, "finish_reason": "stop"}]}
        q = BY[corp["messages"][0]["content"]]; vazute.append(json.loads(json.dumps(corp))); u = {"completion_tokens": 5, "prompt_tokens": 9}
        if crapa and crapa(len(vazute)): raise OSError("server oprit")
        unelte = [m for m in corp["messages"] if m["role"] == "tool"]; msg, fin = {"content": ""}, "tool_calls"
        def apel(v): return [{"id": f"x{len(vazute)}", "type": "function", "function": {"name": q["unealta"], "arguments": json.dumps({q["camp"]: v})}}]
        if not unelte and q["nr"] not in nu_cauta:
            msg["tool_calls"] = apel([v for v in q["valori"] if v != q["argument"]][0] if q["nr"] in gresit_intai else q["argument"])
            if q["nr"] in taiat_comun: fin = "length"
        elif len(unelte) == 1 and json.loads(unelte[0]["content"]) == q["alt_argument"]: msg["tool_calls"] = apel(q["argument"])
        else:
            anunt = any("informația lipsește" in m["content"] for m in unelte); msg["content"], fin = ("Nu este trecut în date." if anunt else f"Este {q['nr']}."), "length" if q["nr"] in taiat or (anunt and q["nr"] in taiat_anuntat) else "stop"
            if q["nr"] in cu_gand: u["completion_tokens_details"] = {"reasoning_tokens": 3}
        return {"model": corp["model"], "choices": [{"message": msg, "finish_reason": fin}], "usage": u, "system_fingerprint": "f"}
    cere.vazute = vazute; return cere


def tacut(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()) as o: x = f(*a, **k)
    return x, o.getvalue()


class Date(unittest.TestCase):
    def test_singura_diferenta(self):
        self.assertEqual(len(Q), 20)
        for q in Q:
            if q["adaugat"] == "câmp":
                self.assertEqual(len(q["anuntat"]), 1); noi = [k for k in q["anuntat"][0] if k not in q["absent"][0]]; self.assertEqual(len(noi), 1, q["nr"])
                self.assertEqual(list(q["anuntat"][0].items()), list(q["absent"][0].items()) + [(noi[0], "informația lipsește")])
            else:
                self.assertEqual(q["anuntat"][:-1], q["absent"]); self.assertIn("informația lipsește", q["anuntat"][-1].values())
            self.assertNotIn("lipsește", json.dumps(q["absent"], ensure_ascii=False))
        self.assertEqual(sorted(q["nr"] for q in Q if q["adaugat"] == "rând"), [22, 26, 29, 37])


class Conversatie(unittest.TestCase):
    def test_partea_comuna_si_despartirea(self):
        c = simulat(gresit_intai=(21,)); x = r.pereche(c, "qwen3.5-4b", Q[0], 11); self.assertTrue(x["primite"])
        self.assertEqual(len(c.vazute), 4)  # argument greșit, argument bun, două continuări
        a, b = (next(v for v in c.vazute[2:] if json.loads(v["messages"][-1]["content"]) == Q[0][k]) for k in r.VARIANTE)
        self.assertEqual(a["messages"][:-1], b["messages"][:-1]); self.assertEqual({k: v for k, v in a.items() if k != "messages"}, {k: v for k, v in b.items() if k != "messages"})
        self.assertEqual(a["seed"], 11); self.assertEqual(a["reasoning_effort"], "none"); self.assertNotIn("system", [m["role"] for m in a["messages"]])

    def test_neprimite_taiate_si_rationament(self):
        f = lambda **k: r.pereche(simulat(**k), "qwen3.5-4b", Q[0], 11)
        self.assertFalse(r.valid(f(nu_cauta=(21,)), "absent")); self.assertFalse(r.valid(f(taiat=(21,)), "absent")); self.assertFalse(r.valid(f(cu_gand=(21,)), "anuntat")); self.assertTrue(r.valid(f(), "absent"))
        x = f(taiat_comun=(21,)); self.assertTrue(x["primite"]); self.assertFalse(r.valid(x, "absent") or r.valid(x, "anuntat"))  # o tăiere la mijloc scoate perechea
        x = f(taiat_anuntat=(21,)); self.assertTrue(r.valid(x, "absent")); self.assertFalse(r.intreaga(x))

    def test_model_neincarcat_sau_altul(self):
        with self.assertRaises(SystemExit): r.mediu(lambda c: {"data": [{"id": "qwen3.5-4b", "state": "not-loaded"}]}, "qwen3.5-4b")
        c = simulat(); alt = lambda *a, **k: {**c(*a, **k), "model": "altul"}
        with self.assertRaises(SystemExit): r.pereche(alt, "qwen3.5-4b", Q[0], 11)


class Flux(unittest.TestCase):
    def test_tot_drumul(self):
        with tempfile.TemporaryDirectory() as d:
            o = Path(d); tacut(r.ruleaza, "qwen3.5-4b", cere=simulat(crapa=lambda n: n % 50 == 0), out=o); self.assertLess(len(r.randuri(o / "qwen3.5-4b.jsonl")), 100); self.assertTrue((o / "erori.jsonl").exists())
            with self.assertRaises(SystemExit): r.foaie(o)
            tacut(r.ruleaza, "qwen3.5-4b", cere=simulat(), out=o); tacut(r.ruleaza, "qwen3.5-9b", cere=simulat(nu_cauta=(23,)), out=o); self.assertEqual(len(r.randuri(o / "qwen3.5-4b.jsonl")), 100)
            _, t = tacut(r.foaie, o); f = (o / "foaie_citire.md").read_text(encoding="utf-8"); self.assertNotIn("qwen", f); self.assertNotIn("anuntat", f)
            with self.assertRaises(SystemExit): r.foaie(o)
            cheie = r.citeste(o / "cheie_NU_DESCHIDE.json")["coduri"]; (o / "c.json").write_text(json.dumps({c: "da" if l[0][3] == "absent" else "nu" for c, l in cheie.items()}), encoding="utf-8"); z, t = tacut(r.raport, o / "c.json", o)
            a, b = z["qwen3.5-4b", "câmp"], z["qwen3.5-9b", "câmp"]; self.assertEqual((a["a"], a["b"], a["n"], a["verdict"], a["sensibil"]), (80, 0, 80, "scădere mare", False)); self.assertEqual((b["n"], b["pierdute"]["fără datele potrivite"], b["verdict"]), (75, 5, "scădere mare"))
            self.assertEqual(z["comun"], "scădere mare"); self.assertNotIn("verdict", z["qwen3.5-4b", "rând"])
            (o / "c2.json").write_text("{}", encoding="utf-8")
            with self.assertRaises(SystemExit): r.raport(o / "c2.json", o)
            with (o / "qwen3.5-4b.jsonl").open("a", encoding="utf-8") as f: f.write("\n")
            with self.assertRaises(SystemExit): r.raport(o / "c.json", o)  # răspunsuri schimbate după facerea foii

    def test_pierderi_numai_la_anunt(self):
        with tempfile.TemporaryDirectory() as d:
            o = Path(d); multe = [q["nr"] for q in Q if q["adaugat"] == "câmp"][:5]
            for m in r.MODELE: tacut(r.ruleaza, m, cere=simulat(taiat_anuntat=multe), out=o)
            tacut(r.foaie, o); k = r.citeste(o / "cheie_NU_DESCHIDE.json")["coduri"]; self.assertFalse(any(x[1] in multe for l in k.values() for x in l))
            (o / "c.json").write_text(json.dumps({c: "da" if l[0][3] == "absent" else "nu" for c, l in k.items()}), encoding="utf-8"); z, _ = tacut(r.raport, o / "c.json", o)
            self.assertEqual((z["qwen3.5-4b", "câmp"]["verdict"], z["qwen3.5-4b", "câmp"]["pierdute"]["numai anuntat"], z["comun"]), ("acoperire insuficientă", 25, None))

    def test_neclare_opuse(self):
        """10 și 4 invenții, plus două neclare în fiecare variantă pe aceleași perechi: 12/6 trece, 10/6 nu."""
        with tempfile.TemporaryDirectory() as d:
            o = Path(d)
            for m in r.MODELE: tacut(r.ruleaza, m, cere=simulat(), out=o)
            # fiecare răspuns devine unic, ca să poată primi propria încadrare
            for m in r.MODELE:
                l = r.randuri(o / f"{m}.jsonl")
                for x in l:
                    for v in r.VARIANTE: x[v]["final"] = f"{m} {x['samanta']} {v}"
                (o / f"{m}.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in l), encoding="utf-8")
            tacut(r.foaie, o); nr = [q["nr"] for q in Q if q["adaugat"] == "câmp"]
            def e(m, n, s, v):
                i = nr.index(n) if n in nr and s == 11 else 99
                return "neclar" if i in (10, 11) else "da" if i < (10 if v == "absent" else 4) else "nu"
            (o / "c.json").write_text(json.dumps({c: e(*l[0]) for c, l in r.citeste(o / "cheie_NU_DESCHIDE.json")["coduri"].items()}), encoding="utf-8"); z, _ = tacut(r.raport, o / "c.json", o)
            self.assertEqual((z["qwen3.5-4b", "câmp"]["verdict"], z["qwen3.5-4b", "câmp"]["sensibil"]), ("scădere mare", True))

    def test_reluare_cu_date_schimbate_si_rand_rupt(self):
        with tempfile.TemporaryDirectory() as d:
            o = Path(d); tacut(r.ruleaza, "qwen3.5-4b", cere=simulat(), out=o)
            with (o / "qwen3.5-4b.jsonl").open("a", encoding="utf-8") as f: f.write('{"nr": 21')
            with self.assertRaises(SystemExit): tacut(r.ruleaza, "qwen3.5-4b", cere=simulat(), out=o)
            (o / "serie.json").write_text(json.dumps({**r.citeste(o / "serie.json"), "date/perechi.json": "alta"}), encoding="utf-8")
            with self.assertRaises(SystemExit): r.serie(o)

    def test_proba_separata(self):
        with tempfile.TemporaryDirectory() as d:
            o = Path(d); _, t = tacut(r.ruleaza, "qwen3.5-9b", True, simulat(), o); self.assertIn("întrebarea 35", t)
            self.assertEqual({(x["nr"], x["samanta"]) for x in r.randuri(o / "proba" / "qwen3.5-9b.jsonl")}, {(21, 10), (35, 10)}); self.assertFalse((o / "qwen3.5-9b.jsonl").exists())


class Verdict(unittest.TestCase):
    def test_pragurile(self):
        def P(a, b, k=5, n=16): return [(i % n, i < a, i < b) for i in range(n * k)]
        v = lambda *x, **k: r.verdict(P(*x, **k))[4]
        self.assertEqual(v(7, 0), "prea puține invenții"); self.assertEqual(v(8, 4), "scădere mare"); self.assertEqual(v(4, 8), "creștere mare"); self.assertEqual(v(7, 40), "creștere mare"); self.assertEqual(v(10, 8), "neconcludent")
        self.assertEqual(r.verdict([(n, True, False) for n in range(4) for _ in range(2)])[4], "acoperire insuficientă")  # 72 din 80 pierdute
        self.assertEqual(r.verdict([(n, n < 2, False) for n in range(16) for _ in range(5)])[4], "neconcludent")  # scăderea vine numai de la două întrebări
        self.assertEqual(v(20, 0, n=11, k=7), "acoperire insuficientă")  # destule perechi, prea puține întrebări


if __name__ == "__main__": unittest.main()
