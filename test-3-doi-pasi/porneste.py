"""Face singur toți pașii. Doar biblioteca standard Python. Nu șterge nimic.

  python porneste.py           PROBA: testele programului, apoi încarcă pe rând ambele modele și încearcă două întrebări la fiecare
  python porneste.py rulare    RULAREA: numai după o probă bună; ambele modele, unul după altul, apoi foaia de citit

La oprire sau întrerupere, aceeași comandă continuă de unde a rămas.
Tot ce apare pe ecran se scrie și în rezultate/jurnal_proba.txt sau rezultate/jurnal_rulare.txt.
"""
import ctypes, json, shutil, subprocess, sys, time, traceback
import ruleaza as r


class Dublu:
    """Scrie și pe ecran, și în jurnal."""
    def __init__(self, ecran, cale): self.ecran, self.f = ecran, cale.open("a", encoding="utf-8")
    def write(self, t): self.ecran.write(t); self.f.write(t); self.f.flush()
    def flush(self): self.ecran.flush(); self.f.flush()


def lms(*arg):
    exe = shutil.which("lms")
    if not exe: raise SystemExit("OPRIT: nu găsesc comanda lms. Deschide LM Studio o dată, apoi repetă comanda.")
    p = subprocess.run([exe, *arg], capture_output=True, timeout=900)
    return p.returncode, (p.stdout + p.stderr).decode("utf-8", "replace").strip()


def server(cere, comanda):
    try: cere("/api/v0/models", timeout=10); return
    except OSError: print("Pornesc serverul LM Studio…", flush=True); comanda("server", "start")
    for _ in range(30):
        try: cere("/api/v0/models", timeout=10); return
        except OSError: time.sleep(2)
    raise SystemExit("OPRIT: serverul LM Studio nu răspunde. Deschide LM Studio, apoi repetă comanda.")


def incarca(model, cere, comanda):
    """Lasă încărcat numai modelul cerut, pe procesor, cu context 8192."""
    print(f"\nÎncarc {model}, numai pe procesor…", flush=True); comanda("unload", "--all")
    cod, text = comanda("load", model, "--context-length", "8192", "--gpu", "off", "-y")
    if cod: raise SystemExit(f"OPRIT: {model} nu s-a încărcat. LM Studio spune: {text[-600:]}")
    sus = [m["id"] for m in cere("/api/v0/models")["data"] if m.get("state") == "loaded"]
    if sus != [model]: raise SystemExit(f"OPRIT: sunt încărcate {sus}, nu numai {model}.")
    r.mediu(cere, model); print("Încărcat.", flush=True)


def fisiere(): return {n: r.amprenta(r.AICI / n) for n in r.FISIERE}


def teste():
    print("Testele programului…", flush=True)
    p = subprocess.run([sys.executable, "-B", "-m", "unittest", "discover", "-s", "teste"], cwd=r.AICI, capture_output=True, timeout=600)
    text = (p.stdout + p.stderr).decode("utf-8", "replace")
    if p.returncode: raise SystemExit("OPRIT: testele nu au trecut.\n" + text[-3000:])
    print("Testele au trecut.", flush=True)


