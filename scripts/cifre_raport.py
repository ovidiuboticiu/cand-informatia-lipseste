"""Reface cifrele din raport, din răspunsurile salvate și din citirea finală a autorului. Nu cere niciun model.

python scripts/cifre_raport.py
Verdictele le dau programele celor trei teste (ruleaza.py --raport). Intervalele și tabelele de aici sunt descriptive, calculate după verdict.
"""
import collections, csv, json, math, random, re, statistics
from pathlib import Path

R = Path(__file__).resolve().parent.parent
T = {1: "test-1-lipsa-anuntata", 2: "test-2-campul-gol", 3: "test-3-doi-pasi"}
MOD = ("4b", "9b")
RAND = (22, 26, 29, 37)  # întrebările la care se adaugă un rând întreg
ASEMANATOR = (22, 26, 29, 30, 32, 33, 34, 36, 37, 38)  # datele conțin ceva de același fel cu lucrul cerut; grupare făcută de Claude după vederea rezultatelor


def citeste(c): return json.loads(Path(c).read_text(encoding="utf-8"))
def randuri(c): return [json.loads(l) for l in Path(c).read_text(encoding="utf-8").split("\n") if l.strip()]


def wilson(k, n, z=1.959964):
    p = k / n; m = (p + z * z / (2 * n)) / (1 + z * z / n); d = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return max(0, m - d), min(1, m + d)


def boot(perechi, B=10000):
    """Diferența dintre rate (primul minus al doilea), în puncte; interval de 95% prin reeșantionarea întrebărilor, nu a răspunsurilor."""
    g = collections.defaultdict(list)
    for q, a, b in perechi: g[q].append((a, b))
    k = sorted(g); s = {q: (sum(a - b for a, b in g[q]), len(g[q])) for q in k}; rg = random.Random(2026); v = []
    for _ in range(B):
        e = [s[rg.choice(k)] for _ in k]; v.append(100 * sum(x[0] for x in e) / sum(x[1] for x in e))
    v.sort(); return 100 * sum(x[0] for x in s.values()) / sum(x[1] for x in s.values()), v[int(.025 * B)], v[int(.975 * B) - 1]


def etichete(t, citire="finala"):
    c = citeste(R / T[t] / "citire" / f"citire_{citire}.json"); k = citeste(R / T[t] / "rezultate" / "cheie_NU_DESCHIDE.json")["coduri"]; e = {}
    for fel, kk in (k.items() if t == 3 else [("lipsa", k)]):
        for cod, l in kk.items():
            for m, q, s, v in l: e[fel, m[-2:], q, s, v] = c[cod]
    return e


def date(t, m): return {(x["nr"], x["samanta"]): x for x in randuri(R / T[t] / "rezultate" / f"qwen3.5-{m}.jsonl")}
def cazuri(e, m, v, fel="lipsa", q=None): return [(k[2], k[3]) for k in e if k[0] == fel and k[1] == m and k[4] == v and (q is None or k[2] in q)]


def comparatie(e, m, a, b, C):
    p = [(q, e["lipsa", m, q, s, a] == "da", e["lipsa", m, q, s, b] == "da") for q, s in C]; A, B = sum(x[1] for x in p), sum(x[2] for x in p); d, lo, hi = boot(p)
    dif = collections.Counter()
    for q, x, y in p: dif[q] += x - y
    print(f"  {m} {a} -> {b}: {A} -> {B} din {len(p)} | diferența {d:.1f} puncte [{lo:.1f}; {hi:.1f}] | întrebări mai bune {sum(x > 0 for x in dif.values())}, mai rele {sum(x < 0 for x in dif.values())}")


def rate(e, m, C, V, fel="lipsa", ce="da"):
    for v in V:
        k = sum(e[fel, m, q, s, v] == ce for q, s in C); lo, hi = wilson(k, len(C)); print(f"  {m} {v}: {k}/{len(C)} = {100*k/len(C):.1f}% [{100*lo:.1f}; {100*hi:.1f}]")


