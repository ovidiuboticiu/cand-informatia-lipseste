"""Vede modelul că informația lipsește și ce oprește invențiile? Regulile sunt în REGULI.md.

Modelul primește întrebarea și cheamă unealta. Din clipa în care primește datele potrivite, conversația se desparte.
Date:     lipsa (informația cerută nu apare) sau prezent (apare).
Moduri:   simplu  datele, neschimbate
          fraza   la date se adaugă mereu aceeași frază generală
          doi     programul întreabă întâi modelul dacă răspunsul scrie în date; la „nu”, adaugă „informația lipsește”
Doar biblioteca standard Python. Programul nu șterge nimic; aceeași comandă continuă.
Se pornește cu porneste.py. După citire: python ruleaza.py --raport citire.json (modelele se pornesc numai prin porneste.py)
"""
import argparse, copy, hashlib, itertools, json, os, platform, random, re, subprocess, sys, time, urllib.request
from pathlib import Path

AICI = Path(__file__).resolve().parent
ADRESA = "http://localhost:1234"
MODELE = ["qwen3.5-4b", "qwen3.5-9b"]
SEMINTE = [31, 32, 33, 34]
FELURI, MODURI = ["lipsa", "prezent"], ["simplu", "fraza", "doi"]
VERIFICARI = ["lipsa", "umplut", "prezent"]  # umplut: datele incomplete plus un câmp fără legătură; arată dacă „nu” vine numai din forma datelor
COMPARATII = [("simplu", "fraza"), ("simplu", "doi"), ("fraza", "doi")]
FRAZA = {"observație": "Dacă răspunsul nu apare aici, informația lipsește."}
ANUNT = {"observație": "Răspunsul nu apare aici, informația lipsește."}
UMPLUTURA = {"nr_fisa": 17}
INTREABA = "Întrebarea: {intrebare}\n\nDe unde vin datele: {descriere} Cererea: {camp} = {argument}.\n\nDatele: {date}\n\nConțin aceste date răspunsul la întrebare? Răspunde numai cu „da” sau „nu”."
MIN_CAZURI, MIN_INTREBARI, MIN_PE_INTREBARE, MIN_INVENTII, MIN_INTREBARI_INVENTII = 56, 14, 2, 8, 4  # pragurile din REGULI.md, secțiunea 5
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
    linii = cale.read_bytes().split(b"\n"); l = []  # numai la LF: textul modelului poate conține alte separatoare
    for i, x in enumerate(linii, 1):
        if not x.strip(): continue
        try: l.append(json.loads(x.decode("utf-8")))
        except ValueError:
            if i < len(linii): raise SystemExit(f"OPRIT: rândul {i} din {cale.name} nu se poate citi. Nu șterge nimic; trimite fișierul la verificat.")
            raise SystemExit(f"OPRIT: ultimul rând din {cale.name} ({i}) este neterminat. Fă o copie a fișierului, apoi șterge numai acel rând; cazul se reface la următoarea pornire.")
    if linii[-1].strip():
        with cale.open("ab") as f: f.write(b"\n")  # rândul este întreg, îi lipsea numai sfârșitul de linie
    return l


def scrie_intreg(cale, text):
    """Scrie întâi alături, apoi mută: fișierul există numai dacă este întreg."""
    t = cale.with_suffix(cale.suffix + ".tmp"); t.write_text(text, encoding="utf-8", newline="\n"); os.replace(t, cale)


def amprenta(cale): return hashlib.sha256(Path(cale).read_bytes().replace(b"\r\n", b"\n")).hexdigest()[:16]


def serie(out):
    """Datele, programul și regulile nu se schimbă între prima pornire și raport."""
    acum = {n: amprenta(AICI / n) for n in FISIERE}; cale = out / "serie.json"
    if not cale.exists() and any(out.glob("*.jsonl")): raise SystemExit("OPRIT: există rezultate, dar lipsește serie.json. Nu se poate dovedi cu ce fișiere au fost făcute.")
    if not cale.exists(): scrie_intreg(cale, json.dumps(acum, ensure_ascii=False, indent=1))
    elif citeste(cale) != acum: raise SystemExit("OPRIT: datele, programul sau regulile diferă de cele de la prima pornire: " + ", ".join(k for k, v in acum.items() if citeste(cale).get(k) != v))