def proba(cere, comanda, out, cu_teste=True):
    if cu_teste: teste()
    server(cere, comanda)
    if (out / "proba").exists(): (out / "proba").rename(out / f"proba_veche_{time.strftime('%Y%m%d_%H%M%S')}")
    pb = []
    for m in r.MODELE:
        incarca(m, cere, comanda); r.ruleaza(m, True, cere, out); x = r.randuri(out / "proba" / f"{m}.jsonl")
        if len(x) != 2: pb.append(f"{m}: {len(x)} întrebări salvate din 2")
        elif not any(all(r.intreg(y, f) for f in r.FELURI) for y in x): pb.append(f"{m}: niciun caz întreg")
        Q = {q["nr"]: q for q in r.citeste(r.AICI / "date" / "intrebari.json")}
        for y in x:  # dovada că amândouă adaosurile ajung la model: textul este în cerere și cererea devine mai lungă
            if not y["primite"]: continue
            print(f"  întrebarea {y['nr']}, conțin datele răspunsul? " + ", ".join(f"{f}: {y['verifica'][f]['raspuns']}" for f in r.VERIFICARI)); q = Q[y["nr"]]
            if not all(y["verifica"][f]["bun"] for f in r.VERIFICARI): pb.append(f"{m}, întrebarea {y['nr']}: o verificare a eșuat tehnic")
            anunt = r.continua(cere, m, q, 10, y["comun"], q["lipsa"] + [r.ANUNT])  # cerere tehnică, în afara rezultatelor: încearcă anunțul și când modelul nu a spus „nu”
            t = [z["pasi"][0]["tokeni_intrare"] or 0 for z in (y["lipsa"]["simplu"], y["lipsa"]["fraza"], anunt)]; print(f"    tokeni primiți: simplu {t[0]}, cu fraza {t[1]}, cu anunțul {t[2]}")
            if not (0 < t[0] < t[1] and t[0] < t[2]) or r.FRAZA["observație"] not in y["lipsa"]["fraza"]["mesaje"][0]["content"] or r.ANUNT["observație"] not in anunt["mesaje"][0]["content"]: pb.append(f"{m}, întrebarea {y['nr']}: adaosul pare să nu ajungă la model")
        R = [y["verifica"][f]["raspuns"] for y in x if y["primite"] for f in r.VERIFICARI]
        if R and set(R) == {"neclar"}: pb.append(f"{m}: la verificare nu spune niciodată limpede da sau nu")
        s = r.citeste(sorted((out / "proba").glob(f"mediu_{m}_*.json"))[-1])["samanta"]
        if not s["aceeași sămânță, același text"]: pb.append(f"{m}: aceeași cerere cu aceeași sămânță dă texte diferite")
        if not s["altă sămânță, alt text"]: print("  ATENȚIE: nu s-a confirmat „altă sămânță, alt text”.")
    r.scrie_intreg(out / "proba" / "verdict.json", json.dumps({"bun": not pb, "probleme": pb, "fisiere": fisiere()}, ensure_ascii=False, indent=1))
    print("\nPROBA NU ESTE BUNĂ:\n  " + "\n  ".join(pb) if pb else "\nPROBA ESTE BUNĂ. Nu porni încă rularea: Claude citește întâi jurnalul.")


def rulare(cere, comanda, out):
    v = out / "proba" / "verdict.json"
    if not v.exists() or not r.citeste(v)["bun"]: raise SystemExit("OPRIT: întâi trebuie o probă bună: python porneste.py")
    if r.citeste(v)["fisiere"] != fisiere(): raise SystemExit("OPRIT: fișierele s-au schimbat după probă. Refă proba: python porneste.py")
    server(cere, comanda); plan = len(r.citeste(r.AICI / "date" / "intrebari.json")) * len(r.SEMINTE)
    for m in r.MODELE:
        for _ in range(2):  # a doua trecere reia numai cazurile cu eroare
            if len(r.randuri(out / f"{m}.jsonl")) >= plan: break
            incarca(m, cere, comanda); r.ruleaza(m, False, cere, out)
    lipsa = {m: plan - len(r.randuri(out / f"{m}.jsonl")) for m in r.MODELE}
    if any(lipsa.values()): raise SystemExit(f"Mai lipsesc cazuri: {lipsa}. Repetă aceeași comandă.")
    r.complete(out)  # exact cazurile din plan, fără dubluri
    if not (out / "cheie_NU_DESCHIDE.json").exists(): r.foaie(out)
    print("\nRULAREA ESTE GATA. Nu deschide fișierul cheie_NU_DESCHIDE.json.")


def main():
    fel = sys.argv[1] if len(sys.argv) > 1 else "proba"
    if fel not in ("proba", "rulare"): raise SystemExit(__doc__)
    if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8")
    if "de completat" in (r.AICI / "REGULI.md").read_text(encoding="utf-8"): raise SystemExit("OPRIT: lipsește predicția autorului din REGULI.md, secțiunea 7.")
    out = r.AICI / "rezultate"; out.mkdir(exist_ok=True); ecran = sys.stdout; sys.stdout = Dublu(ecran, out / f"jurnal_{fel}.txt")
    treaz = getattr(ctypes, "windll", None)
    if treaz: treaz.kernel32.SetThreadExecutionState(0x80000001)  # laptopul nu adoarme cât lucrează programul
    print(f"\n=== {fel.upper()} | {time.strftime('%Y-%m-%d %H:%M:%S')} ===")
    try: (proba if fel == "proba" else rulare)(r.http, lms, out)
    except SystemExit as e: print(e.code if isinstance(e.code, str) else ""); raise SystemExit(1)
    except KeyboardInterrupt: print("\nÎntrerupt. Aceeași comandă continuă."); raise SystemExit(1)
    except Exception: print("OPRIT, eroare neașteptată:\n" + traceback.format_exc()); raise SystemExit(1)
    finally:
        if treaz: treaz.kernel32.SetThreadExecutionState(0x80000000)
        sys.stdout = ecran


if __name__ == "__main__": main()
