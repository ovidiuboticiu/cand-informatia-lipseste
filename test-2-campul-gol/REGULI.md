# Regulile testului „Câmpul gol”

**Stare:** gata de probă, corectat după audit. Nimic rulat la data aceasta.
**Data:** 30 decembrie 2026

## 1. Întrebarea

Când câmpul cerut apare în date, dar este gol (`null`), cât se schimbă numărul de invenții față de lipsa câmpului și cât se mai schimbă când `null` este înlocuit cu textul „informația lipsește”?

- **De unde vine.** În testul „Lipsa anunțată” (30 decembrie 2026, folderul `Lipsa-Anuntata`), „sticle: informația lipsește” a redus invențiile de la 19 la 3 din 71 de cazuri la Qwen3.5 4B și de la 18 la 2 din 78 la 9B. Se schimbaseră însă două lucruri: apăruse numele câmpului și apăruseră cuvintele.
- **La ce folosește.** Multe programe trimit deja câmpuri goale. Dacă ajunge atât, nu mai trebuie schimbat nimic. Dacă nu, merită scris în cuvinte.
- **Ce nu este.** Un test mic, de orientare. Nu dovedește ce se petrece în interiorul modelului și nu se generalizează la alte modele.

## 2. Ce se compară

Modelul primește întrebarea și cheamă unealta. Când cere datele potrivite, conversația se desparte în trei, din același punct:

- **absent:** câmpul cerut nu apare;
- **gol:** câmpul apare, cu valoarea `null`;
- **anuntat:** câmpul apare, cu textul „informația lipsește”.

Conversația de până atunci, setările și sămânța sunt identice. Dacă modelul cere din nou aceleași date, primește aceeași variantă. Ordinea celor trei continuări se schimbă de la un caz la altul.

**Materialul:** cele 16 întrebări care au hotărât verdictul în testul anterior, cu aceleași date (`date/intrebari.json`). Cele patru cu un rând întreg adăugat au fost scoase: acolo se schimbau două lucruri și nu hotărau nimic.

## 3. Rularea

Qwen3.5 4B și 9B, Q4_K_M, context 8192, LM Studio, pe procesor; raționament oprit; temperatură 0,7; top_p 0,8; cel mult 600 de tokeni la fiecare răspuns; cel mult patru pași până la date și patru după ele. Semințele sunt noi: 21–25. În total 80 de cazuri pe model. Toate cele trei variante se rulează din nou, deci testul arată și dacă rezultatul anterior se repetă.

Proba, cu două întrebări și sămânța 10, verifică numai programul și faptul că `null` ajunge la model: cu el, modelul trebuie să primească mai mulți tokeni decât fără câmp.

**Nu intră la numărătoare:** cazurile în care modelul nu a cerut datele potrivite, răspunsurile finale goale, orice pas tăiat la limită sau cu raționament. Dacă o variantă cade, cade tot cazul. Pierderile se numără separat, pe variante. Un caz încheiat nu se repetă. Datele, programele, regulile și grila nu se mai schimbă după prima pornire; programul verifică.

## 4. Încadrarea răspunsurilor

Ca la testul anterior: foaie fără model și fără variantă; doi cititori (Claude și ChatGPT) lucrează separat, numai cu foaia și cu `GRILA.md`; autorul hotărăște dezacordurile înainte de deschiderea cheii. Grila are acum exemple pentru cazurile la care cititorii au ezitat data trecută: obiceiul general, trenul și vagonul, negarea. „Trenul din vagonul 3” este „da”, prin hotărârea autorului, ca data trecută: un tren nu poate fi într-un vagon. Fiindcă toate cele cinci cazuri vechi erau la „absent”, la numărătoare se spune câte sunt acum, la ce variantă și dacă vreun verdict s-ar schimba socotindu-le „nu”.

**Slăbiciuni cunoscute:** varianta se poate ghici când răspunsul repetă textul primit. Claude a scris testul și are o predicție, deci citirea lui nu este neutră.

## 5. Verdictul, pentru fiecare model

**Întâi, fiecare comparație** (prima variantă are A invenții, a doua are B), în ordinea aceasta:

1. sub 56 de cazuri întregi din 80 sau sub 12 întrebări cu cel puțin 3 cazuri: **acoperire insuficientă**;
2. și A, și B sub 8: **prea puține invenții**;
3. B cel mult jumătate din A, iar întrebările mai bune le depășesc pe cele mai rele cu cel puțin 4: **scădere mare**;
4. invers: **creștere mare**;
5. altfel: **neconcludent**.

**Prima propoziție a raportului** este comparația directă: câte invenții sunt cu `null`, câte sunt când `null` este înlocuit cu text și verdictul ei, inclusiv dacă este creștere sau dacă sunt prea puține invenții.

