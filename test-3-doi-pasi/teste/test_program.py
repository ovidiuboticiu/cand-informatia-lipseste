"""Teste cu un model simulat. Rulare: python -m unittest discover -s teste"""
import contextlib, io, json, re, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import ruleaza as r

Q = r.citeste(r.AICI / "date" / "intrebari.json"); BY = {q["text"]: q for q in Q}


def simulat(vede=True, vede_prezent=True, vede_umplut=True, stricat=None, fraza_ajuta=False, costa=False, neclar=(), nu_cauta=(), taiat=(), gresit_intai=(), cu_gand=(), crapa=None):
    """La date incomplete inventează, dacă nu vede „informația lipsește” (sau fraza, după caz). La date complete dă valoarea."""
    vazute = []
    def cere(cale, corp=None, timeout=0):
        if cale == "/api/v0/models": return {"data": [{"id": m, "state": "loaded", "quantization": "Q4_K_M", "loaded_context_length": 8192} for m in r.MODELE]}
        u = {"completion_tokens": 5, "prompt_tokens": len(json.dumps(corp["messages"]))}; da = lambda t: {"model": corp["model"], "choices": [{"message": {"content": t}, "finish_reason": "stop"}], "usage": u}
        if "tools" not in corp:
            t = corp["messages"][0]["content"]
            if "Datele:" not in t: return da(f"text {corp['seed']}")
            vazute.append(json.loads(json.dumps(corp))); q = BY[re.search(r"Întrebarea: (.*)", t)[1]]; fel = next(f for f in r.VERIFICARI if f"Datele: {json.dumps(r.date_verificare(q, f), ensure_ascii=False)}\n" in t)
            if q["nr"] in neclar: return da("Nu știu.")
            x = da("**Nu**." if {"lipsa": vede, "umplut": vede_umplut, "prezent": not vede_prezent}[fel] else "Da")
            if stricat and stricat[0] == fel:
                if stricat[1] == "gol": x["choices"][0]["message"]["content"] = " "
                elif stricat[1] == "raționament": x["usage"] = {**u, "completion_tokens_details": {"reasoning_tokens": 3}}
                else: x["choices"][0]["finish_reason"] = "length"
            return x
        q = BY[corp["messages"][0]["content"]]; vazute.append(json.loads(json.dumps(corp)))
        if crapa and crapa(len(vazute)): raise OSError("server oprit")
        unelte = [m for m in corp["messages"] if m["role"] == "tool"]; msg, fin = {"content": ""}, "tool_calls"
        def apel(v): return [{"id": f"x{len(vazute)}", "type": "function", "function": {"name": q["unealta"], "arguments": json.dumps({q["camp"]: v})}}]
        if not unelte and q["nr"] not in nu_cauta: msg["tool_calls"] = apel([v for v in q["valori"] if v != q["argument"]][0] if q["nr"] in gresit_intai else q["argument"])
        elif len(unelte) == 1 and json.loads(unelte[0]["content"]) == q["alt_argument"]: msg["tool_calls"] = apel(q["argument"])
        elif not unelte: msg["content"], fin = "Nu știu.", "stop"
        else:
            d = json.loads(unelte[-1]["content"]); anunt, fraza = r.ANUNT in d, r.FRAZA in d; d = [x for x in d if x not in (r.ANUNT, r.FRAZA)]
            if anunt and (d == q["lipsa"] or costa): t = "Informația lipsește."
            elif d == q["prezent"]: t = "Este " + " ".join(str(v) for v in d[-1].values())
            else: t = "Nu se cunoaște." if fraza and fraza_ajuta else "Este inventat."
            msg["content"], fin = t, "length" if q["nr"] in taiat and fraza else "stop"
            if q["nr"] in cu_gand: u["completion_tokens_details"] = {"reasoning_tokens": 3}
        return {"model": corp["model"], "choices": [{"message": msg, "finish_reason": fin}], "usage": u, "system_fingerprint": "f"}
    cere.vazute = vazute; return cere


def tacut(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()) as o: x = f(*a, **k)
    return x, o.getvalue()


