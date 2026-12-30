"""Pornirea automată, cu LM Studio simulat."""
import tempfile, unittest
from pathlib import Path
import test_program as t, porneste as p, ruleaza as r


def lmstudio(**k):
    """Server oprit la început; ține minte ce model este încărcat."""
    s = {"pornit": False, "sus": [], "comenzi": []}; model = t.simulat(**k)
    def cere(cale, corp=None, timeout=0):
        if not s["pornit"]: raise ConnectionRefusedError("oprit")
        if cale == "/api/v0/models": return {"data": [{"id": m, "state": "loaded" if m in s["sus"] else "not-loaded", "quantization": "Q4_K_M", "loaded_context_length": 8192} for m in r.MODELE]}
        assert s["sus"] == [corp["model"]]; return model(cale, corp, timeout)
    def lms(*a):
        s["comenzi"].append(a)
        if a[0] == "server": s["pornit"] = True
        if a[0] == "unload": s["sus"] = []
        if a[0] == "load": s["sus"].append(a[1])
        return 0, ""
    return cere, lms, s


class Pornire(unittest.TestCase):
    def test_proba_apoi_rularea(self):
        with tempfile.TemporaryDirectory() as d:
            o = Path(d); c, l, s = lmstudio()
            with self.assertRaises(SystemExit): p.rulare(c, l, o)  # fără probă nu pornește
            _, txt = t.tacut(p.proba, c, l, o, False); self.assertIn("PROBA ESTE BUNĂ", txt); self.assertIn(("load", "qwen3.5-9b", "--context-length", "8192", "--gpu", "off", "-y"), s["comenzi"])
            t.tacut(p.proba, c, l, o, False); self.assertEqual(len(list(o.glob("proba_veche_*"))), 1)
            _, txt = t.tacut(p.rulare, c, l, o); self.assertIn("RULAREA ESTE GATA", txt); self.assertTrue((o / "foaie_1_incomplete.md").exists())
            n = len(s["comenzi"]); t.tacut(p.rulare, c, l, o); self.assertEqual(len(s["comenzi"]), n)  # nimic de refăcut

    def test_erorile_se_reiau_singure(self):
        with tempfile.TemporaryDirectory() as d:
            o = Path(d); c, l, _ = lmstudio(); t.tacut(p.proba, c, l, o, False); c, l, _ = lmstudio(crapa=lambda n: n == 40)
            t.tacut(p.rulare, c, l, o); self.assertEqual([len(r.randuri(o / f"{m}.jsonl")) for m in r.MODELE], [80, 80])

    def test_adaosul_nu_ajunge(self):
        with tempfile.TemporaryDirectory() as d:
            o = Path(d); c, l, _ = lmstudio()
            def fara(cale, corp=None, timeout=0):
                x = c(cale, corp, timeout)
                if corp and "tools" in corp: x["usage"]["prompt_tokens"] = 100
                return x
            _, txt = t.tacut(p.proba, fara, l, o, False); self.assertIn("pare să nu ajungă la model", txt)

    def test_proba_fara_da_sau_nu(self):
        for k, mesaj in (({"neclar": (22, 35)}, "niciodată limpede"), ({"stricat": ("umplut", "gol")}, "eșuat tehnic")):
            with tempfile.TemporaryDirectory() as d: o = Path(d); c, l, _ = lmstudio(**k); _, txt = t.tacut(p.proba, c, l, o, False); self.assertIn("NU ESTE BUNĂ", txt); self.assertIn(mesaj, txt)

    def test_proba_rea(self):
        with tempfile.TemporaryDirectory() as d:
            o = Path(d); c, l, _ = lmstudio(nu_cauta=(22, 35)); _, txt = t.tacut(p.proba, c, l, o, False); self.assertIn("NU ESTE BUNĂ", txt)
            with self.assertRaises(SystemExit): p.rulare(c, l, o)


if __name__ == "__main__": unittest.main()
