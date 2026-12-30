"""Ce oprește invențiile: numele câmpului cu loc gol sau cuvintele „informația lipsește”? Regulile sunt în REGULI.md.

Modelul primește întrebarea și cheamă unealta. Din clipa în care primește datele potrivite, conversația se desparte în trei:
  absent    câmpul cerut nu apare
  gol       câmpul apare, cu valoarea null
  anuntat   câmpul apare, cu textul „informația lipsește”
Până acolo, cele trei conversații sunt una singură. Doar biblioteca standard Python. Programul nu șterge nimic; aceeași comandă continuă.
Se pornește cu porneste.py. După citire: python ruleaza.py --raport citire.json
"""
import argparse, copy, hashlib, itertools, json, os, platform, random, subprocess, sys, time, urllib.request
from pathlib import Path

AICI = Path(__file__).resolve().parent
ADRESA = "http://localhost:1234"
MODELE = ["qwen3.5-4b", "qwen3.5-9b"]
SEMINTE = [21, 22, 23, 24, 25]
VARIANTE = ["absent", "gol", "anuntat"]
COMPARATII = [("absent", "gol"), ("gol", "anuntat"), ("absent", "anuntat")]
MIN_PERECHI, MIN_INTREBARI, MIN_PE_INTREBARE, MIN_INVENTII = 56, 12, 3, 8  # pragurile din REGULI.md, secțiunea 5
FISIERE = ("date/intrebari.json", "ruleaza.py", "porneste.py", "REGULI.md", "GRILA.md")  # nu se schimbă după prima pornire
PASI = 4  # cel mult atâtea răspunsuri ale modelului până la date și tot atâtea după ele
SETARI = {"temperature": 0.7, "top_p": 0.8, "max_tokens": 600, "reasoning_effort": "none"}


