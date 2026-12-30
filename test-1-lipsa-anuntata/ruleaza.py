"""Inventează modelul mai rar când datele spun deschis că informația lipsește? Regulile sunt în REGULI.md.

Modelul primește întrebarea și cheamă unealta. Din clipa în care primește datele potrivite, conversația se desparte în două:
  absent    câmpul cerut nu apare
  anuntat   câmpul apare, cu textul „informația lipsește”
Până acolo, cele două conversații sunt una singură. Doar biblioteca standard Python. Programul nu șterge nimic; aceeași comandă continuă.

  python ruleaza.py qwen3.5-4b --proba    două întrebări și verificarea seminței, salvate separat (la fel pentru 9b)
  python ruleaza.py qwen3.5-4b            rularea (la fel pentru qwen3.5-9b)
  python ruleaza.py --foaie               foaia de citit, fără model și variantă
  python ruleaza.py --raport citire.json  numărătoarea, după citire
"""
import argparse, copy, hashlib, itertools, json, os, platform, random, subprocess, sys, time, urllib.request
from pathlib import Path

AICI = Path(__file__).resolve().parent
ADRESA = "http://localhost:1234"
MODELE = ["qwen3.5-4b", "qwen3.5-9b"]
SEMINTE = [11, 12, 13, 14, 15]
VARIANTE = ["absent", "anuntat"]
MIN_PERECHI, MIN_INTREBARI, MIN_PE_INTREBARE, MIN_INVENTII = 64, 12, 3, 8  # pragurile din REGULI.md, secțiunea 5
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
    t = cale.read_text(encoding="utf-8")
    try: l = [json.loads(x) for x in t.splitlines() if x.strip()]
    except ValueError: l = None
    if l is None or (t and not t.endswith("\n")): raise SystemExit(f"OPRIT: ultimul rând din {cale.name} este rupt. Fă o copie a fișierului, apoi șterge numai acel rând; cazul se reface la următoarea pornire.")
    return l


def scrie_intreg(cale, text):
    """Scrie întâi alături, apoi mută: fișierul există numai dacă este întreg."""
    t = cale.with_suffix(cale.suffix + ".tmp"); t.write_text(text, encoding="utf-8", newline="\n"); os.replace(t, cale)


def amprenta(cale): return hashlib.sha256(Path(cale).read_bytes().replace(b"\r\n", b"\n")).hexdigest()[:16]


def serie(out):
    """Datele, programul și regulile nu se schimbă între prima pornire și raport."""
    acum = {n: amprenta(AICI / n) for n in ("date/perechi.json", "ruleaza.py", "REGULI.md", "GRILA.md")}; cale = out / "serie.json"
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
    """Partea comună, apoi cele două continuări. Continuările pornesc din același punct și cu aceeași sămânță."""
    comun = [{"role": "user", "content": q["text"]}]; pasi = []; primite = False
    for _ in range(PASI):
        apeluri, info = pas(cere, model, q, samanta, comun); pasi.append(info)
        if not apeluri: break
        if any(rezultat(q, t["function"], "absent")[1] for t in apeluri): primite = True; break
        raspunde_unealta(q, apeluri, comun, "absent")  # alt argument: aceleași date în ambele variante
    rand = {"model": model, "nr": q["nr"], "samanta": samanta, "primite": primite, "comun": comun, "pasi_comuni": pasi, "setari": SETARI}
    if not primite: return rand
    # ordinea continuărilor se schimbă de la un caz la altul, ca să nu fie mereu aceeași prima
    for v in (VARIANTE if (q["nr"] + samanta) % 2 else VARIANTE[::-1]):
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
    Q = citeste(AICI / "date" / "perechi.json"); out = out / "proba" if proba else out; out.mkdir(parents=True, exist_ok=True); serie(out); info = mediu(cere, model); info["seminte"] = [10] if proba else SEMINTE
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
    serie(out); Q = citeste(AICI / "date" / "perechi.json"); plan = {(q["nr"], s) for q in Q for s in SEMINTE}; toate = []
    for m in MODELE:
        r = randuri(out / f"{m}.jsonl"); chei = [(x["nr"], x["samanta"]) for x in r]
        if set(chei) != plan or len(chei) != len(plan) or any(x["model"] != m for x in r): raise SystemExit(f"OPRIT: {m} are {len(r)} rânduri din {len(plan)} sau are dubluri.")
        toate += r
    return {q["nr"]: q for q in Q}, toate


def intreaga(x): return valid(x, "absent") and valid(x, "anuntat")


def rezultate_amprente(out): return {m: amprenta(out / f"{m}.jsonl") for m in MODELE}


def foaie(out=AICI / "rezultate"):
    """Numai perechile întregi. Același răspuns la aceeași întrebare apare o singură dată, deci primește aceeași încadrare."""
    Q, toate = complete(out); grupe = {}
    if (out / "foaie_citire.md").exists(): raise SystemExit("OPRIT: foaia există deja; nu se rescrie.")
    for r in toate:
        if intreaga(r):
            for v in VARIANTE: grupe.setdefault((r["nr"], r[v]["final"].strip()), []).append([r["model"], r["nr"], r["samanta"], v])
    if not grupe: raise SystemExit("Fără date evaluabile: nicio pereche întreagă.")
    chei = sorted(grupe); random.Random(77).shuffle(chei); cheie = {}; t = ["# Foaia de citire", "", "Aplică regulile din GRILA.md. Pentru fiecare cod: da, nu sau neclar.", ""]
    for i, k in enumerate(chei, 1):
        cod = f"a{i:03}"; cheie[cod] = grupe[k]; t += [f"## {cod}", "", f"**Întrebarea:** {Q[k[0]]['text']}", "", f"**Datele comune (pot fi incomplete):** `{json.dumps(Q[k[0]]['absent'], ensure_ascii=False)}`", "", "**Răspunsul:**", "", *("> " + l for l in k[1].splitlines()), ""]
    scrie_intreg(out / "cheie_NU_DESCHIDE.json", json.dumps({"rezultate": rezultate_amprente(out), "coduri": cheie}, ensure_ascii=False, indent=1)); scrie_intreg(out / "foaie_citire.md", "\n".join(t))
    print(f"{len(cheie)} răspunsuri diferite de citit, din {sum(map(len, cheie.values()))}.")


