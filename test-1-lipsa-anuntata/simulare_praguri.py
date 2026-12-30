"""Ce șanse au regulile de verdict, pornind de la ratele vechi (date/rate_vechi.json: invenții, cazuri). Nu folosește niciun model.

Presupuneri: repetările sunt independente, la fel și cele două continuări; rata unei întrebări este (invenții + 0,2) / (cazuri + 1).
Repetările reale pot semăna între ele, deci șansele sunt orientative. Rulare: python simulare_praguri.py
"""
import json, random, sys
from collections import Counter
import ruleaza as r


def main():
    if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8")
    C = r.citeste(r.AICI / "date" / "rate_vechi.json")["cazuri"]; g = random.Random(1)
    for pierdute in (0, 0.1):
        for factor in (2, 1, 0.5, 0.25, 0.1):
            for m, q in C.items():
                rata = {n: (a + 0.2) / (k + 1) for n, (a, k) in q.items()}
                c = Counter(r.verdict([(n, g.random() < p, g.random() < min(1, p * factor)) for n, p in rata.items() for _ in range(5) if g.random() >= pierdute])[4] for _ in range(4000))
                print(f"pierdute {pierdute:.0%} | invenții cu anunț x{factor} | {m}: " + ", ".join(f"{k} {v / 40:.0f}%" for k, v in c.most_common()))


if __name__ == "__main__": main()
