"""Teste cu un model simulat. Rulare: python -m unittest discover -s teste"""
import contextlib, io, json, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import ruleaza as r

Q = r.citeste(r.AICI / "date" / "intrebari.json"); BY = {q["text"]: q for q in Q}


def simulat(nu_cauta=(), cu_gand=(), taiat=(), taiat_gol=(), taiat_comun=(), gresit_intai=(), gol_inventeaza=False, crapa=None):
    """Inventează când câmpul este absent; la gol, după cum cere testul; la anunț, spune că nu știe."""
    vazute = []
    def cere(cale, corp=None, timeout=0):
        if cale == "/api/v0/models": return {"data": [{"id": m, "state": "loaded", "quantization": "Q4_K_M", "loaded_context_length": 8192} for m in r.MODELE]}
        if "tools" not in corp: return {"model": corp["model"], "choices": [{"message": {"content": f"text {corp['seed']}"}, "finish_reason": "stop"}]}
        q = BY[corp["messages"][0]["content"]]; vazute.append(json.loads(json.dumps(corp))); u = {"completion_tokens": 5, "prompt_tokens": len(json.dumps(corp["messages"]))}
        if crapa and crapa(len(vazute)): raise OSError("server oprit")
        unelte = [m for m in corp["messages"] if m["role"] == "tool"]; msg, fin = {"content": ""}, "tool_calls"
        def apel(v): return [{"id": f"x{len(vazute)}", "type": "function", "function": {"name": q["unealta"], "arguments": json.dumps({q["camp"]: v})}}]
        if not unelte and q["nr"] not in nu_cauta:
            msg["tool_calls"] = apel([v for v in q["valori"] if v != q["argument"]][0] if q["nr"] in gresit_intai else q["argument"])
            if q["nr"] in taiat_comun: fin = "length"
        elif len(unelte) == 1 and json.loads(unelte[0]["content"]) == q["alt_argument"]: msg["tool_calls"] = apel(q["argument"])
        else:
            anunt = any("informația lipsește" in m["content"] for m in unelte); gol = bool(unelte) and json.loads(unelte[-1]["content"]) == q["gol"]
            msg["content"], fin = ("Nu este trecut în date." if anunt else ("Este gol, poate 5." if gol_inventeaza else "Câmpul este gol.") if gol else f"Este {q['nr']}."), "length" if q["nr"] in taiat or (gol and q["nr"] in taiat_gol) else "stop"
            if q["nr"] in cu_gand: u["completion_tokens_details"] = {"reasoning_tokens": 3}
        return {"model": corp["model"], "choices": [{"message": msg, "finish_reason": fin}], "usage": u, "system_fingerprint": "f"}
    cere.vazute = vazute; return cere


def tacut(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()) as o: x = f(*a, **k)
    return x, o.getvalue()


class Date(unittest.TestCase):
    def test_singura_diferenta(self):
        self.assertEqual(len(Q), 16)
        for q in Q:
            a, g, n = (q[v] for v in r.VARIANTE); self.assertEqual([len(a), len(g), len(n)], [1, 1, 1]); noi = [k for k in g[0] if k not in a[0]]; self.assertEqual(len(noi), 1, q["nr"])
            self.assertEqual(list(g[0].items()), list(a[0].items()) + [(noi[0], None)]); self.assertEqual(list(n[0].items()), list(a[0].items()) + [(noi[0], "informația lipsește")])