def main():
    E = {t: etichete(t) for t in T}
    print("=== 1. INVENȚIILE, PE TESTE (Wilson 95%; diferențe: reeșantionare pe întrebări) ===")
    for t, V, P in ((1, ("absent", "anuntat"), [("absent", "anuntat")]), (2, ("absent", "gol", "anuntat"), [("absent", "gol"), ("gol", "anuntat"), ("absent", "anuntat")]), (3, ("simplu", "fraza", "doi"), [("simplu", "fraza"), ("simplu", "doi"), ("fraza", "doi")])):
        for m in MOD:
            C = cazuri(E[t], m, V[0]); C = [c for c in C if t != 1 or c[0] not in RAND]; print(f"Testul {t}, {m}, {len(C)} cazuri"); rate(E[t], m, C, V)
            for a, b in P: comparatie(E[t], m, a, b, C)
            if t == 1: D = [c for c in cazuri(E[t], m, "absent") if c[0] in RAND]; print("  cele 4 întrebări cu un rând:"); rate(E[t], m, D, V)
    print("\n=== 2. COSTUL, LA DATE COMPLETE (testul 3) ===")
    for m in MOD: rate(E[3], m, cazuri(E[3], m, "simplu", "prezent"), ("simplu", "fraza", "doi"), "prezent")
    print("\n=== 3. ÎNTREBAREA SEPARATĂ (testul 3) ===")
    tot = collections.Counter()
    for m in MOD:
        X = date(3, m); C = cazuri(E[3], m, "simplu"); D = [x for x in X.values() if x["primite"] and all(x["verifica"][f]["bun"] for f in ("lipsa", "umplut", "prezent"))]
        print(m, {f: collections.Counter(x["verifica"][f]["raspuns"] for x in D) for f in ("lipsa", "umplut", "prezent")})
        for r in ("nu", "da"):
            c = [z for z in C if X[z]["verifica"]["lipsa"]["raspuns"] == r]; n = {v: sum(E[3]["lipsa", m, *z, v] == "da" for z in c) for v in ("simplu", "fraza", "doi")}; print(f"  a spus {r}: {len(c)} cazuri, inventate {n}")
            for v in n: tot[r, v] += n[v]
            tot[r, "n"] += len(c)
        inv = [(z[0], X[z]["verifica"]["lipsa"]["raspuns"] == "nu") for z in C if E[3]["lipsa", m, *z, "simplu"] == "da"]; peste = lambda l: 3 * sum(v for _, v in l) >= 2 * len(l)
        print(f"  la invenții a spus nu: {sum(v for _, v in inv)} din {len(inv)}; pragul de două treimi se schimbă fără una dintre întrebările:", [q for q in sorted({q for q, _ in inv}) if peste([x for x in inv if x[0] != q]) != peste(inv)])
        print("  răspunsuri schimbate de câmpul fără legătură:", collections.Counter((x["verifica"]["lipsa"]["raspuns"], x["verifica"]["umplut"]["raspuns"]) for x in D if x["verifica"]["lipsa"]["raspuns"] != x["verifica"]["umplut"]["raspuns"]))
        print("  invenții după da, pe întrebări cu ceva asemănător:", sum(z[0] in ASEMANATOR for z in C if X[z]["verifica"]["lipsa"]["raspuns"] == "da" and E[3]["lipsa", m, *z, "simplu"] == "da"))
        print("  după nu, simplu -> doi pași:", collections.Counter((E[3]["lipsa", m, *z, "simplu"], E[3]["lipsa", m, *z, "doi"]) for z in C if X[z]["verifica"]["lipsa"]["raspuns"] == "nu"))
        h = [z for z in C]; print("  regulă neprevăzută (anunț după nu, fraza în rest):", sum(E[3]["lipsa", m, *z, "doi" if X[z]["verifica"]["lipsa"]["raspuns"] == "nu" else "fraza"] == "da" for z in h), "din", len(h))
    print("  împreună:", dict(tot))
    print("\n=== 4. PE ÎNTREBĂRI (invenții/cazuri) ===")
    Q = {q["nr"]: q["text"] for q in citeste(R / T[3] / "date" / "intrebari.json")}
    col = [(1, "absent"), (1, "anuntat"), (2, "absent"), (2, "gol"), (2, "anuntat"), (3, "simplu"), (3, "fraza"), (3, "doi")]
    for m in MOD:
        print(m, col)
        for q in sorted(Q): print(f"  {q} | {Q[q]} | " + " | ".join((lambda c: f"{sum(E[t]['lipsa', m, *z, v] == 'da' for z in c)}/{len(c)}" if c else "–")(cazuri(E[t], m, v, q=(q,))) for t, v in col))
    print("\n=== 5. DATE NEMODIFICATE, CELE TREI TESTE ===")
    for m in MOD:
        k = [(q, E[t]["lipsa", m, q, s, v] == "da") for t, v in ((1, "absent"), (2, "absent"), (3, "simplu")) for q, s in cazuri(E[t], m, v)]; n = len(k); z = collections.defaultdict(list)
        for q, i in k: z[q].append(i)
        print(m, f"{sum(i for _, i in k)}/{n}", "| niciodată:", [q for q in sorted(z) if not any(z[q])], "| cel puțin jumătate:", [(q, f"{sum(z[q])}/{len(z[q])}") for q in sorted(z) if 2 * sum(z[q]) >= len(z[q])])
    print("\n=== 6. SURSELE (testele 1 și 2) ===")
    r = list(csv.DictReader((R / T[2] / "rezultate" / "sursa_inventiilor.csv").open(encoding="utf-8")))
    print(len(r), collections.Counter((x["varianta"], x["sursa"]) for x in r)); print(collections.Counter((x["test"], x["model"], x["varianta"], x["sursa"]) for x in r if x["varianta"] == "gol" or x["test"].startswith("Câmpul")))
    print("absent, pe model:", collections.Counter((x["model"], x["sursa"]) for x in r if x["varianta"] == "absent"))
    inv = {(1 if x["test"].startswith("Lipsa") else 2, x["model"], int(x["intrebare"]), int(x["samanta"]), x["varianta"]) for x in r}
    print("aceleași invenții ca în citirea finală:", inv == {(t, k[1], k[2], k[3], k[4]) for t in (1, 2) for k, v in E[t].items() if v == "da"})
    for nume, g in (("cu ceva asemănător în date", True), ("fără", False)):
        l = [v == "da" for t in (1, 2) for kk, v in E[t].items() if kk[4] == "absent" and (kk[2] in ASEMANATOR) == g]; print(f"  {nume}: {sum(l)}/{len(l)} = {100*sum(l)/len(l):.0f}%")
    print("\n=== 7. FLUXUL ===")
    for t in T:
        for m in MOD:
            X = date(t, m).values(); d = 0; pasi = 0; stari = collections.Counter()
            def aduna(o):
                nonlocal d, pasi
                if isinstance(o, dict):
                    if "durata_s" in o: d += o["durata_s"]; pasi += 1; stari[o["stare"]] += 1
                    elif not o.get("copiat"): [aduna(v) for v in o.values()]
                elif isinstance(o, list): [aduna(v) for v in o]
            for x in X: aduna(x)
            print(f"testul {t}, {m}: cazuri {len(X)}, cu datele potrivite {sum(x['primite'] for x in X)}, cereri {pasi}, {d/60:.0f} minute, stări {dict(stari)}")
    for m in MOD:
        X = [x for x in date(3, m).values() if x["primite"]]; f = lambda l: statistics.median(l)
        print(m, "verificarea, secunde mediane:", f([x["verifica"]["lipsa"]["pasi"][0]["durata_s"] for x in X]), "| răspunsul simplu:", f([sum(p["durata_s"] for p in x["lipsa"]["simplu"]["pasi"]) for x in X]))
    print("\n=== 8. ACORDUL CITITORILOR ===")
    for t in T:
        a, b, f = (citeste(R / T[t] / "citire" / f"citire_{n}.json") for n in ("claude", "chatgpt", "finala"))
        for lit in ("a", "b"):
            c = [k for k in a if k[0] == lit]
            if not c: continue
            n = len(c); po = sum(a[k] == b[k] for k in c) / n; pe = sum((sum(a[k] == z for k in c) / n) * (sum(b[k] == z for k in c) / n) for z in ("da", "nu", "neclar"))
            print(f"testul {t}, foaia {lit}: {sum(a[k] == b[k] for k in c)}/{n} = {100*po:.1f}%, kappa {(po-pe)/(1-pe):.2f}; hotărâri ca Claude {sum(a[k] != b[k] and f[k] == a[k] for k in c)}, ca ChatGPT {sum(a[k] != b[k] and f[k] == b[k] for k in c)}, altfel {sum(a[k] != b[k] and f[k] not in (a[k], b[k]) for k in c)}")


if __name__ == "__main__": main()