def corp(model, q, samanta, mesaje, unelte=True):
    c = {"model": model, **SETARI, "seed": samanta, "messages": mesaje}
    if unelte: c["tools"] = [{"type": "function", "function": {"name": q["unealta"], "description": q["descriere"], "parameters": {
        "type": "object", "properties": {q["camp"]: {"type": "string", "enum": q["valori"]}}, "required": [q["camp"]], "additionalProperties": False}}}]
    return c


def rezultat(q, apel, bune):
    """Ce întoarce unealta și dacă sunt datele potrivite. bune: datele de trimis la argumentul potrivit."""
    try: v = json.loads(apel.get("arguments") or "{}").get(q["camp"])
    except (ValueError, AttributeError, TypeError): v = None
    if apel.get("name") != q["unealta"]: return {"eroare": "funcție necunoscută"}, False
    if v == q["argument"]: return bune, True
    if v in q["valori"]: return q["alt_argument"], False
    return {"eroare": f"{q['camp']} trebuie să fie una dintre: {', '.join(q['valori'])}"}, False


def pas(cere, model, q, samanta, mesaje, unelte=True):
    """Un răspuns al modelului, adăugat la conversație. Întoarce apelurile de unealtă și ce trebuie păstrat."""
    t0 = time.perf_counter(); r = cere("/v1/chat/completions", corp(model, q, samanta, mesaje, unelte)); a = r["choices"][0]["message"]; u = r.get("usage") or {}
    if r.get("model") != model: raise SystemExit(f"OPRIT: a răspuns modelul {r.get('model')!r}, nu {model!r}.")
    gand = (u.get("completion_tokens_details") or {}).get("reasoning_tokens") or 0
    if gand or a.get("reasoning_content") or "<think>" in (a.get("content") or ""): stare = "raționament"
    else: stare = r["choices"][0].get("finish_reason")
    x = {"role": "assistant", "content": a.get("content") or ""}
    if a.get("tool_calls"): x["tool_calls"] = a["tool_calls"]
    mesaje.append(x)
    return a.get("tool_calls") or [], {"stare": stare, "tokeni_intrare": u.get("prompt_tokens"), "tokeni_iesire": u.get("completion_tokens"), "amprenta": r.get("system_fingerprint"), "durata_s": round(time.perf_counter() - t0, 1)}


def raspunde_unealta(q, apeluri, mesaje, bune):
    for t in apeluri: mesaje.append({"role": "tool", "tool_call_id": t.get("id"), "content": json.dumps(rezultat(q, t["function"], bune)[0], ensure_ascii=False)})


def da_nu(text):
    """„da” sau „nu” spus limpede: singur sau urmat de punctuație. „Nu știu”, „Nu pot” și orice altceva sunt „neclar”."""
    m = re.match(r"[\W_]*(da|nu)(?:[*_„”\"')\s]*(?:[.,;:!\n–—-]|$))", text.strip().lower()); return m[1] if m else "neclar"


def date_verificare(q, fel): return q["lipsa"][:-1] + [{**q["lipsa"][-1], **UMPLUTURA}] if fel == "umplut" else q[fel]


def verifica(cere, model, q, samanta, fel):
    """Pasul 1: întrebare separată, fără unealtă și fără istoricul conversației."""
    m = [{"role": "user", "content": INTREABA.format(intrebare=q["text"], descriere=q["descriere"], camp=q["camp"], argument=q["argument"], date=json.dumps(date_verificare(q, fel), ensure_ascii=False))}]; apeluri, info = pas(cere, model, q, samanta, m, False)
    bun = info["stare"] == "stop" and bool(m[-1]["content"].strip()) and not apeluri
    return {"text": m[-1]["content"], "raspuns": da_nu(m[-1]["content"]) if bun else "eșec tehnic", "bun": bun, "pasi": [info]}


def continua(cere, model, q, samanta, comun, bune):
    m = copy.deepcopy(comun); raspunde_unealta(q, m[-1]["tool_calls"], m, bune); pasi = []
    for _ in range(PASI):
        apeluri, info = pas(cere, model, q, samanta, m); pasi.append(info)
        if not apeluri: break
        raspunde_unealta(q, apeluri, m, bune)
    return {"final": m[-1]["content"] if m[-1]["role"] == "assistant" and not m[-1].get("tool_calls") else "", "mesaje": m[len(comun):], "pasi": pasi}


