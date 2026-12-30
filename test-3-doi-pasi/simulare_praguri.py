"""Ce șanse au regulile, pornind de la ratele din testele anterioare (date/rate_vechi.json). Nu folosește niciun model.

Rata unei întrebări la „simplu” este (invenții + 0,1) / (cazuri + 1); un caz rămâne întreg cu probabilitatea (întregi + 0,5) / (încercate + 1).
Fraza reduce rata cu o parte aleasă. La „doi”: când modelul spune „nu”, rata scade la 10% din cea de la „simplu”; altfel, răspunsul este chiar cel de la „simplu”.
Repetările sunt presupuse independente. Costul și prima întrebare nu sunt simulate. Rulare: python simulare_praguri.py
"""
import random, sys
from collections import Counter
import ruleaza as r


def main():
    if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8")
    print("| Fraza taie | Spune „nu” când lipsește | Model | se recomandă fraza | se recomandă doi pași | nimic dovedit | o creștere mare |\n|---:|---:|---|---:|---:|---:|---:|")
    bun = {"fraza": "diferență sub prag", "doi": "diferență sub prag"}
    for taie, vede in ((0, .9), (.3, .9), (.8, .9), (.8, .5), (0, .5), (0, 0)):
        for m, q in r.citeste(r.AICI / "date" / "rate_vechi.json")["date"].items():
            g = random.Random(1); c = Counter()
            for _ in range(2000):
                X = []
                for n, (inv, n1, n2) in q.items():
                    p = (inv + .1) / (n1 + 1)
                    for _ in r.SEMINTE:
                        if g.random() > (n1 + .5) / (n2 + 1): continue
                        s = g.random() < p; X.append((n, s, g.random() < p * (1 - taie), g.random() < p * .1 if g.random() < vede else s))
                j = dict(zip(r.MODURI, (1, 2, 3))); v = {(a, b): r.verdict([(x[0], x[j[a]], x[j[b]]) for x in X])[4] for a, b in r.COMPARATII}
                c[r.recomandare(v, bun).split(":")[0]] += 1; c["creștere"] += "creștere mare" in v.values()
            print(f"| {taie:.0%} | {vede:.0%} | {m[-2:].upper()} | " + " | ".join(f"{c[k] / 20:.0f}%" for k in ("fraza fixă", "doi pași", "nicio recomandare", "creștere")) + " |")


if __name__ == "__main__": main()
