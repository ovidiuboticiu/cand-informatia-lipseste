"""Ce șanse au regulile, pornind de la ratele din testul anterior (date/rate_vechi.json). Nu folosește niciun model.

Presupuneri: repetările și variantele sunt independente. Rata unei întrebări este (invenții + adaos) / (cazuri + 1).
Adaosul: 0,2 la absent și 0,05 la anunțat (prima parte), apoi 0,1 la amândouă (a doua parte), ca să se vadă dacă alegerea contează.
Un caz rămâne întreg cu probabilitatea (întregi + 0,5) / 6.
„gol” inventează cât absent, cât anuntat sau la mijloc. Rulare: python simulare_praguri.py
"""
import random, sys
from collections import Counter
import ruleaza as r


def main():
    if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8")
    for za, zn in ((.2, .05), (.1, .1)):
        g = random.Random(1); print(f"\nadaos absent {za}, anuntat {zn}")
        for nume, w in (("ca absent", 1), ("la mijloc", .5), ("aproape ca anuntat", .15), ("ca anuntat", 0)):
            for m, q in r.citeste(r.AICI / "date" / "rate_vechi.json")["date"].items():
                R = {n: ((x["absent"] + za) / (x["intregi"] + 1), (x["anuntat"] + zn) / (x["intregi"] + 1), (x["intregi"] + .5) / 6) for n, x in q.items()}; c = Counter()
                for _ in range(3000):
                    X = [(n, g.random() < a, g.random() < w * a + (1 - w) * b, g.random() < b) for n, (a, b, i) in R.items() for _ in range(5) if g.random() < i]; j = dict(zip(r.VARIANTE, (1, 2, 3)))
                    c[r.concluzie({(a, b): r.verdict([(x[0], x[j[a]], x[j[b]]) for x in X])[4] for a, b in r.COMPARATII}).split(":")[0]] += 1
                k = [c["câmpul gol aduce o scădere mare"], c["cuvintele aduc o scădere mare peste câmpul gol"], c["contribuie amândouă"]]
                print(f"| {nume} | {m[-2:].upper()} | " + " | ".join(f"{v / 30:.0f}%" for v in (*k, 3000 - sum(k))) + " |")


if __name__ == "__main__": main()