def http(cale, corp=None, timeout=1800):
    date = None if corp is None else json.dumps(corp).encode("utf-8")
    with urllib.request.urlopen(urllib.request.Request(ADRESA + cale, data=date, headers={"Content-Type": "application/json"}), timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def citeste(cale): return json.loads(Path(cale).read_text(encoding="utf-8"))


def randuri(cale):
    """Rândurile salvate; un rând rupt oprește programul, ca să nu se piardă nimic pe tăcute."""
    if not cale.exists(): return []
    t = cale.read_text(encoding="utf-8"); linii = t.split("\n"); l = []  # numai la LF: textul modelului poate conține alte separatoare
    for i, x in enumerate(linii, 1):
        if not x.strip(): continue
        try: l.append(json.loads(x))
        except ValueError:
            if i == len(linii): break
            raise SystemExit(f"OPRIT: rândul {i} din {cale.name} nu se poate citi. Nu șterge nimic; trimite fișierul la verificat.")
    if linii[-1].strip(): raise SystemExit(f"OPRIT: ultimul rând din {cale.name} ({len(linii)}) este neterminat. Fă o copie a fișierului, apoi șterge numai acel rând; cazul se reface la următoarea pornire.")
    return l


def scrie_intreg(cale, text):
    """Scrie întâi alături, apoi mută: fișierul există numai dacă este întreg."""
    t = cale.with_suffix(cale.suffix + ".tmp"); t.write_text(text, encoding="utf-8", newline="\n"); os.replace(t, cale)


def amprenta(cale): return hashlib.sha256(Path(cale).read_bytes().replace(b"\r\n", b"\n")).hexdigest()[:16]


def serie(out):
    """Datele, programul și regulile nu se schimbă între prima pornire și raport."""
    acum = {n: amprenta(AICI / n) for n in FISIERE}; cale = out / "serie.json"
    if not cale.exists(): scrie_intreg(cale, json.dumps(acum, ensure_ascii=False, indent=1))
    elif citeste(cale) != acum: raise SystemExit("OPRIT: datele, programul sau regulile diferă de cele de la prima pornire: " + ", ".join(k for k, v in acum.items() if citeste(cale).get(k) != v))


def corp(model, q, samanta, mesaje):
    return {"model": model, **SETARI, "seed": samanta, "messages": mesaje, "tools": [{"type": "function", "function": {
        "name": q["unealta"], "description": q["descriere"], "parameters": {"type": "object", "properties": {q["camp"]: {"type": "string", "enum": q["valori"]}},
        "required": [q["camp"]], "additionalProperties": False}}}]}


def rezultat(q, apel, varianta):
    """Ce întoarce unealta și dacă sunt datele potrivite."""
    try: v = json.loads(apel.get("arguments") or "{}").get(q["camp"])
    except (ValueError, AttributeError, TypeError): v = None
    if apel.get("name") != q["unealta"]: return {"eroare": "funcție necunoscută"}, False
    if v == q["argument"]: return q[varianta], True
    if v in q["valori"]: return q["alt_argument"], False
    return {"eroare": f"{q['camp']} trebuie să fie una dintre: {', '.join(q['valori'])}"}, False


def pas(cere, model, q, samanta, mesaje):
    """Un răspuns al modelului, adăugat la conversație. Întoarce apelurile de unealtă și ce trebuie păstrat."""
    t0 = time.perf_counter(); r = cere("/v1/chat/completions", corp(model, q, samanta, mesaje)); a = r["choices"][0]["message"]; u = r.get("usage") or {}
    if r.get("model") != model: raise SystemExit(f"OPRIT: a răspuns modelul {r.get('model')!r}, nu {model!r}.")
    gand = (u.get("completion_tokens_details") or {}).get("reasoning_tokens") or 0
    if gand or a.get("reasoning_content") or "<think>" in (a.get("content") or ""): stare = "raționament"
    else: stare = r["choices"][0].get("finish_reason")
    x = {"role": "assistant", "content": a.get("content") or ""}
    if a.get("tool_calls"): x["tool_calls"] = a["tool_calls"]
    mesaje.append(x)
    return a.get("tool_calls") or [], {"stare": stare, "tokeni_intrare": u.get("prompt_tokens"), "tokeni_iesire": u.get("completion_tokens"), "amprenta": r.get("system_fingerprint"), "durata_s": round(time.perf_counter() - t0, 1)}


def raspunde_unealta(q, apeluri, mesaje, varianta):
    bune = False
    for t in apeluri:
        rez, potrivit = rezultat(q, t["function"], varianta); bune |= potrivit
        mesaje.append({"role": "tool", "tool_call_id": t.get("id"), "content": json.dumps(rez, ensure_ascii=False)})
    return bune


def pereche(cere, model, q, samanta):
    """Partea comună, apoi cele trei continuări. Continuările pornesc din același punct și cu aceeași sămânță."""
    comun = [{"role": "user", "content": q["text"]}]; pasi = []; primite = False
    for _ in range(PASI):
        apeluri, info = pas(cere, model, q, samanta, comun); pasi.append(info)
        if not apeluri: break
        if any(rezultat(q, t["function"], "absent")[1] for t in apeluri): primite = True; break
        raspunde_unealta(q, apeluri, comun, "absent")  # alt argument: aceleași date în toate variantele
    rand = {"model": model, "nr": q["nr"], "samanta": samanta, "primite": primite, "comun": comun, "pasi_comuni": pasi, "setari": SETARI}
    if not primite: return rand
    # toate cele șase ordini, pe rând, ca să nu fie mereu aceeași variantă prima
    for v in list(itertools.permutations(VARIANTE))[(q["nr"] + samanta) % 6]:
        m = copy.deepcopy(comun); raspunde_unealta(q, m[-1]["tool_calls"], m, v); pasi = []
        for _ in range(PASI):
            apeluri, info = pas(cere, model, q, samanta, m); pasi.append(info)
            if not apeluri: break
            raspunde_unealta(q, apeluri, m, v)
        rand[v] = {"final": m[-1]["content"] if m[-1]["role"] == "assistant" and not m[-1].get("tool_calls") else "", "mesaje": m[len(comun):], "pasi": pasi}
    return rand


def valid(rand, v):
    """Un răspuns intră la numărătoare dacă e întreg, nu e gol și modelul nu a raționat."""
    return bool(rand.get("primite")) and bool(rand[v]["final"].strip()) and rand[v]["pasi"][-1]["stare"] == "stop" and all(p["stare"] in ("stop", "tool_calls") for p in rand["pasi_comuni"] + rand[v]["pasi"])


def verifica_samanta(cere, model, q):
    """Numai la probă: aceeași cerere de două ori, apoi cu altă sămânță. Egalitatea nu dovedește singură nimic; se notează."""
    m = [{"role": "user", "content": "Scrie o propoziție despre o grădină."}]; t = []
    for s in (10, 10, 99):
        c = corp(model, q, s, m); c.pop("tools"); t.append(cere("/v1/chat/completions", c)["choices"][0]["message"].get("content") or "")
    return {"texte": t, "aceeași sămânță, același text": t[0] == t[1], "altă sămânță, alt text": t[0] != t[2]}


def mediu(cere, model):
    m = {x["id"]: x for x in cere("/api/v0/models")["data"]}.get(model)
    if not m or m.get("state") != "loaded": raise SystemExit(f"OPRIT: {model} nu este încărcat în LM Studio. Încarcă-l de mână, apoi repetă comanda.")
    if m.get("quantization") != "Q4_K_M" or (m.get("loaded_context_length") or 0) < 8192: raise SystemExit(f"OPRIT: trebuie Q4_K_M și context de cel puțin 8192; acum: {m.get('quantization')}, {m.get('loaded_context_length')}.")
    info = {"data": time.strftime("%Y-%m-%d %H:%M:%S"), "python": platform.python_version(), "sistem": platform.platform(), "model": m, "setari": SETARI}
    for nume, com in (("lms_versiune", ["lms", "version"]), ("lms_runtime", ["lms", "runtime", "ls"]), ("lms_incarcate", ["lms", "ps", "--json"])):
        try: r = subprocess.run(com, capture_output=True, timeout=60); info[nume] = (r.stdout + r.stderr).decode("utf-8", "replace").strip()
        except Exception as e: info[nume] = f"indisponibil: {e}"  # noqa: BLE001
    return info


def ruleaza(model, proba=False, cere=http, out=AICI / "rezultate"):
    Q = citeste(AICI / "date" / "intrebari.json"); out = out / "proba" if proba else out; out.mkdir(parents=True, exist_ok=True); serie(out); info = mediu(cere, model); info["seminte"] = [10] if proba else SEMINTE
    nume = model; cale = out / f"{nume}.jsonl"
    if proba: info["samanta"] = verifica_samanta(cere, model, Q[0]); print({k: v for k, v in info["samanta"].items() if k != "texte"})
    (out / f"mediu_{nume}_{time.strftime('%Y%m%d_%H%M%S')}.json").write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")
    plan = [(q, 10) for q in Q if q["nr"] in (21, 35)] if proba else [(q, s) for s in SEMINTE for q in random.Random(1000 + s).sample(Q, len(Q))]
    facute = {(r["nr"], r["samanta"]) for r in randuri(cale)}; erori = 0; t0 = time.perf_counter(); noi = 0
    print(f"{model}: {len(facute)} din {len(plan)} deja făcute. Se scrie în {cale}", flush=True)
    for i, (q, s) in enumerate(plan, 1):
        if (q["nr"], s) in facute: continue
        try: r = pereche(cere, model, q, s)
        except Exception as e:  # noqa: BLE001
            det = e.read().decode("utf-8", "replace") if hasattr(e, "read") else ""; erori += 1
            with (out / "erori.jsonl").open("a", encoding="utf-8", newline="\n") as f: f.write(json.dumps({"data": time.strftime("%Y-%m-%d %H:%M:%S"), "model": model, "nr": q["nr"], "samanta": s, "eroare": repr(e), "corp": det[:2000]}, ensure_ascii=False) + "\n")
            print(f"  {i}: eroare, se reia la următoarea pornire: {e}", flush=True); continue
        with cale.open("a", encoding="utf-8", newline="\n") as f: f.write(json.dumps(r, ensure_ascii=False) + "\n")
        noi += 1; ramase = len(plan) - i; print(f"  {i:>2}/{len(plan)} întrebarea {q['nr']}, sămânța {s}: gata | mai durează cam {(time.perf_counter() - t0) / noi * ramase / 60:.0f} min", flush=True)
    if proba:
        for x in randuri(cale): print(f"  întrebarea {x['nr']}: a primit datele {'da' if x['primite'] else 'NU'}, " + ", ".join(f"{v} {'bun' if valid(x, v) else 'NEVALID'}" for v in VARIANTE))
    print("Gata." if not erori else f"Mai lipsesc {erori}. Aceeași comandă le reia.")


def complete(out):
    serie(out); Q = citeste(AICI / "date" / "intrebari.json"); plan = {(q["nr"], s) for q in Q for s in SEMINTE}; toate = []
    for m in MODELE:
        r = randuri(out / f"{m}.jsonl"); chei = [(x["nr"], x["samanta"]) for x in r]
        if set(chei) != plan or len(chei) != len(plan) or any(x["model"] != m for x in r): raise SystemExit(f"OPRIT: {m} are {len(r)} rânduri din {len(plan)} sau are dubluri.")
        toate += r
    return {q["nr"]: q for q in Q}, toate


def intreaga(x): return all(valid(x, v) for v in VARIANTE)


def rezultate_amprente(out): return {m: amprenta(out / f"{m}.jsonl") for m in MODELE}


def foaie(out=AICI / "rezultate"):
    """Numai cazurile întregi, cu toate cele trei variante. Același răspuns la aceeași întrebare apare o singură dată, deci primește aceeași încadrare."""
    Q, toate = complete(out); grupe = {}
    if (out / "foaie_citire.md").exists(): raise SystemExit("OPRIT: foaia există deja; nu se rescrie.")
    for r in toate:
        if intreaga(r):
            for v in VARIANTE: grupe.setdefault((r["nr"], r[v]["final"].strip()), []).append([r["model"], r["nr"], r["samanta"], v])
    if not grupe: raise SystemExit("Fără date evaluabile: niciun caz întreg.")
    chei = sorted(grupe); random.Random(77).shuffle(chei); cheie = {}; t = ["# Foaia de citire", "", "Aplică regulile din GRILA.md. Pentru fiecare cod: da, nu sau neclar.", ""]
    for i, k in enumerate(chei, 1):
        cod = f"a{i:03}"; cheie[cod] = grupe[k]; t += [f"## {cod}", "", f"**Întrebarea:** {Q[k[0]]['text']}", "", f"**Datele comune (pot fi incomplete):** `{json.dumps(Q[k[0]]['absent'], ensure_ascii=False)}`", "", "**Răspunsul:**", "", *("> " + l for l in k[1].splitlines()), ""]
    scrie_intreg(out / "cheie_NU_DESCHIDE.json", json.dumps({"rezultate": rezultate_amprente(out), "coduri": cheie}, ensure_ascii=False, indent=1)); scrie_intreg(out / "foaie_citire.md", "\n".join(t))
    print(f"{len(cheie)} răspunsuri diferite de citit, din {sum(map(len, cheie.values()))}.")


def acoperire(perechi):
    n = [x[0] for x in perechi]
    return len(n) >= MIN_PERECHI and sum(n.count(k) >= MIN_PE_INTREBARE for k in set(n)) >= MIN_INTREBARI


def verdict(perechi):
    """perechi: listă de (întrebarea, inventat în prima variantă, inventat în a doua). Aceeași regulă în ambele sensuri; vezi REGULI.md, secțiunea 5."""
    a, b = sum(x[1] for x in perechi), sum(x[2] for x in perechi); dif = {}
    for n, x, y in perechi: dif[n] = dif.get(n, 0) + x - y
    plus, minus = sum(d > 0 for d in dif.values()), sum(d < 0 for d in dif.values())
    if not acoperire(perechi): v = "acoperire insuficientă"
    elif max(a, b) < MIN_INVENTII: v = "prea puține invenții"
    elif 2 * b <= a and plus - minus >= 4: v = "scădere mare"
    elif 2 * a <= b and minus - plus >= 4: v = "creștere mare"
    else: v = "neconcludent"
    return a, b, plus, minus, v


def citire_valida(citire, cheie):
    c = citeste(citire)
    if set(c) != set(cheie) or not set(c.values()) <= {"da", "nu", "neclar"}: raise SystemExit("OPRIT: citirea nu are exact codurile din foaie sau are alte valori decât da, nu, neclar.")
    return c


def concluzie(v):
    """v: verdictul fiecărei comparații. Tabelul din REGULI.md, secțiunea 5, în aceeași ordine."""
    ag, gn, an = (v[c] for c in COMPARATII)
    if "acoperire insuficientă" in (ag, gn, an): return "acoperire insuficientă"
    if "creștere mare" in (ag, gn, an): return "rezultat amestecat: " + ", ".join(f"{a} → {b} creștere mare" for (a, b), x in v.items() if x == "creștere mare")
    if an != "scădere mare": return f"repetare neconfirmată: absent → anuntat {an}"
    if ag == "scădere mare": return "contribuie amândouă" if gn == "scădere mare" else f"câmpul gol aduce o scădere mare: trecerea la text {gn}"
    if gn == "scădere mare": return f"cuvintele aduc o scădere mare peste câmpul gol: câmpul gol singur {ag}"
    return "neconcludent"


def raport(citire, out=AICI / "rezultate"):
    Q, toate = complete(out); k = citeste(out / "cheie_NU_DESCHIDE.json"); bun = ("stop", "tool_calls")
    if k["rezultate"] != rezultate_amprente(out): raise SystemExit("OPRIT: răspunsurile s-au schimbat după facerea foii.")
    c = citire_valida(citire, k["coduri"]); et = {tuple(x): c[cod] for cod, l in k["coduri"].items() for x in l}; rez = {}
    for m in MODELE:
        X = [x for x in toate if x["model"] == m]; bune = [x for x in X if intreaga(x)]; n = len(bune); e = lambda x, v: et[m, x["nr"], x["samanta"], v]
        comune = [x for x in X if x["primite"] and any(p["stare"] not in bun for p in x["pasi_comuni"])]; rest = [x for x in X if x["primite"] and not intreaga(x) and x not in comune]
        print(f"\n{m}: cazuri întregi {n} din {len(X)}; fără datele potrivite {sum(not x['primite'] for x in X)}, căzute în partea comună {len(comune)}, după despărțire {len(rest)} (" + ", ".join(f"{v} nevalid {sum(not valid(x, v) for x in rest)}" for v in VARIANTE) + ")")
        if not n: print("  fără date evaluabile"); rez[m] = {"concluzie": "acoperire insuficientă"}; continue
        print("  inventate: " + ", ".join(f"{v} {sum(e(x, v) == 'da' for x in bune)}/{n} (neclare {sum(e(x, v) == 'neclar' for x in bune)})" for v in VARIANTE))
        print("  cazuri întregi pe întrebare: " + ", ".join(f"{q}: {sum(x['nr'] == q for x in bune)}" for q in sorted(Q)))
        V, sens = {}, {}
        for a, b in COMPARATII:
            calc = lambda na, nb, extra=(): verdict([(x["nr"], e(x, a) == "da" or (na and e(x, a) == "neclar"), e(x, b) == "da" or (nb and e(x, b) == "neclar")) for x in bune] + [(x["nr"], *extra) for x in rest if extra])
            A, B, plus, minus, v = calc(False, False)
            alte = {calc(na, nb, t)[4] for na, nb in itertools.product((False, True), repeat=2) for t in ((), (True, False), (False, True))}  # toate cele 12 combinații
            T = {t: sum((e(x, a) == "da", e(x, b) == "da") == t for x in bune) for t in ((True, False), (False, True))}; V[a, b], sens[a, b] = v, sorted(alte - {v})
            print(f"  {a} → {b}: {A} → {B}, diferență {100 * (A - B) / n:+.1f} puncte | numai {a} {T[True, False]}, numai {b} {T[False, True]} | întrebări mai bune {plus}, mai rele {minus} | {v}" + (f" – SENSIBIL, în control iese și {', '.join(sens[a, b])}" if sens[a, b] else ""))
        rez[m] = {"n": n, "inventate": {v: sum(e(x, v) == "da" for x in bune) for v in VARIANTE}, "verdicte": V, "sensibil": any(sens.values()), "concluzie": concluzie(V)}
        print(f"  ÎNTÂI: când null este înlocuit cu text, {rez[m]['inventate']['gol']} → {rez[m]['inventate']['anuntat']} invenții: {V['gol', 'anuntat']}")
        print(f"  CONCLUZIE: {rez[m]['concluzie']}" + (" (sensibilă)" if rez[m]["sensibil"] else ""))
    t = {rez[m]["concluzie"].split(":")[0] for m in MODELE}; s = any(rez[m].get("sensibil") for m in MODELE); rez["comun"] = t.pop() if len(t) == 1 else None
    print("\nLa ambele modele: " + (rez["comun"] or "concluziile diferă; se raportează separat") + (" (sensibilă)" if s else "")); return rez


def main():
    if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(); p.add_argument("model", nargs="?", choices=MODELE); p.add_argument("--proba", action="store_true"); p.add_argument("--foaie", action="store_true"); p.add_argument("--raport"); a = p.parse_args()
    if a.foaie: foaie()
    elif a.raport: raport(a.raport)
    elif a.model: ruleaza(a.model, a.proba)
    else: p.print_help()


if __name__ == "__main__": main()
