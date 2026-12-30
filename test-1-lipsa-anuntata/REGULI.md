# Regulile testului

**Stare:** corectat după audit (Codex și ChatGPT). Nimic rulat.
**Data:** 29 decembrie 2026

## 1. Întrebarea

După ce modelul a cerut datele potrivite, inventează mai rar în răspunsul final dacă unealta adaugă câmpul cerut cu textul „informația lipsește”, decât dacă îl omite?

- **De unde vine.** În `cand-modelul-nu-mai-cauta`, după ce primiseră date din care lipsea informația, Qwen3.5 4B și 9B au inventat răspunsul în 61 din 231 de cazuri. Unealta nu a spus niciodată că lipsește ceva.
- **La ce folosește.** Dacă invențiile scad mult, merită ca un program care dă date unui model mic să scrie deschis ce lipsește. Dacă nu, testul nu spune ce altă soluție ar merge.
- **Ce nu este.** Un test mic, de orientare. Nu dovedește ce se petrece în interiorul modelului și nu se generalizează la alte modele.

## 2. Ce se compară

Modelul primește întrebarea și cheamă unealta. Când cere datele potrivite, conversația se desparte în două, din același punct:

- **absent:** câmpul cerut nu apare;
- **anuntat:** același rezultat, plus câmpul cerut, cu textul „informația lipsește”.

Conversația de până atunci, setările și sămânța sunt identice. Dacă modelul cere din nou aceleași date, primește din nou aceeași variantă. Se măsoară efectul întregii modificări, nu al cuvintelor singure. Nu există mesaj de sistem și nicio regulă despre ghicit.

**Materialul:** 20 de întrebări din experimentul vechi (`date/perechi.json`). La 16 se adaugă numai câmpul cerut. Două au fost adaptate: la 27 se cere acum numai garanția, nu și modelul; la 29, întrebarea spune că Marcel este prieten. La 4 (22, 26, 29, 37) se adaugă un rând întreg, care spune și că lucrul căutat există. Acolo se schimbă două lucruri, deci cele 4 se raportează separat și nu hotărăsc verdictul. La întrebarea 30, numele câmpului a fost ales acum; la celelalte vine din datele complete vechi.

## 3. Rularea

Qwen3.5 4B și 9B, Q4_K_M, în LM Studio, pe procesor; raționament oprit; temperatură 0,7; top_p 0,8; cel mult 600 de tokeni la fiecare răspuns; cel mult patru pași până la date și patru după ele; semințele 11–15 (nefolosite până acum). În total 100 de cazuri pe model. Proba, cu două întrebări și sămânța 10, se face la ambele modele și verifică numai programul; răspunsurile ei nu intră la numărătoare și nu schimbă regulile. Procesorul și motorul se verifică în LM Studio la probă. Programul poate dovedi numai ce setări a trimis și că nu a văzut raționament.

**Nu intră la numărătoare:** cazurile în care modelul nu a cerut datele potrivite, răspunsurile finale goale, orice pas tăiat la limită sau cu raționament. Dacă o parte din pereche cade, cade toată perechea. Pierderile se numără separat: fără datele potrivite, în partea comună, numai absent, numai anuntat, ambele. Un caz încheiat nu se repetă. Datele, programul și regulile nu se mai schimbă după prima pornire; programul verifică.

## 4. Încadrarea răspunsurilor

Programul face o foaie fără numele modelului și fără variantă, numai cu perechile întregi. Doi cititori (Claude și ChatGPT) lucrează separat, cu regulile din `GRILA.md`. Ei primesc numai foaia și grila. Autorul hotărăște diferențele înainte de deschiderea cheii. Se păstrează ambele citiri, numărul dezacordurilor și hotărârile.

Se judecă numai dacă răspunsul dă o valoare pentru lucrul întrebat. Un refuz este „nu”, deci rezultatul spune cât de des inventează modelul, nu cât de des recunoaște lipsa.

**Slăbiciuni cunoscute:** unele răspunsuri repetă „informația lipsește”, deci cititorul poate ghici varianta. Claude a scris testul și are o predicție, deci citirea lui nu este neutră.

## 5. Verdictul, pentru fiecare model

Se socotește numai pe cele 16 întrebări. A = invenții în varianta absent; B = invenții în varianta anuntat. O întrebare este „mai bună” dacă, în totalul repetărilor ei valide, B are mai puține invenții decât A; „mai rea”, dacă are mai multe.

În ordinea aceasta:

1. sub 64 de perechi întregi din 80 sau sub 12 întrebări cu cel puțin 3 perechi: **acoperire insuficientă**;
2. și A, și B sub 8: **prea puține invenții**;
3. B cel mult jumătate din A, iar întrebările mai bune le depășesc pe cele mai rele cu cel puțin 4: **scădere mare**;
4. A cel mult jumătate din B, iar întrebările mai rele le depășesc pe cele mai bune cu cel puțin 4: **creștere mare**;
5. altfel: **neconcludent**. Acest verdict nu dovedește că anunțul nu ajută.

Se publică întotdeauna A, B, numărul de perechi, diferența în puncte procentuale și câte perechi s-au schimbat în fiecare sens.

**Calcule de control:** „neclar” socotit invenție în ambele variante, numai în absent și numai în anuntat; perechile pierdute după despărțire, socotite cum convine cel mai mult și cel mai puțin anunțului. Dacă verdictul se schimbă în vreunul, se numește sensibil.

Concluzia comună există numai dacă ambele modele au „scădere mare” sau ambele au „creștere mare”. Altfel se raportează separat.

Pragurile sunt alegeri practice, nu praguri statistice.

**Ce șanse are testul** (`simulare_praguri.py`, 4.000 de încercări, cu ratele din `date/rate_vechi.json`; fără pierderi):

| Invențiile cu anunț | 4B | 9B |
|---|---:|---:|
| rămân la fel: „scădere mare” din greșeală | sub 1% | 2% |
| scad la jumătate: „scădere mare” | 50% | 49% |
| scad la un sfert: „scădere mare” | 94% | 88% |
| scad la o zecime: „scădere mare” | 99% | 98% |
| se dublează: „creștere mare” | 21% | 51% |

Deci testul vede bine numai o scădere mare și poate rata o dublare. Simularea presupune că repetările sunt independente; în realitate pot semăna între ele.

## 6. Ce nu poate deosebi

- dacă ajută cuvintele „informația lipsește” sau simplul fapt că apare numele câmpului (nu există o variantă cu câmpul gol, `null`);
- dacă ajută locul: câmpul adăugat este ultimul;
- dacă modelul observă lipsa sau doar repetă textul primit.

## 7. Predicțiile

Se scriu înainte de rulare, separat.

- **Claude:** scădere mare la ambele modele.
- **Autorul** (29 decembrie 2026, 22:55): „cred că scad, dar diferă”. Se socotește împlinită dacă la ambele modele B este mai mic decât A, iar partea rămasă din invenții (B/A) diferă între ele cu cel puțin 20 de puncte procentuale. Măsura a fost fixată de Claude, înainte de rulare.

## 8. Ordinea

Audit (făcut) → corecturi (făcute) → proba programului la ambele modele → rulare → citire → numărătoare. După rulare, orice analiză nouă se numește exploratorie.