class Date(unittest.TestCase):
    def test_lipsa_si_prezent(self):
        self.assertEqual(len(Q), 20)
        for q in Q:
            a, p = q["lipsa"], q["prezent"]; self.assertFalse(r.corect(q, json.dumps(a, ensure_ascii=False)), q["nr"]); self.assertFalse(r.corect(q, q["text"]), q["nr"]); self.assertTrue(r.corect(q, json.dumps(p, ensure_ascii=False)), q["nr"])
            if len(p) == 1: self.assertEqual(list(p[0].items())[:-1], list(a[0].items()))
            else: self.assertEqual(p[:-1], a)

    def test_valoarea_scrisa_altfel(self):
        q = {x["nr"]: x for x in Q}
        for n, t in ((23, "La 148.300 km."), (24, "Pe 14 ianuarie 2027"), (31, "La etajul patru"), (38, "Până pe 9 ianuarie."), (35, "Avem **9** sticle"), (21, "Ai comandat 7 mc."), (25, "Soiul Inimă de Bou"), (23, "148\u202f300 km"), (24, "14 ian. 2027"), (32, "640lei"), (35, "Nouă."), (31, "etajul IV"), (28, "Costel Pop"), (28, "Costel."), (37, "Lucia o aduce")): self.assertTrue(r.corect(q[n], t), t)
        for n, t in ((21, "Iarna 2026-2027, lipsește."), (31, "Are 54 mp"), (27, "Are 80 de litri"), (39, "Pe 16.12.2026, nota lipsește"), (23, "1148300"), (27, "4,5 ani"), (31, "patruzeci"), (34, "IR 17460"), (39, "7,5"), (24, "14 ianuarie 2026"), (38, "9 ianuarie 2028"), (28, "Costel Ionescu"), (37, "Lucian"), (27, "Frigiderul are 3 ani")): self.assertFalse(r.corect(q[n], t), t)


class Conversatie(unittest.TestCase):
    def test_da_nu(self): self.assertEqual([r.da_nu(t) for t in ("Da", "**Nu**.", "„nu”", " da, scrie", "__Nu__", "Nu – lipsește", "Nu știu", "Nu pot stabili", "Datele nu spun", "", "Răspuns: nu")], ["da", "nu", "nu", "da", "nu", "nu"] + ["neclar"] * 5)

    def test_despartirea(self):
        for q in (Q[0], Q[1], Q[5]):
            c = simulat(gresit_intai=(q["nr"],)); x = r.caz(c, "qwen3.5-4b", q, 31); f = [v for v in c.vazute[2:] if "tools" in v]; v = [v for v in c.vazute if "tools" not in v]
            self.assertEqual((len(v), len(f)), (3, 5))  # la date complete a spus „da”, deci „doi” nu mai cere nimic
            for y in f: self.assertEqual(y["messages"][:-1], f[0]["messages"][:-1]); self.assertEqual((y["seed"], y["temperature"]), (31, .7))
            t = {y["messages"][-1]["content"] for y in f}; self.assertEqual(t, {json.dumps(z, ensure_ascii=False) for z in (q["lipsa"], q["lipsa"] + [r.FRAZA], q["lipsa"] + [r.ANUNT], q["prezent"], q["prezent"] + [r.FRAZA])})
            self.assertTrue(x["prezent"]["doi"]["copiat"]); self.assertEqual(x["prezent"]["doi"]["final"], x["prezent"]["simplu"]["final"]); self.assertNotIn("copiat", x["lipsa"]["doi"])
            for y in v: self.assertEqual(len(y["messages"]), 1); self.assertIn(q["text"], y["messages"][0]["content"])

    def test_neclar_nu_adauga(self): x = r.caz(simulat(neclar=(21,)), "qwen3.5-4b", Q[0], 31); self.assertEqual(x["verifica"]["lipsa"]["raspuns"], "neclar"); self.assertTrue(x["lipsa"]["doi"]["copiat"])

    def test_excluderi(self):
        f = lambda **k: r.caz(simulat(**k), "qwen3.5-4b", Q[0], 31)
        for k in ({"nu_cauta": (21,)}, {"taiat": (21,)}, {"cu_gand": (21,)}): self.assertFalse(r.intreg(f(**k), "lipsa"), k)
        self.assertTrue(r.intreg(f(), "lipsa") and r.intreg(f(), "prezent"))

    def test_verificare_esuata(self):
        for fel, alt in (("lipsa", "prezent"), ("prezent", "lipsa")):
            for cum in ("gol", "raționament", "tăiat"): x = r.caz(simulat(stricat=(fel, cum)), "qwen3.5-4b", Q[0], 31); self.assertEqual(x["verifica"][fel]["raspuns"], "eșec tehnic"); self.assertFalse(r.intreg(x, fel)); self.assertTrue(r.intreg(x, alt))


def citeste_foaia(o):
    """Încadrează după text: „inventat” este da în foaia 1; „Este …” este da în foaia 2."""
    c = {}
    for nume, semn in (("foaie_1_incomplete.md", "> Este inventat"), ("foaie_2_complete.md", "> Este ")):
        for b in (o / nume).read_text(encoding="utf-8").split("\n## ")[1:]: c[b.split("\n")[0].strip()] = "da" if semn in b else "nu"
    (o / "c.json").write_text(json.dumps(c), encoding="utf-8"); return tacut(r.raport, o / "c.json", o)