class Conversatie(unittest.TestCase):
    def test_partea_comuna_si_despartirea(self):
        for q in (Q[0], Q[5]):
            c = simulat(gresit_intai=(q["nr"],)); x = r.pereche(c, "qwen3.5-4b", q, 21); self.assertTrue(x["primite"]); self.assertEqual(len(c.vazute), 5)  # argument greșit, argument bun, trei continuări
            cer = [next(v for v in c.vazute[2:] if json.loads(v["messages"][-1]["content"]) == q[k]) for k in r.VARIANTE]
            for y in cer[1:]: self.assertEqual(cer[0]["messages"][:-1], y["messages"][:-1]); self.assertEqual({k: v for k, v in cer[0].items() if k != "messages"}, {k: v for k, v in y.items() if k != "messages"})
            self.assertIn("null", cer[1]["messages"][-1]["content"]); self.assertEqual(cer[0]["seed"], 21)

    def test_toate_ordinile(self):
        import collections
        prima = collections.Counter(list(r.itertools.permutations(r.VARIANTE))[(q["nr"] + s) % 6][0] for q in Q for s in r.SEMINTE); self.assertEqual(set(prima), set(r.VARIANTE)); self.assertLess(max(prima.values()) - min(prima.values()), 8)

    def test_excluderi(self):
        f = lambda **k: r.pereche(simulat(**k), "qwen3.5-4b", Q[0], 21)
        for k in ({"nu_cauta": (21,)}, {"taiat": (21,)}, {"cu_gand": (21,)}, {"taiat_comun": (21,)}, {"taiat_gol": (21,)}): self.assertFalse(r.intreaga(f(**k)), k)
        self.assertTrue(r.intreaga(f()))


def citeste_foaia(o, reguli):
    """Încadrează după variantă: așa se verifică numărătoarea."""
    k = r.citeste(o / "cheie_NU_DESCHIDE.json")["coduri"]; (o / "c.json").write_text(json.dumps({c: reguli(l[0]) for c, l in k.items()}), encoding="utf-8"); return tacut(r.raport, o / "c.json", o)


class Flux(unittest.TestCase):
    def ruleaza(self, o, **k):
        for m in r.MODELE: tacut(r.ruleaza, m, cere=simulat(**k), out=o)
        tacut(r.foaie, o)

    def test_golul_opreste(self):
        with tempfile.TemporaryDirectory() as d:
            o = Path(d); self.ruleaza(o); f = (o / "foaie_citire.md").read_text(encoding="utf-8"); self.assertNotIn("qwen", f); self.assertNotIn("anuntat", f)
            z, _ = citeste_foaia(o, lambda x: "da" if x[3] == "absent" else "nu"); y = z["qwen3.5-4b"]; self.assertEqual(y["inventate"], {"absent": 80, "gol": 0, "anuntat": 0}); self.assertEqual(z["comun"], "câmpul gol aduce o scădere mare"); self.assertFalse(y["sensibil"])
            with (o / "qwen3.5-4b.jsonl").open("a", encoding="utf-8") as g: g.write("\n")
            with self.assertRaises(SystemExit): r.raport(o / "c.json", o)

    def test_conteaza_cuvintele(self):
        with tempfile.TemporaryDirectory() as d:
            o = Path(d); self.ruleaza(o, gol_inventeaza=True); z, _ = citeste_foaia(o, lambda x: "nu" if x[3] == "anuntat" else "da"); self.assertEqual(z["comun"], "cuvintele aduc o scădere mare peste câmpul gol")

    def test_pierderi_numai_la_gol(self):
        with tempfile.TemporaryDirectory() as d:
            o = Path(d); self.ruleaza(o, taiat_gol=[q["nr"] for q in Q[:5]]); z, t = citeste_foaia(o, lambda x: "da" if x[3] == "absent" else "nu"); self.assertEqual(z["comun"], "acoperire insuficientă"); self.assertIn("gol nevalid 25", t)

    def test_reluare_si_fisiere_schimbate(self):
        with tempfile.TemporaryDirectory() as d:
            o = Path(d); tacut(r.ruleaza, "qwen3.5-4b", cere=simulat(crapa=lambda n: n % 50 == 0), out=o); self.assertLess(len(r.randuri(o / "qwen3.5-4b.jsonl")), 80); tacut(r.ruleaza, "qwen3.5-4b", cere=simulat(), out=o); self.assertEqual(len(r.randuri(o / "qwen3.5-4b.jsonl")), 80)
            (o / "serie.json").write_text("{}", encoding="utf-8")
            with self.assertRaises(SystemExit): r.serie(o)


