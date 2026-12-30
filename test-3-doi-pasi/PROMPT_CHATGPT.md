# Cererea de audit pentru ChatGPT: ideea și regulile

> Auditul s-a făcut pe 30 decembrie 2026, pe varianta dinaintea corecturilor. Constatările și ce s-a hotărât sunt în `Audit/`.

Ai atașate patru fișiere: REGULI.md, GRILA.md, intrebari.json și simulare_praguri.py. Este un test mic, înainte de rulare. Auditează ideea și regulile, nu programul; pe acesta îl verifică alt auditor.

Verifică:

1. Poate testul să răspundă la cele trei întrebări ale lui? Ce ar putea explica rezultatul în alt fel?
2. Este dreaptă comparația dintre „fraza” și „doi pași”? Este una formulată mai puternic decât cealaltă?
3. Deosebește corect regula „de ce” între „nu vede lipsa” și „vede și răspunde oricum”? Spune mai mult decât dovedesc datele?
4. Sunt firești și fără ambiguitate întrebările și datele, în română? Există întrebări la care datele incomplete ar permite totuși un răspuns sau la care datele complete nu răspund clar?
5. Favorizează GRILA.md vreun mod?
6. Sunt drepte pragurile și tabelul concluziilor, în ambele sensuri?
7. S-a testat deja exact acest lucru? Caută și dă linkuri; spune ce rămâne neacoperit și dacă testul mai are rost.

Pentru fiecare constatare scrie: gravitatea (blocantă, importantă, minoră), dovada din fișiere și o corectură concretă. Nu propune un experiment mai mare decât dacă altfel testul nu are rost. Spune și ce ai verificat și este în regulă. Folosește același prag pentru critici și pentru confirmări. Încheie cu un verdict: se poate rula, se poate rula după corecturi sau nu merită rulat, și spune ce dovadă ar fi dus la verdictul opus.

La final transcrie răspunsul tău într-un fișier .md, AUDIT_CHATGPT.md.