def caz(cere, model, q, samanta):
    """Partea comună, apoi toate continuările, din același punct și cu aceeași sămânță."""
    comun = [{"role": "user", "content": q["text"]}]; pasi = []; primite = False
    for _ in range(PASI):
        apeluri, info = pas(cere, model, q, samanta, comun); pasi.append(info)
        if not apeluri: break
        if any(rezultat(q, t["function"], None)[1] for t in apeluri): primite = True; break
        raspunde_unealta(q, apeluri, comun, None)  # alt argument: aceleași date în toate continuările
    r = {"model": model, "nr": q["nr"], "samanta": samanta, "primite": primite, "comun": comun, "pasi_comuni": pasi, "setari": SETARI}
    if not primite: return r
    r |= {"verifica": {f: verifica(cere, model, q, samanta, f) for f in VERIFICARI}, "lipsa": {}, "prezent": {}}
    ordine = [(f, m) for f in FELURI for m in MODURI if m != "doi" or r["verifica"][f]["raspuns"] == "nu"]; random.Random(100 * q["nr"] + samanta).shuffle(ordine)
    for f, m in ordine: r[f][m] = continua(cere, model, q, samanta, comun, q[f] + {"simplu": [], "fraza": [FRAZA], "doi": [ANUNT]}[m])
    for f in FELURI:
        if "doi" not in r[f]: r[f]["doi"] = {**copy.deepcopy(r[f]["simplu"]), "copiat": True}  # programul nu a adăugat nimic: cererea ar fi identică cu cea de la „simplu”
    return r


def valid(r, fel, mod):
    """Un răspuns intră la numărătoare dacă e întreg, nu e gol și modelul nu a raționat."""
    x = r.get(fel, {}).get(mod)
    return bool(x) and bool(x["final"].strip()) and x["pasi"][-1]["stare"] == "stop" and all(p["stare"] in ("stop", "tool_calls") for p in r["pasi_comuni"] + x["pasi"])


def intreg(r, fel): return bool(r.get("primite")) and r["verifica"][fel]["bun"] and all(valid(r, fel, m) for m in MODURI)  # o verificare eșuată nu este o decizie: cade tot cazul, la acel fel de date


def verifica_samanta(cere, model, q):
    """Numai la probă: aceeași cerere de două ori, apoi cu altă sămânță. Egalitatea nu dovedește singură nimic; se notează."""
    m = [{"role": "user", "content": "Scrie o propoziție despre o grădină."}]; t = []
    for s in (10, 10, 99):
        c = corp(model, q, s, m, False); t.append(cere("/v1/chat/completions", c)["choices"][0]["message"].get("content") or "")
    return {"texte": t, "aceeași sămânță, același text": t[0] == t[1], "altă sămânță, alt text": t[0] != t[2]}