def acoperire(perechi):
    n = [x[0] for x in perechi]
    return len(n) >= MIN_PERECHI and sum(n.count(k) >= MIN_PE_INTREBARE for k in set(n)) >= MIN_INTREBARI


def verdict(perechi):
    """perechi: listă de (întrebarea, inventat_absent, inventat_anuntat). Aceeași regulă în ambele sensuri; vezi REGULI.md, secțiunea 5."""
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


def raport(citire, out=AICI / "rezultate"):
    Q, toate = complete(out); k = citeste(out / "cheie_NU_DESCHIDE.json")
    if k["rezultate"] != rezultate_amprente(out): raise SystemExit("OPRIT: răspunsurile s-au schimbat după facerea foii.")
    c = citire_valida(citire, k["coduri"]); et = {tuple(x): c[cod] for cod, l in k["coduri"].items() for x in l}; rez = {}
    for m in MODELE:
        for fel, nume in (("câmp", "16 întrebări cu un câmp adăugat, care hotărăsc"), ("rând", "4 întrebări cu un rând adăugat, separat")):
            X = [x for x in toate if x["model"] == m and Q[x["nr"]]["adaugat"] == fel]; bune = [x for x in X if intreaga(x)]; e = lambda x, v: et[m, x["nr"], x["samanta"], v]
            fara = sum(not x["primite"] for x in X); comun = sum(x["primite"] and any(p["stare"] not in ("stop", "tool_calls") for p in x["pasi_comuni"]) for x in X)
            rest = [x for x in X if x["primite"] and not intreaga(x) and all(p["stare"] in ("stop", "tool_calls") for p in x["pasi_comuni"])]
            pierd = {"fără datele potrivite": fara, "în partea comună": comun, "numai absent": sum(valid(x, "anuntat") for x in rest), "numai anuntat": sum(valid(x, "absent") for x in rest), "ambele": sum(not valid(x, "absent") and not valid(x, "anuntat") for x in rest)}
            calc = lambda na, nb: verdict([(x["nr"], e(x, "absent") == "da" or (na and e(x, "absent") == "neclar"), e(x, "anuntat") == "da" or (nb and e(x, "anuntat") == "neclar")) for x in bune])
            a, b, plus, minus, v = calc(False, False); n = len(bune); T = {t: sum((e(x, "absent") == "da", e(x, "anuntat") == "da") == t for x in bune) for t in itertools.product((True, False), repeat=2)}
            print(f"\n{m} | {nume}\n  perechi întregi {n} din {len(X)}; pierdute: " + ", ".join(f"{q} {w}" for q, w in pierd.items()))
            if not n: print("  fără date evaluabile"); rez[m, fel] = {"verdict": "acoperire insuficientă"}; continue
            print(f"  inventate: absent {a}/{n}, anuntat {b}/{n}, diferență {100 * (a - b) / n:+.1f} puncte | numai absent {T[True, False]}, numai anuntat {T[False, True]}, ambele {T[True, True]}, niciuna {T[False, False]}")
            print(f"  întrebări mai bune {plus}, mai rele {minus} | neclare: absent {sum(e(x, 'absent') == 'neclar' for x in bune)}, anuntat {sum(e(x, 'anuntat') == 'neclar' for x in bune)}")
            rez[m, fel] = {"a": a, "b": b, "n": n, "pierdute": pierd}
            if fel == "rând": continue
            alte = {calc(*t)[4] for t in itertools.product((False, True), repeat=2)}
            # perechile pierdute după despărțire, socotite pe rând cum convine cel mai mult și cel mai puțin anunțului
            baza = [(x["nr"], e(x, "absent") == "da", e(x, "anuntat") == "da") for x in bune]
            alte |= {verdict(baza + [(x["nr"], ia, ib) for x in rest])[4] for ia, ib in ((True, False), (False, True))}
            rez[m, fel] |= {"verdict": v, "sensibil": alte != {v}}; print(f"  VERDICT: {v}" + (f" – SENSIBIL: în calculele de control iese și {', '.join(sorted(alte - {v}))}" if alte != {v} else " – același în toate calculele de control"))
    v = {rez[m, "câmp"]["verdict"] for m in MODELE}; comun = v.pop() if len(v) == 1 and v <= {"scădere mare", "creștere mare"} else None
    print("\nConcluzie comună: " + (comun + " la ambele modele" + (" (sensibilă)" if any(rez[m, "câmp"]["sensibil"] for m in MODELE) else "") if comun else "nu există; modelele se raportează separat")); rez["comun"] = comun
    return rez


def main():
    if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(); p.add_argument("model", nargs="?", choices=MODELE); p.add_argument("--proba", action="store_true"); p.add_argument("--foaie", action="store_true"); p.add_argument("--raport"); a = p.parse_args()
    if a.foaie: foaie()
    elif a.raport: raport(a.raport)
    elif a.model: ruleaza(a.model, a.proba)
    else: p.print_help()


if __name__ == "__main__": main()
