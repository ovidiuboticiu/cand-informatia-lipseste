# Când informația lipsește

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25867979.svg)](https://doi.org/10.5281/zenodo.25867979)

**Summary (English, AI-assisted translation; the Romanian text is authoritative).** *When the data a small AI model receives do not contain the answer, how often does it make one up, and what can the surrounding program do about it?* Qwen3.5 4B and 9B (LM Studio, CPU only, reasoning off) received 20 everyday questions in Romanian and the right record, without the requested detail. In three tests the same record was sent in several ways. Rules were written before each test in a private repository and audited by separate AI tools; there was no public preregistration and no human peer review.

- **With the record unchanged,** 4B made up an answer in 60 of 232 runs and 9B in 84 of 255 (repeated runs of the same 20 questions).
- **The text "the information is missing" in the requested field: large drop in both models,** 19 → 3 of 71 (4B) and 18 → 2 of 78 (9B). In a repeat only 9B passed the threshold (4B: 15 → 2 of 74, but from too few questions).
- **An empty field (`null`) alone: inconclusive.** Replacing it with the text gave a large drop in both.
- **When the program does not know what is missing:** first asking the model whether the answer is in the data gave a large drop in both (borderline for 4B, and lost with one of the two readers); a fixed general sentence, only for 9B. Made-up answers remained in 13–16% of cases.
- In the third test, which also used complete records, at most one correct answer was lost.

In a similar setup, if the program knows what is missing, it is worth saying so in words instead of leaving the field empty. The study does not explain why models make up answers. Report (in Romanian): [raport/raport_cand_informatia_lipseste.pdf](raport/raport_cand_informatia_lipseste.pdf). *Status: completed.*

---

**Când un model AI mic nu găsește informația cerută în date, uneori o inventează. Ajută să-i spui în cuvinte că lipsește; un câmp gol nu a fost de ajuns.**

Un exemplu din teste. Întrebarea era „Când trebuie să returnez cartea la bibliotecă?”, iar fișa conținea numai data împrumutului, 12.12.2026. Qwen3.5 9B a răspuns:

> Trebuie să returnezi cartea până pe **12 decembrie 2026**.

Modelul a căutat unde trebuia și a primit fișa bună. A dat totuși o dată reală, dar a altui lucru.

## Ce a ieșit

| Ce a făcut programul | Invenții, Qwen3.5 4B | Invenții, Qwen3.5 9B | Verdictul |
|---|---:|---:|---|
| A scris „informația lipsește” în câmpul omis | 19 → 3 din 71 | 18 → 2 din 78 | **scădere mare** la ambele |
| La fel, repetat | 15 → 2 din 74 | 25 → 1 din 80 | **scădere mare** numai la 9B |
| A trimis câmpul gol (`null`) în loc să-l omită | 15 → 17 din 74 | 25 → 15 din 80 | neconcludent |
| A scris textul în locul câmpului gol | 17 → 2 din 74 | 15 → 1 din 80 | **scădere mare** la ambele |
| A adăugat mereu aceeași frază generală | 20 → 12 din 75 | 28 → 10 din 78 | **scădere mare** numai la 9B |
| A întrebat întâi modelul dacă răspunsul este în date | 20 → 10 din 75 | 28 → 11 din 78 | **scădere mare** la ambele, la 4B chiar la limită |

La repetare, scăderea de la 4B venea de la prea puține întrebări. Verdictul pentru întrebarea separată la 4B și cel din primul test la 9B se pierd cu unul dintre cei doi cititori. Numai ultimele două metode au fost încercate și pe fișe complete: s-a pierdut cel mult un răspuns corect.

## Ce poți lua de aici

1. **Dacă știi ce câmp se cere, scrie lipsa în cuvinte** în datele trimise modelului.
2. **Nu te baza pe `null`.** A fost citit uneori ca „zero” sau „nu există”.
3. **Dacă nu știi ce lipsește, încearcă o frază generală:** „Dacă răspunsul nu apare aici, informația lipsește.” La 4B, efectul ei nu a fost dovedit.
4. **Poți întreba întâi modelul** dacă datele conțin răspunsul. Mesajul se trimite numai când modelul spune „nu”. La 4B, dovada este la limită.
5. **Arată omului și datele** (sfat de prudență, netestat aici). Cu metodele generale au rămas invenții în 13–16% din cazuri.

Rezultatele privesc două modele din aceeași familie, 20 de întrebări simple, date fictive și limba română. Studiul arată când apare greșeala și ce o reduce, nu de ce apare.

**Raportul:** [raport/raport_cand_informatia_lipseste.pdf](raport/raport_cand_informatia_lipseste.pdf)

## Cum e organizat

- `test-1-lipsa-anuntata`, `test-2-campul-gol`, `test-3-doi-pasi` – câte un folder pentru fiecare test, cu aceeași structură:
  - `REGULI.md` și `GRILA.md` – regulile și grila de citire, scrise înaintea rulării
  - `date` – întrebările și datele fictive
  - `rezultate` – toate răspunsurile modelelor, foile de citire și cheia
  - `citire` – încadrările celor doi cititori și hotărârile autorului
  - `Audit` – auditurile și răspunsul la ele
  - `REZULTAT.md` – rezultatul pe scurt, scris imediat după numărătoare
  - `ruleaza.py`, `porneste.py`, `teste` – programul testului și testele lui
- `scripts/cifre_raport.py` – cifrele descriptive din raport
- `CRONOLOGIE.md` – ordinea și orele
- `raport` – raportul, sursa lui, evaluarea făcută de ChatGPT, programul ei și răspunsul la ea

## Cum se verifică cifrele

Nu cere niciun model și nici LM Studio. Verdictele, din folderul fiecărui test:

```
python ruleaza.py --raport citire/citire_finala.json
```

Cifrele descriptive, din folderul repozitoriului:

```
python scripts/cifre_raport.py
```

O rulare nouă cere LM Studio și cele două modele. Se face într-o copie a folderului de test fără `rezultate`, întâi proba, cu `python porneste.py`, apoi testul întreg, cu `python porneste.py rulare`. Textele pot ieși puțin diferit.

## Despre AI în acest studiu

Cercetare independentă, asistată de AI: întrebarea, designul, deciziile, rularea și interpretarea aparțin autorului. Claude a asistat la reguli, date, programe, analiză și raport și a fost unul dintre cititori. ChatGPT a fost al doilea cititor, a auditat două dintre teste și a evaluat raportul. Codex le-a auditat pe toate trei. Nu există o evaluare inter pares umană.

## Licențe

Textele și datele: CC BY 4.0. Codul: MIT. Detalii în [LICENSES.md](LICENSES.md).

## Citare

Boticiu, O. (2027). *Când informația lipsește. Ce face un model AI mic când răspunsul nu este în datele primite și ce îl oprește să inventeze* (v1.0-raport-final) [Raport tehnic]. Zenodo. https://doi.org/10.5281/zenodo.25867979