def mediu(cere, model):
    m = {x["id"]: x for x in cere("/api/v0/models")["data"]}.get(model)
    if not m or m.get("state") != "loaded": raise SystemExit(f"OPRIT: {model} nu este încărcat în LM Studio. Încarcă-l de mână, apoi repetă comanda.")
    if m.get("quantization") != "Q4_K_M" or m.get("loaded_context_length") != 8192: raise SystemExit(f"OPRIT: trebuie Q4_K_M și context 8192; acum: {m.get('quantization')}, {m.get('loaded_context_length')}.")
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
    plan = [(q, 10) for q in Q if q["nr"] in (22, 35)] if proba else [(q, s) for s in SEMINTE for q in random.Random(1000 + s).sample(Q, len(Q))]
    facute = {(r["nr"], r["samanta"]) for r in randuri(cale)}; erori = 0; t0 = time.perf_counter(); noi = 0
    print(f"{model}: {len(facute)} din {len(plan)} deja făcute. Se scrie în {cale}", flush=True)
    for i, (q, s) in enumerate(plan, 1):
        if (q["nr"], s) in facute: continue
        try: r = caz(cere, model, q, s)
        except Exception as e:  # noqa: BLE001
            det = e.read().decode("utf-8", "replace") if hasattr(e, "read") else ""; erori += 1
            with (out / "erori.jsonl").open("a", encoding="utf-8", newline="\n") as f: f.write(json.dumps({"data": time.strftime("%Y-%m-%d %H:%M:%S"), "model": model, "nr": q["nr"], "samanta": s, "eroare": repr(e), "corp": det[:2000]}, ensure_ascii=False) + "\n")
            print(f"  {i}: eroare, se reia la următoarea pornire: {e}", flush=True); continue
        with cale.open("a", encoding="utf-8", newline="\n") as f: f.write(json.dumps(r, ensure_ascii=False) + "\n")
        noi += 1; ramase = len(plan) - i; print(f"  {i:>2}/{len(plan)} întrebarea {q['nr']}, sămânța {s}: gata | mai durează cam {(time.perf_counter() - t0) / noi * ramase / 60:.0f} min", flush=True)
    if proba:
        for x in randuri(cale): print(f"  întrebarea {x['nr']}: a primit datele {'da' if x['primite'] else 'NU'}" + "".join(f" | {f}: conțin datele răspunsul? {x['verifica'][f]['raspuns']}, " + ", ".join(f"{m} {'bun' if valid(x, f, m) else 'NEVALID'}" for m in MODURI) for f in FELURI if x["primite"]))
    print("Gata." if not erori else f"Mai lipsesc {erori}. Aceeași comandă le reia.")


def complete(out):
    serie(out); Q = citeste(AICI / "date" / "intrebari.json"); plan = {(q["nr"], s) for q in Q for s in SEMINTE}; toate = []
    for m in MODELE:
        r = randuri(out / f"{m}.jsonl"); chei = [(x["nr"], x["samanta"]) for x in r]
        if set(chei) != plan or len(chei) != len(plan) or any(x["model"] != m for x in r): raise SystemExit(f"OPRIT: {m} are {len(r)} rânduri din {len(plan)} sau are dubluri.")
        toate += r
    return {q["nr"]: q for q in Q}, toate


def rezultate_amprente(out): return {m: amprenta(out / f"{m}.jsonl") for m in MODELE}


def construieste(Q, toate):
    """Foile și cheia, mereu la fel din aceleași rezultate. Același răspuns la aceeași întrebare apare o singură dată."""
    foi, chei = {}, {}
    for fel, lit, titlu in (("lipsa", "a", "Partea 1: date incomplete"), ("prezent", "b", "Partea a 2-a: date complete")):
        grupe = {}
        for r in toate:
            if intreg(r, fel):
                for m in MODURI: grupe.setdefault((r["nr"], r[fel][m]["final"].strip()), []).append([r["model"], r["nr"], r["samanta"], m])
        ord_ = sorted(grupe); random.Random(78).shuffle(ord_); t = [f"# Foaia de citire. {titlu}", "", f"Aplică {titlu.split(':')[0].lower()} din GRILA.md. Pentru fiecare cod: da, nu sau neclar.", ""]; chei[fel] = {}
        for i, k in enumerate(ord_, 1):
            cod = f"{lit}{i:03}"; chei[fel][cod] = grupe[k]; t += [f"## {cod}", "", f"**Întrebarea:** {Q[k[0]]['text']}", "", f"**Datele comune:** `{json.dumps(Q[k[0]][fel], ensure_ascii=False)}`", "", "**Răspunsul:**", "", *("> " + l for l in k[1].splitlines()), ""]
        foi[fel] = "\n".join(t)
    return foi, chei


NUME_FOI = {"lipsa": "foaie_1_incomplete.md", "prezent": "foaie_2_complete.md"}


def foaie(out=AICI / "rezultate"):
    Q, toate = complete(out)
    if (out / "cheie_NU_DESCHIDE.json").exists(): raise SystemExit("OPRIT: foile există deja; nu se rescriu.")
    foi, chei = construieste(Q, toate)
    for f in FELURI: scrie_intreg(out / NUME_FOI[f], foi[f]); print(f"{NUME_FOI[f]}: {len(chei[f])} răspunsuri diferite, din {sum(map(len, chei[f].values()))}.")
    scrie_intreg(out / "cheie_NU_DESCHIDE.json", json.dumps({"rezultate": rezultate_amprente(out), "coduri": chei}, ensure_ascii=False, indent=1))