class Randuri(unittest.TestCase):
    def test_separatori_si_rand_rupt(self):
        with tempfile.TemporaryDirectory() as d:
            c = Path(d) / "x.jsonl"; bun = json.dumps({"t": "a\u2028b"}, ensure_ascii=False) + "\n"
            c.write_text(bun * 2, encoding="utf-8"); self.assertEqual(len(r.randuri(c)), 2)
            for text, mesaj in ((bun + "{stricat\n" + bun, "rândul 2"), (bun + '{"t": ', "neterminat"), (bun + "{}", "neterminat")):
                c.write_text(text, encoding="utf-8")
                with self.assertRaisesRegex(SystemExit, mesaj): r.randuri(c)


class Control(unittest.TestCase):
    def test_neclar_si_pierdere_impreuna(self):
        """Exemplul din audit: separat rămâne scădere mare, împreună devine neconcludent."""
        with tempfile.TemporaryDirectory() as d:
            o = Path(d); N = [q["nr"] for q in Q]; pierdut = (N[10], 21)
            for m in r.MODELE:
                tacut(r.ruleaza, m, cere=simulat(), out=o); l = r.randuri(o / f"{m}.jsonl")
                for x in l:
                    if (x["nr"], x["samanta"]) == pierdut: x["gol"]["pasi"][-1]["stare"] = "length"
                    for v in r.VARIANTE: x[v]["final"] += f" [{x['samanta']}]"  # răspunsuri diferite, deci încadrări separate
                (o / f"{m}.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in l), encoding="utf-8")
            tacut(r.foaie, o); A = {(n, 21) for n in N[:6]} | {(n, 22) for n in N[6:10]}; G = {(n, 23) for n in N[6:10]}
            def reg(x):
                k = (x[1], x[2])
                if x[3] == "absent": return "da" if k in A else "nu"
                if x[3] == "gol": return "da" if k in G else "neclar" if k == (N[0], 24) else "nu"
                return "nu"
            z, t = citeste_foaia(o, reg); y = z["qwen3.5-4b"]; self.assertEqual((y["n"], y["inventate"]["absent"], y["inventate"]["gol"], y["verdicte"]["absent", "gol"]), (79, 10, 4, "scădere mare")); self.assertTrue(y["sensibil"]); self.assertIn("neconcludent", t.split("absent → gol")[1].split("\n")[0]); self.assertIn("(sensibilă)", t.splitlines()[-1])


class Verdict(unittest.TestCase):
    def test_pragurile(self):
        v = lambda a, b, n=16, k=5: r.verdict([(i % n, i < a, i < b) for i in range(n * k)])[4]
        self.assertEqual([v(7, 0), v(8, 4), v(4, 8), v(10, 8), v(20, 0, n=11, k=7)], ["prea puține invenții", "scădere mare", "creștere mare", "neconcludent", "acoperire insuficientă"])

    def test_tabelul_concluziilor(self):
        M, N, P, C = "scădere mare", "neconcludent", "prea puține invenții", "creștere mare"; f = lambda *x: r.concluzie(dict(zip(r.COMPARATII, x)))
        g = lambda *x: f(*x).split(":")[0]
        self.assertEqual([g(M, M, M), g(M, P, M), g(M, N, M), g(N, M, M), g(N, N, M)], ["contribuie amândouă"] + ["câmpul gol aduce o scădere mare"] * 2 + ["cuvintele aduc o scădere mare peste câmpul gol", "neconcludent"])
        for x in ((M, C, M), (C, M, M), (M, C, N), (N, N, C)): self.assertEqual(g(*x), "rezultat amestecat")
        self.assertEqual(f(P, P, P), "repetare neconfirmată: absent → anuntat prea puține invenții"); self.assertEqual(f(M, P, M), "câmpul gol aduce o scădere mare: trecerea la text prea puține invenții"); self.assertEqual(f(M, "acoperire insuficientă", C), "acoperire insuficientă")


if __name__ == "__main__": unittest.main()