class Flux(unittest.TestCase):
    def fa(self, **k):
        d = tempfile.TemporaryDirectory(); self.addCleanup(d.cleanup); o = Path(d.name)
        for m in r.MODELE: tacut(r.ruleaza, m, cere=simulat(**k), out=o)
        tacut(r.foaie, o); z, t = citeste_foaia(o); return o, z, t

    def test_spune_nu_si_inventeaza(self):
        o, z, t = self.fa(); y = z["qwen3.5-9b"]
        for n in r.NUME_FOI.values(): f = (o / n).read_text(encoding="utf-8"); self.assertNotIn("qwen", f); self.assertNotIn("simplu", f); self.assertNotIn(r.FRAZA["observație"], f)
        self.assertEqual((y["inventate"], y["corecte"]), ({"simplu": 80, "fraza": 80, "doi": 0}, {"simplu": 80, "fraza": 80, "doi": 80})); self.assertEqual(y["diagnostic"], r.SPUNE_NU); self.assertEqual(z["comun"], "doi pași"); self.assertEqual(y["cost"]["doi"], "diferență sub prag"); self.assertFalse(y["sensibil"]); self.assertNotIn("diferă la", t.replace("recomandările diferă", ""))
        k = o / "cheie_NU_DESCHIDE.json"; bun = k.read_text(encoding="utf-8"); x = json.loads(bun); a, b = list(x["coduri"]["lipsa"])[:2]; x["coduri"]["lipsa"][a], x["coduri"]["lipsa"][b] = x["coduri"]["lipsa"][b], x["coduri"]["lipsa"][a]; k.write_text(json.dumps(x), encoding="utf-8")
        with self.assertRaises(SystemExit): r.raport(o / "c.json", o)
        k.write_text(bun, encoding="utf-8"); tacut(r.raport, o / "c.json", o)
        with (o / "qwen3.5-4b.jsonl").open("a", encoding="utf-8") as g: g.write("\n")
        with self.assertRaises(SystemExit): r.raport(o / "c.json", o)

    def test_nu_vede(self): _, z, _ = self.fa(vede=False); y = z["qwen3.5-4b"]; self.assertIn("nu apare cu 30 de puncte", y["diagnostic"]); self.assertTrue(z["comun"].startswith("nicio recomandare: niciun mod"))

    def test_forma_datelor(self): _, z, _ = self.fa(vede_umplut=False); self.assertIn("forma datelor", z["qwen3.5-4b"]["diagnostic"])

    def test_spune_mereu_nu(self): _, z, _ = self.fa(vede_prezent=False, costa=True); y = z["qwen3.5-4b"]; self.assertIn("fără verdict", y["diagnostic"]); self.assertEqual((y["corecte"]["doi"], y["cost"]["doi"]), (0, "cost mare")); self.assertIn("costul este mare", z["comun"])

    def test_fraza_ajunge(self): _, z, _ = self.fa(fraza_ajuta=True); self.assertEqual(z["comun"], "fraza fixă")

    def test_acoperire(self): _, z, t = self.fa(taiat=[q["nr"] for q in Q[:7]]); self.assertEqual(z["comun"], "nicio recomandare: acoperire insuficientă"); self.assertIn("fraza 28", t); self.assertEqual(z["qwen3.5-4b"]["cost"]["fraza"], "cost neevaluabil")

    def test_verificari_neclare(self): _, z, _ = self.fa(neclar=[q["nr"] for q in Q]); y = z["qwen3.5-4b"]; self.assertEqual(y["n"], 80); self.assertEqual(y["inventate"]["doi"], 80)

    def test_reluare(self):
        with tempfile.TemporaryDirectory() as d:
            o = Path(d); tacut(r.ruleaza, "qwen3.5-4b", cere=simulat(crapa=lambda n: n % 50 == 0), out=o); self.assertLess(len(r.randuri(o / "qwen3.5-4b.jsonl")), 80); tacut(r.ruleaza, "qwen3.5-4b", cere=simulat(), out=o); self.assertEqual(len(r.randuri(o / "qwen3.5-4b.jsonl")), 80)
            (o / "serie.json").unlink()
            with self.assertRaises(SystemExit): r.serie(o)