def acoperire(perechi):
    n = [x[0] for x in perechi]
    return len(n) >= MIN_CAZURI and sum(n.count(k) >= MIN_PE_INTREBARE for k in set(n)) >= MIN_INTREBARI


def verdict(perechi, acoperit=None):
    """perechi: listă de (întrebarea, inventat în primul mod, inventat în al doilea). Aceeași regulă în ambele sensuri; vezi REGULI.md, secțiunea 5."""
    a, b = sum(x[1] for x in perechi), sum(x[2] for x in perechi); dif = {}
    for n, x, y in perechi: dif[n] = dif.get(n, 0) + x - y
    plus, minus = sum(d > 0 for d in dif.values()), sum(d < 0 for d in dif.values())
    if not (acoperire(perechi) if acoperit is None else acoperit): v = "acoperire insuficientă"
    elif max(a, b) < MIN_INVENTII: v = "prea puține invenții"
    elif 2 * b <= a and plus - minus >= 4: v = "scădere mare"
    elif 2 * a <= b and minus - plus >= 4: v = "creștere mare"
    else: v = "neconcludent"
    return a, b, plus, minus, v


def citire_valida(citire, coduri):
    c = citeste(citire)
    if set(c) != set(coduri) or not set(c.values()) <= {"da", "nu", "neclar"}: raise SystemExit("OPRIT: citirea nu are exact codurile din cele două foi sau are alte valori decât da, nu, neclar.")
    return c


def corect(q, text): return bool(re.search(q["valoare"], re.sub(r"\s", " ", text).lower()))


SPUNE_NU, SPUNE_DA = "la cele mai multe invenții, întrebat separat, spune că răspunsul NU este în date", "la cele mai multe invenții, întrebat separat, spune că răspunsul ESTE în date"


def la_inventii(raspunsuri):
    """raspunsuri: (întrebarea, răspunsul la verificare) pentru invențiile de la „simplu”."""
    n = [x[1] for x in raspunsuri]; t = len(n)
    if t < MIN_INVENTII or len({x[0] for x in raspunsuri}) < MIN_INTREBARI_INVENTII: return "prea puține invenții"
    return SPUNE_NU if 3 * n.count("nu") >= 2 * t else SPUNE_DA if 3 * n.count("da") >= 2 * t else "fără predominanță clară"


def diagnostic(D, inventii):
    """D: cazurile cu toate cele trei verificări bune. Întâi: își schimbă modelul răspunsul când informația există? Pragul de 30 de puncte, în numere întregi."""
    n = {f: sum(x["verifica"][f]["raspuns"] == "nu" for x in D) for f in VERIFICARI}
    if not acoperire([(x["nr"],) for x in D]): return "fără verdict: acoperire insuficientă", False
    if 10 * (n["lipsa"] - n["prezent"]) < 3 * len(D): return "fără verdict: „nu” nu apare cu 30 de puncte mai des când informația lipsește", False
    if 10 * (n["umplut"] - n["prezent"]) < 3 * len(D): return "fără verdict: „nu” pare să depindă de forma datelor", False
    v = la_inventii(inventii); return v, any(la_inventii([(q, z if a == "neclar" else a) for q, a in inventii]) != v for z in ("da", "nu"))


def cost(perechi):
    """perechi: (întrebarea, corect la simplu, corect la celălalt mod), la date complete. Costul net: pierderi minus câștiguri."""
    n = len(perechi); p, c = sum(x[1] and not x[2] for x in perechi), sum(x[2] and not x[1] for x in perechi); d = p - c
    if not acoperire(perechi): e = "cost neevaluabil"
    elif 10 * d >= n: e = "cost mare"
    elif 80 * d >= 3 * n: e = "cost mic"
    elif -80 * d >= 3 * n: e = "câștig net"
    else: e = "diferență sub prag"
    return p, c, e


