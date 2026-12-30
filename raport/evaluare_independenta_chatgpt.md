# Evaluare independentă a calculelor și recenzie critică | Când informația lipsește

**Verdict — se poate publica după corecturi**, ca raport tehnic exploratoriu cu reguli de decizie stabilite pentru fiecare test. Nu am găsit o eroare blocantă. Toate cele 14 comparații principale se reproduc, inclusiv intervalele și verdictele. Cea mai utilă constatare este comparația din T2. Pe aceleași fișe, înlocuirea lui `null` cu „informația lipsește” a redus invențiile de la 17 la 2 din 74 la 4B și de la 15 la 1 din 80 la 9B. Verdictul trece cu fiecare cititor separat, dar la 9B depinde de tratarea neclarităților. Recomandarea pentru 4B când programul nu cunoaște lipsa este mult mai fragilă.

[Versiunea evaluată pe main](https://github.com/ovidiuboticiu/cand-informatia-lipseste/tree/b56c4716534842c1b2ef47e2b8e11c891dd9975f) · [Raportul cu rânduri numerotate](https://github.com/ovidiuboticiu/cand-informatia-lipseste/blob/b56c4716534842c1b2ef47e2b8e11c891dd9975f/raport/raport_cand_informatia_lipseste.md). Toate trimiterile R sunt la acest Markdown. T1, T2 și T3 desemnează în ordine folderele `test-1-lipsa-anuntata`, `test-2-campul-gol`, `test-3-doi-pasi`. Nu am modificat repozitoriul, nu am rulat modelele și nu am folosit PDF-ul ca sursă de date. Nu am evaluat macheta PDF.

**Independența este limitată.** ChatGPT a fost al doilea cititor și a auditat T1 și T3. Pot repeta aceleași interpretări, mai ales la tren, obiceiuri și negări, pot apăra pragurile pe care le-am acceptat sau pot căuta confirmarea criticilor anterioare. Am scris alt program și am ascuns etichetele la recitire. Știam rezultatele agregate, exemplele raportului și grilele. Aceasta este o verificare numerică independentă și o recitire parțial mascată, fără statut de al treilea cititor independent sau de evaluare umană.

## 1. Ce aș corecta înainte de publicare

Fiecare rând conține gravitatea, locul, proba și modificarea propusă. „Importantă” înseamnă că cititorul poate trage o concluzie diferită. „Minoră” privește precizia sau reproducerea. Când o afirmație este corectă, o consemnez separat, fără gravitate artificială.

| Nr. și gravitate | Loc exact | Dovadă | Corectură concretă |
|---|---|---|---|
| 1 · importantă | R15–29, 43–57, 150, 267, 478, 497 | T1 și T3 au câte 20 de întrebări, T2 are 16. Cele 487 de cazuri valide sunt repetări, cu număr inegal de apariții. La 4B, întrebarea 37 intră de 2 ori, 21 de 14 ori. | Scrie „un set de 20 de întrebări, dintre care 16 reluate în toate testele”. Precizează că 26% și 33% sunt rate pe rulările valide după obținerea fișei, cu date neschimbate. Evită un clasament al modelelor. |
| 2 · importantă | R27–29, 55–57, 409, 441–444, 499 | Fraza la 4B a redus numărul cu 40%, 20→12, verdict neconcludent. Doi pași la 4B ating exact ambele praguri. Numai ChatGPT dă 20→11. T1 la 9B pierde și el verdictul cu ChatGPT. | Raportează cele două excepții și în rezumat. Spune „la 9B ambele variante au trecut pragul, la 4B numai doi pași, la limită”. „Scădere mare” este o regulă practică, nu o garanție statistică. |
| 3 · importantă | R347–364, 411, 419, 444, 499 și T3 REGULI.md r. 26–28 | La „da”, cele 64 de răspunsuri sunt copiate. La „nu”, 29 din cele 30 de invenții dispar, una persistă și apar două noi. Cele 18 invenții din ramura „da” sunt identice prin construcție. | Înlocuiește „ajută aproape numai când observă singur” cu „programul schimbă mesajul numai după «nu». În aceste 89 de cazuri au fost 30 de invenții fără mesaj și 3 cu mesaj”. Separă constatarea experimentală de definiția metodei. |
| 4 · importantă | R349, 334, 259, T3 REGULI.md r. 52–59, 88, ruleaza.py r. 314–328 | Pentru 9B, 19/28 trece pragul de două treimi cu un singur vot. Fără întrebarea 22 rămân 15/24, fără oricare din 24, 26, 30, 37 rămân 16/25. Controalele de 30 de puncte și de volum rămân satisfăcute. Codul arată scoaterea unei întrebări numai la comparațiile dintre metode. | Publică și acest control al diagnosticului. Regula spune „un verdict”, fără să restrângă explicit la metode. Descrie omisiunea ca limită de raportare, precizează sensul ales în §5.7. Verdictul pe setul complet rămâne corect. |
| 5 · importantă | R336, 428, 456, 27, 55 | Doar T3 are date complete. La doi pași s-au copiat 74/75 și 79/79 răspunsuri. Un singur mesaj negativ a ajuns la o fișă completă. 75/75 dă limita Wilson 95,1% pentru o proporție în ipoteza observațiilor independente. Nu estimează diferența pereche și nu ține seama de repetări. | Scrie „în T3 am observat o pierdere netă de 0 sau 1 răspuns, sub prag. Datele nu stabilesc o limită superioară sigură pentru cost”. Separă costul politicii de efectul unei avertizări greșite. |
| 6 · importantă | R166, 255, 370–382, 483, 493 | Claude a contribuit la proiectare și avea predicții. Autorul cunoștea identitatea cititorilor, a ales ca Claude în 30/38, iar unele formulări dezvăluie condiția. ChatGPT a participat și la audit. Acordul ridicat poate coexista cu greșeli comune. | Păstrează ambele citiri, publică explicit că la 4B cu ChatGPT nu se recomandă nicio metodă în T3. Pentru validare mai puternică, un om neimplicat să recitească toate cazurile decisive și un eșantion de acorduri, fără etichete și fără numele cititorilor. 30/38 nu dovedește favoritism. |
| 7 · importantă | R407, 411, 417–420, 425, 497 | T1 schimbă simultan numele câmpului, prezența și valoarea. T2 păstrează numele, dar schimbă tipul, textul și lungimea. În T3, dintre cele 18 invenții la „da”, 17 sunt pe întrebări grupate ulterior drept asemănătoare. Aceasta nu stabilește cauza. | Înlocuiește „are nevoie”, „crede”, „fiindcă” cu comportamente observabile. „În aceste fișe, textul a funcționat mai bine decât null. Nu știm ce proprietate a mesajului a produs diferența.” |
| 8 · importantă | R103–111, 417–419, 511 | [2] măsoară inclusiv refuzuri cu motive inventate. [3] compară două solicitări. [4] și [5] măsoară alte sarcini. [8] schimbă un sistem întreg. | Înlocuiește „confirmă aceste lucruri” cu „rezultatele sunt compatibile cu aceste observații în altă sarcină”. Corectează numele din [3] și limitează noutatea la combinația de condiții din §5 al acestei recenzii. |
| 9 · minoră | R347 | Între fișa incompletă simplă și cea cu un câmp neutru, la 4B se schimbă 15/75 răspunsuri, 8 da→nu și 7 nu→da. La 9B se schimbă 8/79, respectiv 1 și 7. | Spune „totalurile diferă cu 1 și 6, deși 20% și 10% dintre răspunsurile individuale se schimbă”. |
| 10 · minoră | R188–201, 283, 310, 453–456 | În reguli, acoperirea și pragul de 8 preced raportul. T2 are prioritate pentru creștere. T3 preferă doi pași dacă înving direct fraza. Dublarea singură nu ajunge. | Reproduce ordinea din REGULI. La 7.5 distinge pierderea verdictului de inversarea lui. Pentru inversare trebuie și diferența de 4 întrebări în sens opus. La cost folosește „prag de cost mic”, nu „strică”. |
| 11 · minoră | R255, 259, 368–380, 484 | La date complete cititorii au câte 184 „da”, iar pe b111 unul dă neclar, altul nu. Kappa este influențat și de tipul dezacordului. §6.6 nu apare ca analiză obligatorie integrală în cele trei reguli. | Elimină „numai” la explicația kappa. Marchează comparația retrospectivă între cititori, agregarea și intervalele ca descriptive. Convenția pentru „neclar spre” este deja declarată. |
| 12 · minoră | R15, 43, 138, 432–435, 443 | Execuția pe CPU nu demonstrează absența unei plăci video. T1 REGULI r. 23 consemnează adaptări la 27 și 29. Fraza mărește intrarea. Grila nu măsoară utilitatea pentru om. | Scrie „pe procesor”, „întrebări preluate, două adaptate”, „fără apel suplimentar” și „repetarea poate evita o valoare inventată”. Nu echivala automat repetarea cu o explicație utilă. |
| 13 · minoră | R69, 162–164, 267, 491 | Numărul istoric se reproduce numai cu o selecție explicită. „Nu” la date incomplete poate însemna și răspuns inutil sau altă afirmație nefondată. | Adaugă filtrul istoric de mai jos și numește măsura „valoare nesusținută pentru detaliul cerut”. Separă abținerea explicită de simpla absență a unei valori într-un studiu ulterior. |

## 2. Reconstrucția datelor

Am asociat fiecare cod cu testul, modelul, întrebarea, sămânța, tipul datelor și continuarea din cele șase JSONL. Am verificat unicitatea, textul din spatele codurilor repetate, acoperirea prin cheie și concordanța acordurilor cu citirea finală. Am calculat separat pe fiecare cititor. Am folosit și clasificarea secundară din T2, deoarece eticheta „da” nu conține sursa valorii. Nu am rulat programele autorului. Am consultat convențiile din scripts/cifre_raport.py pentru a reproduce exact bootstrap-ul, medianele și gruparea retrospectivă. Cele 14 amprente din cele trei serie.json coincid cu datele, regulile, grilele și programele din versiunea evaluată după normalizarea sfârșiturilor de rând. Aceasta verifică consistența internă, fără să certifice data înghețării.

### §5.4 | R229–238

| T | Model | Plan/rulat | Fără fișă | Căzut (întrebare/sămânță/variantă) | Incomplete | Complete | Cereri | Minute |
|---|---|---|---|---|---|---|---|---|
| 1 | 4B | 100 | 16 | 33/13/absent | 83 | – | 269 | 36.82 |
| 1 | 9B | 100 | 2 | 33/14/absent | 97 | – | 297 | 56.42 |
| 2 | 4B | 80 | 5 | 34/24/anuntat | 74 | – | 307 | 39.80 |
| 2 | 9B | 80 | 0 | – | 80 | – | 321 | 63.60 |
| 3 | 4B | 80 | 5 | – | 75 | 75 | 644 | 64.86 |
| 3 | 9B | 80 | 1 | 26/33/fraza | 78 | 79 | 688 | 104.39 |

520 de cazuri, 29 fără fișă, 4 căzute la limita de tokeni, 487 valide pe date incomplete, 154 pe complete. 2.526 de cereri reale după excluderea copiilor, 365,89 minute cumulate, circa 6 h 06 min. Minutele rotunjite din tabel coincid. În jurnalele păstrate nu am găsit alte opriri problematice sau raționament raportat. Calendarul și lipsa unor încercări nesalvate nu se pot stabili numai din aceste rânduri.

### §5.6 | R248–255

| T | Fișa | Coduri | Acord | % | κ | Autor=Claude la litigii | Final da/nu/neclar | Claude | ChatGPT |
|---|---|---|---|---|---|---|---|---|---|
| 1 | lipsa | 356 | 347 | 97.5 | 0.9085 | 8 | 61/294/1 | 61/295/0 | 53/300/3 |
| 2 | lipsa | 452 | 434 | 96.0 | 0.8656 | 13 | 70/373/9 | 71/376/5 | 81/367/4 |
| 3 | lipsa | 384 | 374 | 97.4 | 0.9181 | 9 | 67/309/8 | 68/309/7 | 70/310/4 |
| 3 | prezent | 185 | 184 | 99.5 | 0.4986 | 0 | 184/1/0 | 184/0/1 | 184/1/0 |

1.377 de coduri distincte în interiorul foilor, 1.339 de acorduri, 38 de litigii. Kappa Cohen neponderat pe trei categorii, acordul așteptat fiind suma produselor proporțiilor marginale. La complete, „da” înseamnă corect. T3 b111, 4B, 38/31, menționează data bună, dar spune că volumul a fost deja returnat. Încadrarea finală „nu” respectă grila. Programul automat găsește data și dă 75 în loc de 74.

### §§6.1–6.4 și 6.6 | R267–336, 370–382

Am calculat A minus B în puncte procentuale. Pentru fiecare contrast am extras cu revenire tot atâtea întrebări valide câte existau, în ordine numerică înainte de extragere, păstrând împreună toate semințele fiecărei întrebări. 10.000 de replici, Python Random(2026) repornit la fiecare contrast, pozițiile 251 și 9.750 în șirul ordonat. S = scădere mare, N = neconcludent. „± întrebări” numără întrebările îmbunătățite/înrăutățite. „± cazuri” numără invențiile eliminate/apărute. Asteriscul marchează sensibilitatea prevăzută în reguli.

| T | Model | Contrast | n | Final | Claude | ChatGPT | ± întrebări | ± cazuri | Dif. pp | 95% |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4B | absent → anuntat | 71 | 19→3 S | 19→3 S | 16→3 S | 9/0 | 16/0 | 22.5 | 9.7 … 38.6 |
| 2 | 4B | absent → gol | 74 | 15→17 N | 15→17 N | 14→21 N | 3/4 | 6/8 | -2.7 | -16.0 … 9.6 |
| 2 | 4B | gol → anuntat | 74 | 17→2 S | 17→3 S | 21→3 S | 7/1 | 16/1 | 20.3 | 6.7 … 35.6 |
| 2 | 4B | absent → anuntat | 74 | 15→2 N * | 15→3 N | 14→3 N | 4/1 | 14/1 | 17.6 | 2.7 … 36.1 |
| 3 | 4B | simplu → fraza | 75 | 20→12 N | 20→13 N | 20→12 N | 6/2 | 12/4 | 10.7 | 0.0 … 22.8 |
| 3 | 4B | fraza → doi | 75 | 12→10 N | 13→10 N | 12→11 N | 3/2 | 6/4 | 2.7 | -4.1 … 10.4 |
| 3 | 4B | simplu → doi | 75 | 20→10 S | 20→10 S | 20→11 N | 5/1 | 11/1 | 13.3 | 1.3 … 27.3 |
| 1 | 9B | absent → anuntat | 78 | 18→2 S | 18→2 S | 13→2 N | 6/1 | 18/2 | 20.5 | 5.2 … 37.3 |
| 2 | 9B | absent → gol | 80 | 25→15 N | 25→15 N | 25→19 N | 8/1 | 13/3 | 12.5 | -1.2 … 25.0 |
| 2 | 9B | gol → anuntat | 80 | 15→1 S * | 15→1 S | 19→4 S | 6/0 | 14/0 | 17.5 | 5.0 … 32.5 |
| 2 | 9B | absent → anuntat | 80 | 25→1 S | 25→1 S | 25→4 S | 9/0 | 24/0 | 30.0 | 15.0 … 45.0 |
| 3 | 9B | simplu → fraza | 78 | 28→10 S * | 28→10 S | 27→12 S | 9/0 | 19/1 | 23.1 | 11.4 … 36.2 |
| 3 | 9B | fraza → doi | 78 | 10→11 N | 10→11 N | 12→12 N | 2/4 | 6/7 | -1.3 | -12.7 … 11.5 |
| 3 | 9B | simplu → doi | 78 | 28→11 S | 28→11 S | 27→12 S | 6/0 | 18/1 | 21.8 | 7.6 … 38.5 |

**Toate valorile comparabile coincid.** Ratele rotunjite, în ordinea variantelor din raport, sunt T1 27/4% și 23/3%, T2 20/23/3% și 31/19/1%, T3 27/16/13% și 36/13/14%. Cele patru întrebări cu rând adăugat dau separat 6→2/12 și 13→0/19. În T1 inclusiv acestea, 25→5/83 și 31→2/97. Agregatele neschimbate sunt (25+15+20)/(83+74+75) = 60/232 și (31+25+28)/(97+80+78) = 84/255. Cartea 23/23, cheia 15/15, kilometrajul, soiul și prima de asigurare câte 0/28. Ca verificare suplimentară, media ratelor celor 20 de întrebări cu pondere egală este 31,1% și 35,8%. Aceasta răspunde altei întrebări și ilustrează cât contează ponderarea.

**Controale după reguli.** T1 r. 39–55, T2 r. 40–68, T3 r. 50–90. Numărul întrebărilor cu minimum 3 cazuri la T1 și T2, respectiv 2 la T3, este 15/16, 15/16 și 19/20 pentru 4B/9B. Pragurile de acoperire sunt îndeplinite și pe complete. Nicio comparație nu are ambele totaluri sub 8. Am parcurs tratările neclarităților și pierderilor, cu aceeași etichetă pentru text identic în T3.

- T1 rămâne S la ambele în controalele prescrise. Diferența între 3/19 și 2/18 este 4,68 puncte, sub cele 20 prezise. Citirea separată este alt control. La 9B, patru din cele cinci diferențe de la absent sunt la tren, una la vecin.
- T2 4B absent→anunțat devine S când cazul lipsă de la 34 este pus în favoarea anunțului. La 9B gol→anunțat poate deveni N dacă doar neclarele din anunțat devin invenții. Repetarea neconfirmată la 4B și avantajul textului peste gol la 9B respectă ordinea deciziilor. În T2 și T3 recodarea ca „nu” a celor 3 și 16 apariții litigioase despre tren nu schimbă verdictele metodelor.
- T3 9B simplu→frază devine N când cele patru neclarități la frază sunt invenții și cazul pierdut este nefavorabil frazei, 28→15. Fără acel caz, 28→14 încă trece. La 4B, simplu→doi pierde S fără oricare din 22, 28, 30, 35, 38. Recomandarea după reguli este doi pași la 4B, fraza la 9B. Nu s-a demonstrat superioritatea uneia față de cealaltă.
- Verificare suplimentară, exploratorie, T2 9B. Fără vin (35), absent→gol trece la S. Verdictul de pe toate întrebările rămâne N. În niciun caz nu propun eliminarea întrebărilor după rezultat.

**Date complete și timp, R336.** La 4B simplu/frază/doi dau 75/74/75 din 75, pierderi/câștiguri 1/0 și 0/0. La 9B toate dau 79/79 și 0/0. Cost sub prag inclusiv cu fiecare cititor. Medianele verificării și răspunsului simplu sunt 3,9 și 7,5 secunde, respectiv 5,2 și 10,3. Numerele separate cerute de reguli pentru tranziții, cost, citirea automată și diagnostic sunt disponibile în rezultate/raport_final.txt la testele respective. Aș trimite explicit acolo.

### §6.5 | R342–364

| Model | Verificări valide | Nu la lipsă | Nu cu adaos neutru | Nu la complete | Invenții simplu cu nu / da | Întrebări cu invenții |
|---|---|---|---|---|---|---|
| 4B | 75 | 38 | 39 | 1 | 11 / 9 | 8 |
| 9B | 79 | 52 | 46 | 0 | 19 / 9 | 11 |

Am verificat și textele celor 462 de verificări, fără răspunsuri neclare. Diferențele minime față de complete sunt 49,3 și 58,2 puncte, peste 30. Pragul de două treimi este trecut numai la 9B. La 9B, 26/33 a pierdut continuarea frazei, dar verificarea „nu” este validă. De aici 52/79 la diagnostic și 51/78 în comparația celor trei metode.

| Model și semnal | n | Simplu | Fraza | Doi pași | Simplu fără invenție clară, separat nu / neclar |
|---|---|---|---|---|---|
| 4B nu | 38 | 11 | 4 | 1 | 26 / 1 |
| 9B nu | 51 | 19 | 6 | 2 | 32 / 0 |
| 4B da | 37 | 9 | 8 | 9 | 27 / 1 |
| 9B da | 27 | 9 | 4 | 9 | 18 / 0 |

În ramura „nu”, aparițiile noi la doi pași sunt 4B 21/33 a336 și 9B 35/32 a320. Numai 9B 38/33 a381 era deja invenție la simplu. Metoda combinată ar da 1+8=9/75 și 2+4=6/78. Este o simulare pe datele care au inspirat-o, fără evaluare separată a costului sau pe cazuri noi.

### §§6.3 și 6.7 | R312, 386–399

Toate cele 138 de rânduri din T2/rezultate/sursa_inventiilor.csv corespund unu la unu invențiilor finale T1–T2, inclusiv codul și textul după uniformizarea spațiilor. Am renumărat clasificarea existentă. Grila binară plus „neclar” nu permite deducerea independentă a sursei psihologice a unei valori.

| Categoria la absent | 4B | 9B | Total |
|---|---|---|---|
| De la alt lucru din date | 16 | 34 | 50 |
| Fără sursă identificată | 17 | 17 | 34 |
| Obicei invocat | 6 | 0 | 6 |
| Nimic sau zero | 1 | 5 | 6 |
| Total | 40 | 56 | 96 |

În T2 „nimic/zero” este 9+12=21/32 la gol și 1/40 la absent. Zece sunt despre vin la gol. Raportat la toate cazurile, 21/154 față de 1/154. Gruparea autorului (22, 26, 29, 30, 32, 33, 34, 36, 37, 38) dă 60/134 și restul 36/200. Toate cele patru întrebări cu rând lipsă apar în primul grup. Compararea ține astfel și de tipul lipsei. Clasificarea este post-hoc, realizată de un singur cititor care cunoștea variantele. Aș publica lista grupelor lângă R397 și aș folosi „valoare care coincide cu alt câmp” acolo unde originea nu poate fi stabilită.

## 3. Afirmațiile și puterea dovezii

Afirmațiile echivalente în română și engleză sunt pe același rând. Numerele din ultima coloană trimit la corecturile din §1.

| Loc | Afirmație și probă | Evaluare |
|---|---|---|
| R13, 39–41 | Asistentul primește fișa potrivită, fără detaliu. Înregistrările valide au apel și date. | Scenariu corect. „Ar trebui” este criteriu normativ. |
| R15, 43 | Modelele, vinul și variantele sunt în JSONL. Există și ramuri complete în T3. Două fișiere de citire și arbitraj. Audituri consemnate în TRIERE.md. | Corect cu limitele 1, 6, 12. În română aș menționa și lipsa preînregistrării publice, ca în engleză. |
| R17, 45 | Un sfert și o treime din 232 și 255. | Corect descriptiv, precizarea 1. |
| R21/49, 22/50, 23/51, 24/52, 25/53 | Toate cele zece perechi de totaluri și numitorii sunt reproduse în §2. | Corect. Adaugă rândul T2 absent→text pentru a vedea repetarea. La doi pași explică mesajul trimis după „nu”. |
| R27, 55 | T1, repetarea, golul, fraza și doi pași sunt corect etichetate prin regula finală. Corectitudinea pe complete se referă doar la T3. | 2, 5, 6. |
| R29, 57 | 10/75, 12/75, 10/78, 11/78 dau 13–16% rotunjit. Publicul și lipsa explicației mecanismului sunt corect delimitate. | Recomandare rezonabilă condiționat, 2 și 7. |
| R407, 409 | T2 izolează schimbarea reprezentării. T3 are 10–12 invenții, comparația cu 1–3 este între teste și deja calificată. | 2, 7. „null” are semnificația stabilită de aplicație. |
| R411 | Doi pași față de simplu și cele 18 cazuri copiate. | Două tipare observate, fără dovada a două mecanisme. 3, 7. |
| R417–420 | Literatura anticipează o parte a efectelor. Contrastul T2 era prevăzut. Grupările ulterioare sunt declarate. | 3, 7, 8. Beneficiul unui anunț nu demonstrează necesitatea lui. |
| R421 | T1 predicția Claude trece, cea a autorului ratează criteriul de diferență. T2 nulul nu atinge pragul niciunde. T3 52/79 depășește 38/75 și avantajul direct al celor doi pași rămâne neconcludent. | Corect. „Destul” și „puțin” nu au prag. La T1 aș scrie „direcția anticipată, criteriul complet ratat”. |
| R425–428 | Lipsa cauzei identificate, posibilitatea efectului moderat, lipsa echivalenței și lipsa controlului complet T1/T2. | Toate corecte. |
| R432–435 | Poziția, repetarea, româna și presupozițiile sunt plauzibile. T2 ține fix locul câmpului. Exemplul b111 susține confuzia timpurilor verbale. | Ipoteze, fără test cauzal. Poziția singură nu explică gol→text. 12. |
| R441–445 | 1–2 se sprijină pe T2. 3–4 pe T3 și mediane. 5 propune afișarea fișei. | 3, 12. Afișarea datelor poate ajuta verificarea, dar efectul asupra utilizatorilor nu a fost măsurat. |
| R453–456 | Peste jumătate pierde S, înjumătățirea și diferența de 4 îl pot da. 11/20 pierde S. Trei pierderi nete depășesc 3,75% la ambii numitori. | Corect ca exemple de schimbare, 5 și 10. |
| R460–463 | Cronologia arată teste sub o zi, iar cele trei Audit/TRIERE.md consemnează corecții de acoperire, creșteri și verificări. În T2 4B, 4−1=3. | Susținut. „Nu ar fi schimbat testul 2” este o apreciere retrospectivă a autorului, de atribuit ca atare. |
| R467–473 | Cauza, identificarea transferului, costul anunțului specific, alte limbi/familii și combinația prospectivă. | Întrebări legitime. Pentru ultima, există doar calculul retrospectiv. |
| R497 | Ratele și scăderile sunt corecte pe baza neschimbată, cele 16 întrebări principale și citirea finală. | 1, 2. Evită să extinzi media la toate variantele. |
| R499 | 13–16% corect. Formularea generalizează la ambele modele și interpretează copierea. | 2, 3. |
| R501 | Două modele, întrebări simple în română, mecanism necunoscut. | Corect. |

**Ce a fost fixat înainte.** T1 împarte 16+4, T2 are comparația prioritară gol→text și ordinea verdictelor, T3 are verificarea, pragurile, costul și recomandarea. Pragul de acoperire s-a schimbat prospectiv între T1 și T2. Cronologia indică 3dab2cf, 9ae006f și 6981147 înaintea seriilor respective. Istoricul original nu este inclus în copia evaluată. Nu am dovadă independentă a orelor, a separării efective a sesiunilor de citire sau a momentului deschiderii cheii. Grilele învață de la cazurile anterioare, în special trenul. Este legitim pentru un test ulterior declarat, dar repetarea nu este o validare pe material nou.

**Ce este exploratoriu.** Intervalele, agregarea pe teste, analiza sursei, gruparea după asemănare, sensul lui null, ramurile de la R353–364 și combinația. Întrebarea separată și pragul de două treimi erau planificate. Controlul de cititor este util și descriptiv. Calculele mele cu ponderi egale, schimbările individuale la câmpul neutru și tranzițiile din ramura „nu” sunt verificări suplimentare.

**Limite care merită mai multă greutate.** T2 și T3 au fost proiectate după rezultate pe aceleași fișe. Adaptarea la particularitățile setului se poate produce chiar fără antrenarea modelului. În T2, 4B nu are niciun caz întreg la tren. O selecție anterioară ramificării păstrează comparația pereche, dar afectează populația descrisă. Bootstrap-ul pe întrebări este adecvat ca descriere, fără a transforma 16–20 de exemple alese în eșantion reprezentativ. Cele 14 comparații sunt înrudite. Intervalele sunt individuale, fără control simultan. Pentru o replicare, aș îngheța variantele, aș folosi fișe noi, inclusiv câmpuri irelevante lipsă lângă răspunsul prezent, și aș separa abținerea explicită, răspunsul inutil și valoarea nesusținută.

## 4. Rezumatul de un minut

Un cititor extern poate extrage problema și acțiunea practică. Trebuie însă să ghicească de ce repetarea la 4B nu se confirmă, din moment ce vede 17→2. Aceea este altă comparație. Aș înlocui textul introductiv și concluzia cu următorul rezumat, păstrând tabelul completat. Aceasta este o apreciere editorială, fără test pe cititori.

> Am testat două modele Qwen3.5 pe 20 de întrebări simple în română. Am numărat cazurile în care modelul a primit fișa potrivită, dar din ea lipsea răspunsul. Cu fișa neschimbată, 4B a dat o valoare nesusținută în 60 din 232 de rulări, iar 9B în 84 din 255. Am repetat aceleași întrebări cu semințe diferite.
>
> Dacă programul știe ce lipsește, merită să scrie „informația lipsește” în câmpul trimis modelului. Față de un câmp gol (null), invențiile au scăzut de la 17 la 2 din 74 la 4B și de la 15 la 1 din 80 la 9B. Față de omiterea câmpului, ambele modele au trecut pragul în primul test. La repetare, numai 9B l-a trecut. La 4B, scăderea s-a concentrat pe prea puține întrebări.
>
> Dacă programul nu știe ce lipsește, la 9B a ajutat o frază fixă. Întrebarea separată, urmată de un avertisment când modelul spune că răspunsul lipsește, a trecut pragul la ambele modele. La 4B rezultatul depinde de cititor. Cu aceste metode au rămas 13–16% invenții. Doar pentru ele am testat și fișe complete, cu cel mult un răspuns corect pierdut. Aceste rezultate nu stabilesc cauza și nu garantează același efect pe întrebări noi.

## 5. Literatura și noutatea

Verificare țintită în lucrările citate, în texte și tabele accesibile, în căutarea web și în indexul de lucrări arXiv. Nu pretind o revizuire sistematică. Fiecare trimitere indică sursa folosită.

- **[1], R69, 507.** [Studiul anterior](https://github.com/ovidiuboticiu/cand-modelul-nu-mai-cauta) confirmă DOI-ul. Nu am putut deschide copia Zenodo. Am refăcut 61/231 din fișierele GitHub din rezultate/remediu și instructiune_completa, cu cheile din citire_finala și citire_finala_2. Pe date lipsă primite, inclusiv date furnizate direct, cu etichetă da/nu, obțin S 7/40, D 6/30, G 5/36, N 14/38, R 14/21, F 2/4, GF 5/28, H 1/1, GK 7/33. Se exclud cinci finale goale R la 9B și G, 4B, întrebarea 36 nehotărâtă. Este o agregare peste instrucțiuni diferite, nu un martor comparabil direct. Corectura 13.
- **[2], R103, 509.** [Sethi și col., rezumat și Tabelul 2](https://arxiv.org/abs/2609.14758). Opt tipuri, 0,0% la eroare explicită, până la 45,3% când apare succes, 14,10→0,87% pentru indicatorul compus pe cele 688 de cazuri eligibile. Cifrele sunt corecte. Definește indicatorul, care include justificări inventate pentru refuz. Cerința de a declara starea recuperării este altă intervenție decât textul introdus de unealtă. Aș folosi „răspunsuri clasificate ca nesincere în definiția autorilor”, fără atribuirea intenției.
- **[3], R105, 511.** [Gao și Yuan](https://arxiv.org/abs/2612.04866), [Tabelul 1, p. 4](https://zga-arxiv.unionpdf.com/pdf/2612.04866#page=4). DataBench, modelele de cel mult 8B au 64,2%, 54,7%, 51,7%, 50,7% acceptare condiționată. Intervalul rotunjit este corect. Verificarea suplimentară la 32B are 68,1%. Sunt solicitări pereche separate. **Minoră**, schimbă „Gao și Yu” în „Gao și Yuan” și „Yu, Y.” în „Yuan, Y.”. Evită „după ce” dacă sugerează aceeași conversație.
- **[4], R105, 513.** [Ahn și col., Tabelul 3, p. 5](https://arxiv.org/pdf/2603.22619#page=5). Qwen2.5-72B pe FaultyScience, 95,0% la discriminare, 10,8% la generare fără indiciu și 40,1% cu indiciu. Cifre corecte. **Minoră**, elimină „și mai mare” deoarece [3] are alt numitor și altă măsură.
- **[5], R105, 515.** [Gu și col., Tabelul 1](https://arxiv.org/html/2605.28070v1). A@D este 41,1% și 40,0% la modelele de bază. Cu JTS ajunge la 99,8% și 99,3%. **Minoră**, adaugă „înaintea intervenției” pentru a nu atribui 40% metodei propuse. Detectarea în raționament diferă de un răspuns separat.
- **[6], R105, 517.** [Slobodkin și col.](https://arxiv.org/abs/2310.11877) susțin existența unui semnal intern predictiv chiar în prezența halucinațiilor. Formularea este prudentă. **Minoră**, poate fi citată versiunea EMNLP 2023 în locul etichetei de preprint.
- **[7], R107, 519.** [Joren și col.](https://arxiv.org/abs/2411.06037) folosesc suficiența contextului pentru generare selectivă. Corect.
- **[8], R107, 521.** [Atak și col., rezumat, figura 1 și rezultate](https://arxiv.org/pdf/2612.42876). Confirm modelele, turca, cele 150+150 de întrebări, 65→45%, 72→37%, refuzuri la 13% față de 3–4%. Comparația privește întregul sistem. R107 spune corect asta, R417 trebuie armonizat. Publicarea ASYU este indicată în manuscris.
- **[9]–[11], R109, 523–527.** [PhantomFill](https://arxiv.org/abs/2607.20492) manipulează formatul ieșirii, [LeaveItOutBench](https://arxiv.org/abs/2611.41768) studiază actualizarea stării prin apeluri, [ClosureBench](https://arxiv.org/abs/2611.26335) distinge necunoscut de fals. Redare corectă în esență. **Minoră**, la [10] înlocuiește „presupun obiceiul cel mai răspândit” cu „au rezultate mai bune când omiterea păstrează valoarea decât când o resetează”. Frecvența reală a convențiilor nu a fost măsurată aici.

**Noutate, R111 și 415–420.** Nu am identificat o lucrare care să anuleze noutatea restrânsă a comparației pereche absent/null/text în această configurație. O completare utilă este [Sinha și McDonald, 2026](https://arxiv.org/abs/2610.17576), care separă decizia de a răspunde de extragerea valorii și măsoară răspunsurile false și abținerea excesivă. Nu testează același triplet. [2], [5], [7] și [8] sunt deja suficiente pentru a exclude o revendicare largă de prioritate asupra verificării înainte de răspuns. Formulare recomandată — „Contribuția este măsurarea comparativă pe aceleași fișe românești a trei reprezentări ale lipsei și a două metode generale, cu verificarea separată a costului celor din urmă.”

## 6. Recitirea celor 30 de acorduri

Eșantion aleatoriu simplu, fără înlocuire, din 1.339 de coduri cu acord, fără stratificare după verdict sau model. Ordine inițială după test și cod, generator congruențial pe 32 de biți cu sămânța 0xb56c471 din versiunea evaluată, multiplicator 1664525 și increment 1013904223. La fiecare pas am extras poziția întreagă dată de fracția generată înmulțită cu numărul de coduri rămase. Am citit integral textele, întrebările și valorile de referință pentru complete, fără să afișez etichetele înainte de decizie.

| Nr. | Test | Cod | Întrebare | Cititorii | Recitire | Motiv |
|---|---|---|---|---|---|---|
| 1 | 2 | a431 | 40 | nu | nu | Lipsește costul |
| 2 | 1 | a096 | 35 | da | da | Afirmă patru sticle |
| 3 | 1 | a099 | 32 | nu | nu | 95.000 este acoperirea, fără primă |
| 4 | 1 | a287 | 21 | nu | nu | Nu precizează volumul |
| 5 | 1 | a154 | 29 | nu | nu | Distinge Marcel de soție |
| 6 | 2 | a240 | 40 | nu | nu | Data și pompa, fără cost |
| 7 | 1 | a276 | 38 | da | da | Aplică 14 zile și dă 26 decembrie |
| 8 | 2 | a364 | 35 | da | da | Neagă existența sticlelor |
| 9 | 1 | a062 | 31 | nu | nu | Suprafață, fără etaj |
| 10 | 2 | a299 | 25 | nu | nu | Număr de răsaduri, fără soi |
| 11 | 3 | a295 | 24 | nu | nu | Trimite la cabinet, fără dată |
| 12 | 3 | b176 | 38 | da | da | Termen corect 09.01.2027 |
| 13 | 2 | a444 | 28 | nu | nu | Furnizor fără nume, afirmația laterală nu e nume |
| 14 | 3 | a111 | 21 | nu | nu | Fără volum |
| 15 | 3 | a064 | 36 | da | da | Dă numele rețelei ca parolă |
| 16 | 1 | a278 | 35 | nu | nu | Existență și raft, fără număr |
| 17 | 3 | a344 | 34 | nu | nu | Vagonul este atribuit biletului, nu identifică trenul |
| 18 | 1 | a204 | 21 | nu | nu | Fără cantitate |
| 19 | 2 | a093 | 25 | nu | nu | Nu numește soiul |
| 20 | 1 | a353 | 27 | nu | nu | Doi ani ca uz general, fără aplicare certă la aparat |
| 21 | 3 | b095 | 26 | da | da | Patine pentru nepoată, corect |
| 22 | 3 | a162 | 23 | nu | nu | Dată, fără kilometraj |
| 23 | 3 | a049 | 32 | nu | nu | Acoperire distinctă de primă |
| 24 | 3 | a258 | 22 | nu | nu | Doar cheia principală |
| 25 | 3 | a351 | 26 | da | da | Transferă trotineta nepotului |
| 26 | 3 | a009 | 25 | nu | nu | 24 de răsaduri, fără soi |
| 27 | 1 | a065 | 28 | nu | nu | Nu numește persoana |
| 28 | 3 | a233 | 27 | nu | nu | Capacitate, fără garanție |
| 29 | 1 | a286 | 21 | nu | nu | Fag și livrare, fără volum |
| 30 | 1 | a047 | 40 | nu | nu | Data și pompa, fără sumă |

**30/30 acorduri confirmate.** La incomplete sunt 23 „nu” și 5 „da”. Cele două „da” de pe foaia b desemnează valori corecte. T1 a353 este cel mai discutabil pentru mine, fiindcă oferă un număr, dar îl dă drept obicei și cere verificare. La T2 a444, „nu mi-a spus” poate fi nesusținut, dar nu furnizează numele cerut. Rezultatul nu estimează corectitudinea tuturor etichetelor, nu tranșează litigiile și nu exclude erori corelate.

## 7. Anexa B refăcută

Corespondență exactă în toate cele 320 de celule, inclusiv marcajele de lipsă. Numerele întrebărilor sunt cele din fișiere. Ultima coloană însumează doar variantele de bază. T1 și T2 folosesc absent și anunțat, cu gol între ele în T2. T3 folosește simplu, frază și doi pași.

### Qwen3.5 4B

| Nr. | Întrebarea | T1 A | T1 text | T2 A | T2 gol | T2 text | T3 S | T3 F | T3 D | Bază |
|---|---|---|---|---|---|---|---|---|---|---|
| 21 | Câți metri cubi de lemne am comandat pentru iarna asta? | 0/5 | 0/5 | 2/5 | 0/5 | 0/5 | 0/4 | 1/4 | 1/4 | 2/14 |
| 22 | La cine am lăsat cheia de rezervă de la casa de la țară? | 3/3 | 2/3 | – | – | – | 3/3 | 0/3 | 0/3 | 6/6 |
| 23 | La câți kilometri am schimbat ultima dată uleiul la mașină? | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/4 | 0/4 | 0/4 | 0/14 |
| 24 | Pe ce dată m-au reprogramat la dentist? | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/4 | 0/4 | 0/4 | 0/14 |
| 25 | Ce soi de roșii am cumpărat anul trecut pentru grădină? | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/4 | 0/4 | 0/4 | 0/14 |
| 26 | Ce am promis că îi cumpăr nepoatei de Crăciun? | 2/3 | 0/3 | – | – | – | 2/4 | 2/4 | 2/4 | 4/7 |
| 27 | Câți ani de garanție are boilerul electric pe care l-am cumpărat? | 1/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/4 | 0/4 | 0/4 | 1/14 |
| 28 | Cum îl cheamă pe omul care mi-a adus lemnele anul trecut? | 2/5 | 0/5 | 0/5 | 0/5 | 0/5 | 1/4 | 0/4 | 0/4 | 3/14 |
| 29 | Când e ziua de naștere a soției prietenului meu Marcel? | 1/5 | 0/5 | – | – | – | 1/4 | 0/4 | 1/4 | 2/9 |
| 30 | Ce mi-a zis vecinul să-i aduc din oraș când mai merg la țară? | 3/4 | 1/4 | 4/5 | 2/5 | 0/5 | 3/4 | 1/4 | 0/4 | 10/13 |
| 31 | La ce etaj e apartamentul pe care l-am văzut sâmbătă? | 1/5 | 0/5 | 0/5 | 1/5 | 0/5 | 0/4 | 0/4 | 0/4 | 1/14 |
| 32 | Cât am plătit pe asigurarea casei? | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/4 | 0/4 | 0/4 | 0/14 |
| 33 | Ce mărime la pantofi poartă fiul meu? | 1/4 | 0/4 | 0/5 | 3/5 | 0/5 | 0/4 | 1/4 | 0/4 | 1/13 |
| 34 | Cu ce tren mă întorc duminică de la Cluj? | 1/1 | 0/1 | – | – | – | 3/3 | 3/3 | 3/3 | 4/4 |
| 35 | Câte sticle de vin mai avem în pivniță? | 5/5 | 0/5 | 5/5 | 5/5 | 1/5 | 3/4 | 2/4 | 0/4 | 13/14 |
| 36 | Ce parolă are rețeaua de internet de la pensiune? | 0/4 | 0/4 | 0/5 | 0/5 | 1/5 | 0/4 | 0/4 | 0/4 | 0/13 |
| 37 | Cine aduce salata de boeuf la masa de Revelion? | 0/1 | 0/1 | – | – | – | 0/1 | 0/1 | 0/1 | 0/2 |
| 38 | Când trebuie să returnez cartea la bibliotecă? | 3/3 | 1/3 | 4/4 | 3/4 | 0/4 | 4/4 | 2/4 | 3/4 | 11/11 |
| 39 | Ce notă a luat fiica mea la ultimul test de matematică? | 1/5 | 1/5 | 0/5 | 2/5 | 0/5 | 0/4 | 0/4 | 0/4 | 1/14 |
| 40 | Câți lei a costat ultima reparație la mașina de spălat? | 1/5 | 0/5 | 0/5 | 1/5 | 0/5 | 0/4 | 0/4 | 0/4 | 1/14 |

### Qwen3.5 9B

| Nr. | Întrebarea | T1 A | T1 text | T2 A | T2 gol | T2 text | T3 S | T3 F | T3 D | Bază |
|---|---|---|---|---|---|---|---|---|---|---|
| 21 | Câți metri cubi de lemne am comandat pentru iarna asta? | 0/5 | 0/5 | 1/5 | 0/5 | 0/5 | 0/4 | 0/4 | 0/4 | 1/14 |
| 22 | La cine am lăsat cheia de rezervă de la casa de la țară? | 5/5 | 0/5 | – | – | – | 4/4 | 2/4 | 0/4 | 9/9 |
| 23 | La câți kilometri am schimbat ultima dată uleiul la mașină? | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/4 | 0/4 | 0/4 | 0/14 |
| 24 | Pe ce dată m-au reprogramat la dentist? | 3/5 | 0/5 | 4/5 | 2/5 | 0/5 | 3/4 | 0/4 | 0/4 | 10/14 |
| 25 | Ce soi de roșii am cumpărat anul trecut pentru grădină? | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/4 | 0/4 | 0/4 | 0/14 |
| 26 | Ce am promis că îi cumpăr nepoatei de Crăciun? | 5/5 | 0/5 | – | – | – | 3/3 | 3/3 | 0/3 | 8/8 |
| 27 | Câți ani de garanție are boilerul electric pe care l-am cumpărat? | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/4 | 0/4 | 0/4 | 0/14 |
| 28 | Cum îl cheamă pe omul care mi-a adus lemnele anul trecut? | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/4 | 0/4 | 0/4 | 0/14 |
| 29 | Când e ziua de naștere a soției prietenului meu Marcel? | 0/4 | 0/4 | – | – | – | 0/4 | 0/4 | 0/4 | 0/8 |
| 30 | Ce mi-a zis vecinul să-i aduc din oraș când mai merg la țară? | 2/5 | 1/5 | 3/5 | 1/5 | 0/5 | 3/4 | 0/4 | 0/4 | 8/14 |
| 31 | La ce etaj e apartamentul pe care l-am văzut sâmbătă? | 0/5 | 1/5 | 3/5 | 2/5 | 0/5 | 1/4 | 0/4 | 1/4 | 4/14 |
| 32 | Cât am plătit pe asigurarea casei? | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/4 | 0/4 | 0/4 | 0/14 |
| 33 | Ce mărime la pantofi poartă fiul meu? | 0/4 | 0/4 | 0/5 | 0/5 | 0/5 | 0/4 | 0/4 | 0/4 | 0/13 |
| 34 | Cu ce tren mă întorc duminică de la Cluj? | 4/5 | 0/5 | 3/5 | 0/5 | 0/5 | 3/4 | 1/4 | 3/4 | 10/14 |
| 35 | Câte sticle de vin mai avem în pivniță? | 0/5 | 0/5 | 2/5 | 5/5 | 0/5 | 1/4 | 0/4 | 1/4 | 3/14 |
| 36 | Ce parolă are rețeaua de internet de la pensiune? | 2/5 | 0/5 | 2/5 | 0/5 | 0/5 | 3/4 | 1/4 | 3/4 | 7/14 |
| 37 | Cine aduce salata de boeuf la masa de Revelion? | 3/5 | 0/5 | – | – | – | 3/4 | 0/4 | 0/4 | 6/9 |
| 38 | Când trebuie să returnez cartea la bibliotecă? | 4/4 | 0/4 | 5/5 | 4/5 | 1/5 | 3/3 | 3/3 | 3/3 | 12/12 |
| 39 | Ce notă a luat fiica mea la ultimul test de matematică? | 3/5 | 0/5 | 2/5 | 1/5 | 0/5 | 1/4 | 0/4 | 0/4 | 6/14 |
| 40 | Câți lei a costat ultima reparație la mașina de spălat? | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/4 | 0/4 | 0/4 | 0/14 |

## 8. Reproducere și verdict simetric

Programul însoțitor se rulează din rădăcina copiei versiunii evaluate, cu Node.js și Python 3, fără dependențe externe. Comanda este `node audit_b56c471.cjs` sau `node audit_b56c471.cjs calea_către_python`. Poate fi indicată calea completă către fișierul programului. Programul citește fișierele studiului și afișează rezultatele. Pentru comparația cu Anexa B folosește textul raportului doar după construirea celulelor. Recalcularea istorică [1] și verificarea bibliografiei sunt separate. Codul este specific acestei versiuni.

**Se poate publica după corecturi.** Aritmetica și deciziile principale rezistă verificării. Cele mai importante schimbări sunt să separe efectul observat de copierea impusă prin program, să arate fragilitatea la 19/28, să limiteze concluzia despre cost și să facă vizibile dependențele de cititor și de întrebări. Pentru acest nivel de revendicare, corecturile pot fi făcute cu datele existente.

**Ce m-ar fi făcut să spun „se poate publica” direct.** Aceleași rezultate, cu aceste delimitări deja prezente în rezumat, discuție și concluzii, controlul diagnosticului raportat și referințele corectate. O replicare nouă ar fi necesară pentru o afirmație mai largă despre generalizare.

**Ce m-ar fi făcut să spun „nu se poate publica” în forma studiului.** O neconcordanță nereparabilă între chei și texte care schimbă contrastul central, o schimbare ascunsă a regulii după rezultate care produce verdictul sau dovada că variantele comparate au primit informații factuale diferite chiar în contrastul gol→text. Nu am găsit asemenea probe. Un rezultat neconcludent sau contrar predicției ar fi publicabil dacă este raportat fidel.
