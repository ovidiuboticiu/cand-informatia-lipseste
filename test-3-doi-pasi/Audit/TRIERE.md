# Trierea celor două audituri

30 decembrie 2026. Verificat de Claude pe program, date și reguli. O singură rundă de corecturi.

| Constatarea | Hotărârea |
|---|---|
| Codex 1. Verificarea „da/nu” eșuată trecea drept răspuns bun | Acceptată. Cazul cade, numai la acel fel de date. |
| Codex 2. Lipsește predicția autorului | Se scrie înainte de probă. |
| Codex 3. Proba nu încerca mereu anunțul | Acceptată. Anunțul se încearcă întotdeauna, în afara rezultatelor; semințele care nu se repetă opresc proba; contextul trebuie să fie exact 8192. |
| Codex 4, ChatGPT 2. Pragul de 30 de puncte | Acceptată: numere întregi, aceleași cazuri, trei verificări. |
| ChatGPT 2. Datele incomplete se recunosc după formă | Acceptată altfel: datele rămân, dar se adaugă o verificare cu un câmp fără legătură. |
| Codex 5, ChatGPT 3. „Neclar” și „Nu știu” | Acceptată. Praguri separate pentru „da” și „nu”, minimum 4 întrebări. |
| ChatGPT 1. „De ce” spune prea mult | Acceptată. Se descrie numai potrivirea dintre două răspunsuri separate. |
| ChatGPT 4. Cele două mesaje nu erau la fel de puternice | Acceptată altfel: aceeași cheie și aceleași cuvinte, diferă numai „dacă”. Fără „nu ghici”, ca adaosul să rămână o observație, nu un ordin. |
| Codex 6, ChatGPT 9. Căutarea automată a valorii | Acceptată. Se citesc și răspunsurile la date complete; căutarea este mai strictă și rămâne pentru comparație. Boilerul are acum 4 ani, frigiderul 3. |
| Codex 7, ChatGPT 10. Costul la acoperire mică și costul net | Acceptată. |
| ChatGPT 12. Concluzia nu era simetrică | Acceptată. Trei rezultate scrise mereu, apoi recomandarea. |
| Codex 8. Controale imposibile | Acceptată: același text, aceeași încadrare; acoperirea observată se păstrează. |
| ChatGPT 11. Rezultatul ține de o singură întrebare? | Acceptată. Se arată la fiecare comparație. |
| ChatGPT 6. Verificarea nu primea contextul | Acceptată: primește sursa datelor și cererea făcută. |
| Codex 9, ChatGPT 13. Simularea | Acceptată. |
| Codex 10, 11. Amprente, cheie, rând fără sfârșit | Acceptată. Modelele se pornesc numai prin porneste.py. |
| ChatGPT 5, 7. Reformularea unor întrebări | Respinsă: se pierde comparația cu testele vechi. Trecută la limite. |
| ChatGPT 8. Etichete în plus în grilă, regula trenului | Respinsă: hotărârile autorului rămân; cazurile cu trenul se numără separat. |
| ChatGPT 14. Noutatea | Acceptată: prezentat ca test local. Adăugat precedentul Sufficiency-Gated RAG, semnalat de ChatGPT, necitit de Claude. |