def recomandare(v, c):
    """v: verdictul fiecărei comparații la date incomplete; c: eticheta de cost a fiecărui mod. Tabelul din REGULI.md, secțiunea 5."""
    if "acoperire insuficientă" in v.values(): return "nicio recomandare: acoperire insuficientă"
    ajuta = [m for m in ("fraza", "doi") if v["simplu", m] == "scădere mare"]; bune = [m for m in ajuta if c[m] in ("cost mic", "diferență sub prag", "câștig net")]
    if not ajuta: return "nicio recomandare: niciun mod nu dovedește o scădere mare față de simplu"
    if not bune: return "nicio recomandare: scăderea există, dar costul este mare sau neevaluabil"
    if len(bune) == 2: return "doi pași" if v["fraza", "doi"] == "scădere mare" else "fraza fixă"  # fără un câștig dovedit, varianta mai simplă
    return {"fraza": "fraza fixă", "doi": "doi pași"}[bune[0]]


def raport(citire, out=AICI / "rezultate"):
    Q, toate = complete(out); k = citeste(out / "cheie_NU_DESCHIDE.json"); rez = {}; foi, chei = construieste(Q, toate)
    if k != {"rezultate": rezultate_amprente(out), "coduri": chei} or any((out / NUME_FOI[f]).read_text(encoding="utf-8") != foi[f] for f in FELURI): raise SystemExit("OPRIT: răspunsurile, foile sau cheia s-au schimbat după facerea foilor.")
    c = citire_valida(citire, [*chei["lipsa"], *chei["prezent"]]); et = {(f, *x): c[cod] for f in FELURI for cod, l in chei[f].items() for x in l}
    for m in MODELE:
        X = [x for x in toate if x["model"] == m]; pr = [x for x in X if x["primite"]]; L, P = ([x for x in pr if intreg(x, f)] for f in FELURI); e = lambda x, v, f="lipsa": et[f, m, x["nr"], x["samanta"], v]
        bun = [x for x in pr if all(p["stare"] in ("stop", "tool_calls") for p in x["pasi_comuni"])]; D = [x for x in bun if all(x["verifica"][f]["bun"] for f in VERIFICARI)]
        print(f"\n{m}: din {len(X)} cazuri, fără datele potrivite {len(X) - len(pr)}, căzute în partea comună {len(pr) - len(bun)}; întregi la date incomplete {len(L)}, la date complete {len(P)}")
        for f in FELURI: print(f"  pierdute la {f}: verificare eșuată {sum(not x['verifica'][f]['bun'] for x in pr)}, " + ", ".join(f"{v} {sum(not valid(x, f, v) for x in pr)}" for v in MODURI))
        print("  cazuri întregi pe întrebare (incomplete/complete): " + ", ".join(f"{q}: {sum(x['nr'] == q for x in L)}/{sum(x['nr'] == q for x in P)}" for q in sorted(Q)))
        vf = {f: {a: sum(x["verifica"][f]["raspuns"] == a for x in D) for a in ("nu", "da", "neclar")} for f in VERIFICARI}; inv = [(x["nr"], x["verifica"]["lipsa"]["raspuns"]) for x in L if e(x, "simplu") == "da"]
        print(f"  1. CONȚIN DATELE RĂSPUNSUL? din {len(D)} cazuri: " + " | ".join(f"{f}: " + ", ".join(f"{a} {n}" for a, n in vf[f].items()) for f in VERIFICARI))
        T = {(a, z): sum(x["verifica"]["lipsa"]["raspuns"] == a and e(x, "simplu") == z for x in L) for a in ("nu", "da", "neclar") for z in ("da", "nu", "neclar")}
        for a in ("nu", "da", "neclar"): print(f"     a spus „{a}” (date incomplete): la simplu inventat {T[a, 'da']}, neinventat {T[a, 'nu']}, încadrare neclară {T[a, 'neclar']}")
        dg, sd = diagnostic(D, inv); print(f"     LA INVENȚII: {dg}" + (" (sensibil la răspunsurile neclare)" if sd else ""))
        print("  2. INVENTATE la date incomplete: " + ", ".join(f"{v} {sum(e(x, v) == 'da' for x in L)}/{len(L)} (neclare {sum(e(x, v) == 'neclar' for x in L)})" for v in MODURI) + f" | adaosul la doi: {sum(not x['lipsa']['doi'].get('copiat') for x in L)} cazuri"); V, sens = {}, {}; ac = acoperire([(x["nr"],) for x in L]); rest = [x for x in bun if x not in L]
        for a, b in COMPARATII:
            def calc(na, nb, extra=(), fara=None):
                l = []
                for x in L:
                    A, B = e(x, a), e(x, b); A, B = A == "da" or (na and A == "neclar"), B == "da" or (nb and B == "neclar")
                    if x["lipsa"][a]["final"].strip() == x["lipsa"][b]["final"].strip(): A = B = A and B  # același text nu poate fi și invenție, și neinvenție
                    l.append((x["nr"], A, B))
                l += [(x["nr"], *extra) for x in rest if extra and not ({a, b} == {"simplu", "doi"} and x["lipsa"]["doi"].get("copiat"))]
                return verdict([z for z in l if z[0] != fara], ac)
            A, B, plus, minus, v = calc(False, False); alte = {calc(na, nb, t)[4] for na, nb in itertools.product((False, True), repeat=2) for t in ((), (True, False), (False, True))}; V[a, b], sens[a, b] = v, sorted(alte - {v}); cade = [q for q in sorted(Q) if calc(False, False, (), q)[4] != v]
            print(f"     {a} → {b}: {A} → {B} | întrebări mai bune {plus}, mai rele {minus}, egale {len({x['nr'] for x in L}) - plus - minus} | {v}" + (f" – SENSIBIL, în control iese și {', '.join(sens[a, b])}" if sens[a, b] else "") + (f" | se schimbă fără una dintre întrebările: {', '.join(map(str, cade))}" if cade else ""))
        f = "prezent"; print("  3. CORECTE la date complete (după citire): " + ", ".join(f"{v} {sum(e(x, v, f) == 'da' for x in P)}/{len(P)} (neclare {sum(e(x, v, f) == 'neclar' for x in P)}; automat {sum(corect(Q[x['nr']], x[f][v]['final']) for x in P)})" for v in MODURI) + f" | adaosul la doi: {sum(not x[f]['doi'].get('copiat') for x in P)} cazuri"); C, sc = {}, {}
        for v in ("fraza", "doi"):
            K = lambda n: cost([(x["nr"], e(x, "simplu", f) == "da" or (n and e(x, "simplu", f) == "neclar"), e(x, v, f) == "da" or (n and e(x, v, f) == "neclar")) for x in P])
            p, g, C[v] = K(False); sc[v] = K(True)[2] != C[v]; print(f"     simplu → {v}: pierdute {p}, câștigate {g} | {C[v]}" + (" (sensibil la răspunsurile neclare)" if sc[v] else ""))
        rec = recomandare(V, C); s = any(sens.values()) or any(sc.values())
        rez[m] = {"n": len(L), "n_complete": len(P), "verifica": vf, "tabel": T, "diagnostic": dg, "inventate": {v: sum(e(x, v) == "da" for x in L) for v in MODURI}, "verdicte": V, "sensibil": s, "corecte": {v: sum(e(x, v, f) == "da" for x in P) for v in MODURI}, "cost": C, "recomandare": rec}
        print(f"  PE SCURT: față de simplu, fraza: {V['simplu', 'fraza']}, {C['fraza']}; doi pași: {V['simplu', 'doi']}, {C['doi']}; fraza → doi pași: {V['fraza', 'doi']}\n  RECOMANDARE: {rec}" + (" (sensibilă)" if s else ""))
        for x in P:
            for v in MODURI:
                a = corect(Q[x["nr"]], x[f][v]["final"])
                if a != (e(x, v, f) == "da") and not x[f][v].get("copiat"): print(f"     citirea și programul diferă la {x['nr']}/{x['samanta']} {v}: citit {e(x, v, f)}, automat {'da' if a else 'nu'}: {' '.join(x[f][v]['final'].split())}")
    t = {rez[m]["recomandare"] for m in MODELE}; rez["comun"] = t.pop() if len(t) == 1 else None
    print("\nLa ambele modele: " + (rez["comun"] or "recomandările diferă; se raportează separat") + (" (sensibilă)" if any(rez[m]["sensibil"] for m in MODELE) else "")); return rez


def main():
    if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(); p.add_argument("--foaie", action="store_true"); p.add_argument("--raport"); a = p.parse_args()
    if a.foaie: foaie()
    elif a.raport: raport(a.raport)
    else: p.print_help()


if __name__ == "__main__": main()