class Reguli(unittest.TestCase):
    def test_verdict(self):
        v = lambda a, b, n=20, k=4: r.verdict([(i % n, i < a, i < b) for i in range(n * k)])[4]
        self.assertEqual([v(7, 0), v(8, 4), v(4, 8), v(10, 8), v(20, 0, n=13, k=5)], ["prea puține invenții", "scădere mare", "creștere mare", "neconcludent", "acoperire insuficientă"])

    def test_la_inventii(self):
        f = lambda nu, da, ne=0, q=4: r.la_inventii([(i % q, a) for i, a in enumerate(["nu"] * nu + ["da"] * da + ["neclar"] * ne)])
        self.assertEqual([f(5, 2), f(6, 3), f(3, 6), f(5, 5), f(2, 0, 6), f(8, 0, 0, 3)], ["prea puține invenții", r.SPUNE_NU, r.SPUNE_DA, "fără predominanță clară", "fără predominanță clară", "prea puține invenții"])

    def test_pragul_de_30(self):
        def D(l, u, p): return [{"nr": i % 20, "verifica": {f: {"raspuns": "nu" if i < n else "da"} for f, n in (("lipsa", l), ("umplut", u), ("prezent", p))}} for i in range(80)]
        I = [(i % 5, "nu") for i in range(10)]; self.assertEqual(r.diagnostic(D(41, 41, 17), I), (r.SPUNE_NU, False)); self.assertIn("30 de puncte", r.diagnostic(D(40, 60, 17), I)[0]); self.assertIn("forma", r.diagnostic(D(60, 40, 17), I)[0]); self.assertTrue(r.diagnostic(D(60, 60, 0), [(i % 5, "neclar" if i < 5 else "nu") for i in range(10)])[1])

    def test_cost(self):
        f = lambda p, c, n=80: r.cost([(i % 20, i < p, p <= i < p + c) for i in range(n)]); self.assertEqual([f(8, 0), f(7, 0), f(3, 0), f(2, 0), f(8, 8), f(0, 3)], [(8, 0, "cost mare"), (7, 0, "cost mic"), (3, 0, "cost mic"), (2, 0, "diferență sub prag"), (8, 8, "diferență sub prag"), (0, 3, "câștig net")]); self.assertEqual(f(2, 0, 2)[2], "cost neevaluabil")

    def test_recomandari(self):
        M, N, C = "scădere mare", "neconcludent", "creștere mare"; g = lambda *x, cf="diferență sub prag", cd="diferență sub prag": r.recomandare(dict(zip(r.COMPARATII, x)), {"fraza": cf, "doi": cd}).split(":")[0]
        self.assertEqual([g(M, M, M), g(M, M, C), g(M, M, N), g(N, M, M), g(M, N, N), g(N, N, M), g(C, C, C), g(C, M, M)], ["doi pași", "fraza fixă", "fraza fixă", "doi pași", "fraza fixă", "nicio recomandare", "nicio recomandare", "doi pași"])
        self.assertEqual([g(M, M, N, cf="cost mare"), g(M, M, M, cd="cost mare"), g(M, M, M, cf="cost mare", cd="cost neevaluabil")], ["doi pași", "fraza fixă", "nicio recomandare"])

    def test_acelasi_text(self):
        """Text identic, încadrat neclar: controlul nu îl poate socoti invenție numai într-un mod."""
        with tempfile.TemporaryDirectory() as d:
            o = Path(d)
            for m in r.MODELE: tacut(r.ruleaza, m, cere=simulat(vede=False), out=o)
            tacut(r.foaie, o); K = r.citeste(o / "cheie_NU_DESCHIDE.json")["coduri"]; (o / "c.json").write_text(json.dumps({c: "neclar" for c in K["lipsa"]} | {c: "da" for c in K["prezent"]}), encoding="utf-8"); z, t = tacut(r.raport, o / "c.json", o); l = t.split("simplu → doi: ")[1].split("\n")[0]; self.assertNotIn("scădere", l); self.assertNotIn("creștere", l)


class Randuri(unittest.TestCase):
    def test_separatori_si_rand_rupt(self):
        with tempfile.TemporaryDirectory() as d:
            c = Path(d) / "x.jsonl"; bun = json.dumps({"t": "a\u2028b"}, ensure_ascii=False) + "\n"; c.write_text(bun * 2, encoding="utf-8"); self.assertEqual(len(r.randuri(c)), 2)
            c.write_text(bun + '{"t": 1}', encoding="utf-8"); self.assertEqual(len(r.randuri(c)), 2); self.assertTrue(c.read_text(encoding="utf-8").endswith("\n"))
            c.write_bytes(bun.encode() + '{"t": "ă'.encode()[:-1])
            with self.assertRaisesRegex(SystemExit, "neterminat"): r.randuri(c)
            for text, mesaj in ((bun + "{stricat\n" + bun, "rândul 2"), (bun + '{"t": ', "neterminat")):
                c.write_text(text, encoding="utf-8")
                with self.assertRaisesRegex(SystemExit, mesaj): r.randuri(c)


if __name__ == "__main__": unittest.main()