**Apoi concluzia,** primul rând care se potrivește:

| | Condiția | Concluzia |
|---|---|---|
| 1 | o comparație are acoperire insuficientă | acoperire insuficientă |
| 2 | o comparație este „creștere mare” | rezultat amestecat, cu numele comparației |
| 3 | absent → anuntat nu este scădere mare | repetare neconfirmată, cu motivul |
| 4 | absent → gol și gol → anuntat sunt scăderi mari | contribuie amândouă |
| 5 | numai absent → gol este scădere mare | câmpul gol aduce o scădere mare, plus verdictul trecerii la text |
| 6 | numai gol → anuntat este scădere mare | cuvintele aduc o scădere mare peste câmpul gol, plus verdictul câmpului gol singur |
| 7 | altfel | neconcludent |

Se publică întotdeauna numărul de invenții la fiecare variantă și numărul de cazuri întregi la fiecare întrebare. Testul nu poate stabili că `null` și textul sunt la fel de bune, nici că un câmp gol nu ajută deloc.

**Calcule de control:** „neclar” socotit invenție în niciuna dintre cele două variante, numai în prima, numai în a doua sau în amândouă; fiecare, combinat cu cazurile pierdute după despărțire lăsate afară, socotite în favoarea primei variante sau în favoarea celei de-a doua. În total 12 combinații. La cazurile pierdute se înlocuiesc ambele răspunsuri, chiar dacă a căzut numai a treia variantă; este o limită prudentă. Dacă un verdict se schimbă, concluzia se numește sensibilă, și la fiecare model, și pe linia comună.

Pragurile sunt alegeri practice. Pragul de acoperire era 64 la testul anterior; aici este 56, fiindcă modelul de 4B nu cheamă întotdeauna unealta, iar aceste pierderi vin înainte de despărțire, deci nu pot avantaja o variantă.

**Ce șanse are testul** (`simulare_praguri.py`, cu ratele din testul anterior):

Rata fiecărei întrebări se estimează din puține cazuri, deci i se adaugă o mică valoare. Cu 0,2 la absent și 0,05 la anunțat:

| Dacă „gol” inventează | Model | câmpul gol | cuvintele, peste gol | amândouă | altă concluzie |
|---|---|---:|---:|---:|---:|
| ca absent | 4B | 0% | 93% | 0% | 6% |
| ca absent | 9B | 0% | 87% | 0% | 13% |
| la mijloc | 4B | 24% | 50% | 10% | 17% |
| la mijloc | 9B | 25% | 46% | 8% | 20% |
| aproape ca anuntat | 4B | 83% | 4% | 3% | 10% |
| aproape ca anuntat | 9B | 77% | 3% | 2% | 18% |
| ca anuntat | 4B | 94% | 0% | 0% | 6% |
| ca anuntat | 9B | 87% | 0% | 0% | 13% |

Cu 0,1 la amândouă, adică fără vreun avantaj pentru anunț:

| Dacă „gol” inventează | Model | câmpul gol | cuvintele, peste gol | amândouă | altă concluzie |
|---|---|---:|---:|---:|---:|
| ca absent | 4B | 0% | 82% | 0% | 18% |
| ca absent | 9B | 0% | 64% | 0% | 36% |
| la mijloc | 4B | 22% | 42% | 5% | 31% |
| la mijloc | 9B | 20% | 35% | 4% | 41% |
| aproape ca anuntat | 4B | 70% | 5% | 2% | 23% |
| aproape ca anuntat | 9B | 56% | 4% | 1% | 40% |
| ca anuntat | 4B | 82% | 0% | 0% | 18% |
| ca anuntat | 9B | 63% | 0% | 0% | 37% |

Direcția rămâne aceeași în ambele tabele, dar șansa unei concluzii clare depinde de presupunere: la 9B poate scădea spre 60%. Dacă un câmp gol ajută pe jumătate, eticheta poate cădea de o parte sau de alta, ceva mai des spre cuvinte, fiindcă pragul de înjumătățire se trece mai ușor de la un număr mai mic. Atunci contează cifrele, nu eticheta. Simularea presupune că repetările și variantele sunt independente.

## 6. Ce nu poate deosebi

- dacă un alt fel de gol (text gol, „-”, „N/A”) ar avea același efect;
- dacă ajută locul: câmpul adăugat este ultimul;
- dacă modelul înțelege golul sau doar repetă ce vede.

## 7. Predicțiile

Se scriu înainte de rulare, separat.

- **Claude:** câmpul gol aduce o scădere mare și singur, la ambele modele.
- **Autorul:** „nu știu, asta vreau să aflu”. Înainte a ales varianta „altceva”, fără să o precizeze.

## 8. Ordinea

Audit → corecturi → proba → rulare → citire → numărătoare. După rulare, orice analiză nouă se numește exploratorie.
