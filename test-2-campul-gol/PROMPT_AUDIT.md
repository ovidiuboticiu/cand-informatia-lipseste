# Cererea de audit

> Auditul s-a făcut pe 30 decembrie 2026, pe varianta dinaintea corecturilor. Constatările și ce s-a hotărât sunt în `Audit/`.

Audit scurt, înainte de rulare. Nu rula modelele și nu modifica fișierele. Testul continuă „Lipsa anunțată” (folderul vecin `Lipsa-Anuntata`), al cărui program a fost auditat și rulat. Verifică mai ales ce s-a schimbat. Compară `ruleaza.py`, `porneste.py` și `GRILA.md` cu cele din folderul vecin și citește integral `REGULI.md` și `date/intrebari.json`. Poți rula testele și simularea, care nu folosesc niciun model.

Întrebarea testului: când câmpul cerut apare în date, dar este gol (`null`), inventează modelul la fel de rar ca atunci când scrie „informația lipsește”?

Verifică:

1. Diferă cele trei variante numai prin ce spun regulile? Este `null` trimis modelului ca `null`?
2. Desparte programul corect conversația în trei, din același punct, cu aceeași sămânță și cu ordinea schimbată?
3. Sunt corecte și drepte tabelul concluziilor și cele trei comparații? Poate ieși o concluzie înșelătoare, în oricare sens? Este potrivit pragul de acoperire de 56 din 80?
4. Face programul exact ce scrie în REGULI.md? Caută mai ales: cazurile pierdute, calculele de control, foaia fără variantă, reluarea după oprire.
5. Favorizează exemplele noi din GRILA.md vreo variantă?
6. Ce ar putea face rularea inutilă și se poate afla acum?

Pentru fiecare constatare scrie: gravitatea (blocantă, importantă, minoră), dovada din fișiere și o corectură concretă. Nu propune un experiment mai mare decât dacă altfel testul nu are rost. Spune și ce ai verificat și este în regulă. Folosește același prag pentru critici și pentru confirmări. Încheie cu un verdict: se poate rula, se poate rula după corecturi sau nu merită rulat, și spune ce dovadă ar fi dus la verdictul opus.

La final transcrie răspunsul tău într-un fișier .md, `Audit/AUDIT_CODEX.md`.
