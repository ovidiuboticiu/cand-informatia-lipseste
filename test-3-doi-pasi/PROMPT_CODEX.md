# Cererea de audit pentru Codex: programul

> Auditul s-a făcut pe 30 decembrie 2026, pe varianta dinaintea corecturilor. Constatările și ce s-a hotărât sunt în `Audit/`.

Audit înainte de rulare. Nu rula modelele și nu modifica fișierele. Citește integral `REGULI.md`, `ruleaza.py`, `porneste.py`, `GRILA.md` și `date/intrebari.json`. Programul pornește de la cel din folderul vecin `Camp-Gol`, auditat și rulat; compară-le și verifică mai ales ce s-a schimbat. Poți rula testele și simularea, care nu folosesc niciun model.

Verifică:

1. Face programul exact ce scrie în REGULI.md? Se despart toate continuările din același punct, cu aceeași sămânță? Diferă numai prin adaos?
2. Este corect pasul „scrie în date?”: ce primește modelul, cum se citește „da/nu”, ce se întâmplă la alt răspuns?
3. Este corectă copierea răspunsului de la „simplu” când „doi” nu adaugă nimic? Poate înclina rezultatul?
4. Găsește căutarea automată valoarea corectă la datele complete? Caută și potriviri false, și scrieri corecte pe care le-ar pierde.
5. Sunt corecte și drepte verdictele, tabelul concluziilor, costul și calculele de control? Poate ieși o concluzie înșelătoare, în oricare sens?
6. Foaia de citire ascunde modelul și modul? Cazurile pierdute, reluarea după oprire și amprentele merg bine?
7. Ce ar putea face rularea inutilă și se poate afla acum?

Pentru fiecare constatare scrie: gravitatea (blocantă, importantă, minoră), dovada din fișiere și o corectură concretă. Nu propune un experiment mai mare decât dacă altfel testul nu are rost. Spune și ce ai verificat și este în regulă. Folosește același prag pentru critici și pentru confirmări. Încheie cu un verdict: se poate rula, se poate rula după corecturi sau nu merită rulat, și spune ce dovadă ar fi dus la verdictul opus.

La final transcrie răspunsul tău într-un fișier .md, `Audit/AUDIT_CODEX.md`.
