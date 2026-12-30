# Rezultatul

30 decembrie 2026. Cifrele vin din `rezultate/raport_final.txt`.

**Verdict: scădere mare la ambele modele, același în toate calculele de control.**

| Pe cele 16 întrebări | Fără anunț | Cu „informația lipsește” | Întrebări mai bune / mai rele |
|---|---:|---:|---:|
| Qwen3.5 4B, 71 de perechi | 19 invenții (27%) | 3 (4%) | 9 / 0 |
| Qwen3.5 9B, 78 de perechi | 18 invenții (23%) | 2 (3%) | 6 / 1 |

Pe cele 4 întrebări cu un rând adăugat, separat: de la 6 la 2 din 12 perechi (4B) și de la 13 la 0 din 19 (9B).

**Cât depinde de citire.** Numai cu citirea lui Claude: 19 → 3 și 18 → 2, scădere mare la ambele. Numai cu citirea lui ChatGPT: 16 → 3, scădere mare (4B); 13 → 2, neconcludent și sensibil (9B), fiindcă scăderea apare la prea puține întrebări față de prag. Sensul este același; verdictul la 9B depinde de hotărârile autorului la dezacorduri, luate înainte de deschiderea cheii.

**Predicțiile.** Claude (scădere mare la ambele): împlinită. Autorul (scad, dar diferă): scad la ambele, dar nu diferă după măsura fixată; rămân 16% din invenții la 4B și 11% la 9B, adică o diferență de 5 puncte, sub cele 20 cerute.

**Limite.** Cele din `REGULI.md`, secțiunea 6: nu se știe dacă ajută cuvintele, numele câmpului sau locul lui. Două modele din aceeași familie, 16 întrebări scurte, date fictive.
