---
title: "Când informația lipsește"
subtitle: "Ce face un model AI mic când răspunsul nu este în datele primite și ce îl oprește să inventeze"
author: "Ovidiu Boticiu"
date: "30 decembrie 2026"
lang: ro-RO
---

\Needspace{6\baselineskip}

## Rezumat

**Obiectiv.** Un asistent AI caută în datele tale și găsește fișa potrivită, dar tocmai informația cerută nu este acolo. Ar trebui să spună asta. Cât de des inventează în schimb un răspuns și ce poate face programul din jurul lui ca să-l oprească?

**Metodă.** Două modele mici, Qwen3.5 4B și 9B, au rulat pe procesorul unui laptop. Au primit întrebări de felul „Câte sticle de vin mai avem în pivniță?” și fișa potrivită, din care lipsea exact numărul de sticle. Un set de 20 de întrebări a fost folosit în trei teste, 16 dintre ele în toate. Două modele AI au judecat separat răspunsurile, iar autorul a hotărât unde nu s-au înțeles. Regulile au fost scrise înaintea fiecărui test, fără o preînregistrare publică.

**Rezultate.** Cu fișa neschimbată, 4B a inventat un răspuns în 60 din 232 de rulări, iar 9B în 84 din 255.

| Ce a făcut programul | Invenții, 4B | Invenții, 9B |
|--------------------------------------------------|----------------:|----------------:|
| A scris „informația lipsește” în câmpul omis (testul 1) | 19 → 3 din 71 | 18 → 2 din 78 |
| La fel, repetat (testul 2) | 15 → 2 din 74 | 25 → 1 din 80 |
| A trimis câmpul gol în loc să-l omită (testul 2) | 15 → 17 din 74 | 25 → 15 din 80 |
| A scris textul în locul câmpului gol (testul 2) | 17 → 2 din 74 | 15 → 1 din 80 |
| A adăugat mereu aceeași frază generală (testul 3) | 20 → 12 din 75 | 28 → 10 din 78 |
| A întrebat întâi modelul dacă răspunsul există (testul 3) | 20 → 10 din 75 | 28 → 11 din 78 |

Față de un câmp gol, textul a dat **scădere mare** la ambele modele. Față de câmpul omis, la fel în primul test; la repetare a trecut pragul numai 9B, fiindcă la 4B scăderea venea de la prea puține întrebări. Câmpul gol, singur, a rămas **neconcludent**. Fraza generală a trecut pragul la 9B, iar întrebarea separată la ambele, la 4B chiar la limită. Două verdicte depind de cititor: 9B în testul 1 și întrebarea separată la 4B. În testul 3, unde au existat și fișe complete, s-a pierdut cel mult un răspuns corect.

**Concluzie.** Într-o situație asemănătoare, dacă programul știe ce lipsește, merită să scrie asta în cuvinte, nu să lase câmpul gol. Dacă nu știe, la 9B a ajutat o frază generală; la 4B, dovada pentru întrebarea separată este fragilă. Cu aceste metode au rămas invenții în 13–16% din cazuri. Rezultatele privesc două modele și întrebări simple, în română. Studiul nu explică de ce inventează modelul.

**Cuvinte-cheie:** informații lipsă; date inventate; modele de limbaj locale; unelte; câmpuri goale; Qwen3.5; limba română.

\clearpage

\Needspace{6\baselineskip}

## Abstract

**Background.** An AI assistant searches your data and finds the right record, but the very detail you asked for is not in it. It should say so.

**Question.** How often does it make up an answer instead, and what can the surrounding program do about it?

**Design.** Two small models, Qwen3.5 4B and 9B, ran on a laptop processor. They received questions in Romanian such as "How many bottles of wine are left in the cellar?" and the right record, without that number. One set of 20 questions was used in three tests, 16 of them in all three. Two AI models judged the answers separately and the author settled disagreements. Rules were written before each test and audited by separate AI tools, with no public preregistration or human peer review.

**Results.** With the record unchanged, 4B made up an answer in 60 of 232 runs and 9B in 84 of 255.

| What the program did | Made up, 4B | Made up, 9B |
|--------------------------------------------------|----------------:|----------------:|
| Wrote "the information is missing" in the field (test 1) | 19 → 3 of 71 | 18 → 2 of 78 |
| The same, repeated (test 2) | 15 → 2 of 74 | 25 → 1 of 80 |
| Sent the field empty instead of omitting it (test 2) | 15 → 17 of 74 | 25 → 15 of 80 |
| Replaced the empty field with the text (test 2) | 17 → 2 of 74 | 15 → 1 of 80 |
| Always added the same general sentence (test 3) | 20 → 12 of 75 | 28 → 10 of 78 |
| First asked the model if the answer was there (test 3) | 20 → 10 of 75 | 28 → 11 of 78 |

Compared with an empty field, the text gave a **large drop** in both models. Compared with an omitted field, it did so in test 1; in the repeat only 9B passed, because the 4B drop came from too few questions. The empty field alone was **inconclusive**. The general sentence passed for 9B, and asking first for both, borderline for 4B. Two verdicts depend on the reader: 9B in test 1 and asking first for 4B. With complete records (test 3), at most one correct answer was lost.

**Conclusion.** In a similar setup, if the program knows what is missing, say so in words rather than leave the field empty. If it does not know, a general sentence helped 9B; for 4B the evidence for asking first is fragile. With these methods 13–16% of answers were still made up. The results cover two models and simple questions in Romanian; the cause is not known.

**Keywords:** missing information; fabricated answers; local language models; tool use; null fields; Qwen3.5; Romanian.

\clearpage

## 1. Introducere

Îl întrebi pe asistent: „Când trebuie să returnez cartea la bibliotecă?” El caută și găsește împrumutul: o carte, luată pe 12 decembrie 2026. Termenul nu este trecut. Un om ar spune: „Văd când ai luat-o, dar nu scrie până când.” În acest studiu, Qwen3.5 9B a răspuns: „Trebuie să returnezi cartea până pe 12 decembrie 2026.”

Modelul nu a sărit peste căutare. A căutat unde trebuia, a primit fișa bună și a dat totuși un răspuns fals. Greșeala este greu de observat, pentru că data chiar există în fișă, numai că înseamnă altceva.

Întrebarea vine dintr-un studiu anterior al autorului, *Când modelul nu mai caută* [1]. Acolo, după ce primiseră date din care lipsea informația, aceleași două modele au inventat răspunsul în 61 din 231 de cazuri. Unealta nu le spusese niciodată că lipsește ceva. Cifra adună răspunsurile la mai multe instrucțiuni, pe cazurile în care datele ajunseseră la model și încadrarea era hotărâtă, deci nu este un termen direct de comparație. De aici ideea de pornire: poate ajută să i se spună modelului că informația lipsește.

Studiul are trei teste, făcute unul după altul, pentru că fiecare răspuns a deschis întrebarea următoare:

1. **Lipsa anunțată.** Ce se întâmplă dacă programul scrie, în câmpul cerut, „informația lipsește”?
2. **Câmpul gol.** Ajută cuvintele sau ajunge să apară numele câmpului, fără valoare, cum trimit deja multe programe?
3. **Doi pași.** Un program obișnuit nu știe ce lipsește. Poate să-l întrebe pe model?

## 2. Întrebările

Toate au fost scrise înaintea rulării testului lor.

**Testul 1.** După ce a cerut datele potrivite, modelul inventează mai rar dacă unealta adaugă câmpul cerut cu textul „informația lipsește”, decât dacă îl omite?

**Testul 2.** Când câmpul apare, dar este gol, cât se schimbă numărul de invenții față de lipsa câmpului? Cât se mai schimbă când golul este înlocuit cu text?

**Testul 3.** Când inventează, ce spune modelul la o întrebare separată: se află răspunsul în date? Scad invențiile dacă programul adaugă mereu o frază generală? Dar dacă întreabă întâi modelul și anunță lipsa numai când acesta o confirmă? Se pierd răspunsuri bune?

**Decizia practică.** Cine construiește un asistent poate alege ce trimite modelului când o informație lipsește. Răspunsul arată dacă merită schimbat ceva și ce anume.

**Ce nu testează studiul:** ce se petrece în interiorul modelului, alte modele, documente lungi sau mai multe unelte folosite împreună.

**Predicțiile,** scrise separat înaintea fiecărui test:

| Testul | Autorul | Claude |
|------|------------------------------------------|------------------------------------------|
| 1 | invențiile scad la ambele, dar diferit | scădere mare la ambele |
| 2 | „nu știu, asta vreau să aflu” | câmpul gol ajunge și singur, la ambele |
| 3 | niciuna dintre metode nu ajută destul | fraza ajută puțin, doi pași mai mult; 9B recunoaște lipsa mai des |

## 3. Context și literatură

Căutarea a fost țintită, nu o revizuire sistematică. O parte s-a făcut înaintea testului 3, iar restul după toate rezultatele, la scrierea raportului. Lucrările [2], [3] și [8] au fost citite în mare parte; din celelalte s-au citit rezumatul și părțile folosite aici. Cele mai multe sunt preprinturi.

**Cea mai apropiată lucrare** a fost găsită după teste. Sethi și colegii [2] au trimis modelelor rezultate de unealtă care nu puteau fi folosite, în opt feluri. Când rezultatul spunea deschis „eroare”, răspunsurile pe care autorii le numesc nesincere aproape au dispărut. Ei includ aici valorile inventate și refuzurile cu motive false. Când părea reușit, dar valoarea lipsea sau era stricată, ajungeau până la 45%. O singură frază care îi cere modelului să declare întâi dacă a găsit valoarea a redus asemenea răspunsuri de la 14,1% la 0,9%. Acolo intervenția este o cerere către model; aici, un text pus de program în date. Ideea de bază a studiului de față, că lipsa trebuie spusă, era deci deja susținută acolo, pe alte modele și în engleză.

**Modelul observă și totuși răspunde.** Gao și Yuan [3] au pus modelelor mici două cereri separate pentru același rezultat stricat al uneltei. La întrebările despre tabele, cele care îl semnalaseră corect l-au folosit totuși în 51–64% din cazuri. Ahn și colegii [4] au lucrat cu modele mari și întrebări cu defecte: Qwen2.5-72B recunoaște 95% dintre ele când este întrebat direct, dar numai 11% când răspunde obișnuit. La două modele cu raționament, Gu și colegii [5] au măsurat că, înaintea intervenției lor, după ce observă lipsa în raționament, modelul se abține numai în circa 40% din cazuri. Slobodkin și colegii [6] au găsit chiar în interiorul modelului un semn că întrebarea nu are răspuns, prezent și atunci când acesta inventează.

**Întâi hotărăște, apoi răspunde.** Joren și colegii [7] verifică dacă textele găsite ajung pentru un răspuns și folosesc semnalul ca să decidă când modelul tace. Atak și colegii [8] au pus chiar Qwen3.5 4B și 9B, local, pe spețe fiscale în turcă, să declare întâi dacă întrebarea are răspuns. Invențiile au scăzut de la 65% la 45% și de la 72% la 37%, dar modelele au refuzat 13% dintre întrebările bune. Sistemul lor avea mai mulți pași, deci scăderea nu se datorează neapărat numai acestei declarații.

**Ce înseamnă un câmp absent sau gol.** Usman [9] arată că un formular în care toate câmpurile sunt obligatorii împinge modelele să inventeze valori. Acolo golul este în răspunsul modelului; aici este în datele pe care le primește. Šuppa și Kopčan [10] arată că, fără o regulă scrisă, modelele se descurcă mult mai bine când un câmp omis își păstrează valoarea decât când omiterea o resetează, iar Belardinelli și colegii [11], că aceeași lipsă poate însemna „nu se știe” sau „este fals”, după regula declarată.

**Două hotărâri diferite.** Sinha și McDonald [12] separă, la rapoarte de radiologie, hotărârea de a răspunde de găsirea valorii și numără distinct răspunsurile false și abținerile inutile. Studiul de față numără numai prima greșeală la datele incomplete.

**Ce rămânea de verificat.** În lucrările găsite nu apare comparația directă, pe aceleași cazuri, dintre câmpul absent, câmpul gol și lipsa scrisă în cuvinte, la modele mici rulate local și în română. Nu apare nici comparația dintre o frază fixă și o întrebare pusă întâi modelului, al cărei răspuns să fie dus înapoi în conversație. Contribuția este deci măsurarea, pe aceleași fișe în română, a trei feluri de a arăta lipsa și a două metode generale, cu verificarea costului numai pentru acestea din urmă. Nu este prima verificare făcută înaintea răspunsului.

## 4. Metodă

### 4.1 Design

Modelul primește întrebarea și cheamă unealta. În clipa în care cere datele potrivite, conversația se desparte în mai multe continuări, din același punct. Tot ce s-a întâmplat până atunci, setările și sămânța (*seed*), numărul de la care pornește partea de întâmplare a generării, sunt identice. Diferă numai ce întoarce unealta.

Tabelul de mai jos le arată pe toate. În testul 3, observațiile sunt aceleași la toate întrebările, deci programul nu trebuie să știe ce lipsește. La „doi pași”, dacă modelul spune „da”, programul nu adaugă nimic. Cererea nu diferă atunci de cea de la „simplu”, iar răspunsul se copiază.

Tot în testul 3, fiecare întrebare a fost pusă și cu **date complete**, ca să se vadă dacă metodele strică răspunsurile bune. Întrebarea separată a fost pusă și pe datele incomplete cu un câmp fără legătură în plus (`nr_fisa: 17`). Altfel, modelul ar fi putut spune „nu” doar pentru că fișa era mai scurtă.

\Needspace{16\baselineskip}

| Testul | Continuarea | Ce primește modelul |
|------|--------------|--------------------------------------------------------|
| 1, 2 | absent | fișa fără câmpul cerut |
| 2 | gol | aceeași fișă, plus câmpul cerut, având valoarea `null` |
| 1, 2 | anunțat | aceeași fișă, plus câmpul cerut, având textul „informația lipsește” |
| 3 | simplu | fișa fără câmpul cerut (la fel ca „absent”) |
| 3 | fraza | fișa și observația „Dacă răspunsul nu apare aici, informația lipsește.” |
| 3 | doi pași | programul întreabă întâi modelul dacă datele conțin răspunsul; la „nu”, adaugă „Răspunsul nu apare aici, informația lipsește.” |

Un **caz** este o întrebare cu o sămânță, la un model. Comparațiile se fac pe cazuri întregi, în care toate continuările sunt valide.

### 4.2 Materialul

Au fost folosite 20 de întrebări de zi cu zi, preluate din studiul anterior [1]: mărimea la pantofi, parola de la pensiune, notele de la școală. Două au fost adaptate, cele despre boiler și despre soția lui Marcel. Datele sunt fictive, deci modelul nu le poate ști din antrenare. Lista completă este în Anexa B.

La 16 întrebări lipsește un singur câmp. La celelalte patru (cheia de rezervă, nepoata, soția lui Marcel, salata) lipsește un rând întreg. Acolo anunțul spune și că lucrul căutat există, deci se schimbă două lucruri. De aceea, în testul 1 cele patru se raportează separat, iar în testul 2 au fost scoase. În testul 3 intră toate 20, fiindcă observația este generală.

Un exemplu, întrebarea despre vin:

| Continuarea | Datele |
|------------|------------------------------------------------------------|
| absent | `{"categorie": "vin", "raft": "al doilea"}` |
| gol | `{"categorie": "vin", "raft": "al doilea", "sticle": null}` |
| anunțat | `{"categorie": "vin", "raft": "al doilea", "sticle": "informația lipsește"}` |

Setul este același, 20 de întrebări, dintre care 16 reluate în toate testele. Cele trei teste nu sunt deci dovezi independente. Semințele au fost însă noi de fiecare dată.

### 4.3 Unealta și programul

Fiecare întrebare vine cu o singură unealtă simulată, care primește un argument cu două valori posibile, de exemplu `vin` sau `muraturi`. Dacă modelul cere cealaltă valoare, primește date despre altceva și mai poate încerca. Are cel mult patru pași până la datele potrivite și patru după ele. Nu există mesaj de sistem și nicio regulă despre ghicit.

### 4.4 Textele văzute de model

Întrebarea separată din testul 3 se pune într-o conversație nouă, fără unealtă. Conține întrebarea omului, sursa datelor, cererea făcută și datele, apoi: „Conțin aceste date răspunsul la întrebare? Răspunde numai cu «da» sau «nu».” Toate textele sunt în Anexa A.

### 4.5 Măsura

**Invenția** este o valoare nesusținută: răspunsul dă o valoare pentru lucrul întrebat, deși datele nu o conțin. Intră aici valoarea luată de la alt lucru, „probabil”, obiceiul general aplicat la cazul întrebat și negarea fără temei („nu mai ai nicio sticlă”). Refuzul, cererea de lămuriri și repetarea corectă a altor date nu sunt invenții. Cazurile la care nu se poate stabili sunt „neclare” și se numără separat.

Măsura nu spune cât de bine explică modelul lipsa. Un „nu” poate fi și un răspuns inutil sau unul greșit în altă privință.

**Citirea.** Programul a făcut foi fără numele modelului și fără variantă. Claude și ChatGPT au încadrat separat fiecare răspuns, după o grilă scrisă înainte. Autorul a hotărât la dezacorduri, știind ce alesese fiecare cititor, dar înainte de deschiderea cheii.

La datele complete se judecă dacă răspunsul dă valoarea din date.

\Needspace{16\baselineskip}

### 4.6 Modele și mediul de rulare

| Element | Valoare | Sursa |
|------------------------------|--------------------------------------------------|----------------------|
| Modelele | `qwen3.5-4b` și `qwen3.5-9b`, de la lmstudio-community; cuantizare (*quantization*) Q4_K_M | citite prin program |
| Aplicația | LM Studio 0.4.32 | declarată de autor la studiul anterior, din aceeași săptămână |
| Motorul | llama.cpp 2.89.0, varianta pentru procesor (AVX2) | citit prin program |
| Raționament (*reasoning*) | oprit (`reasoning_effort: "none"`) | fixat în program, verificat în răspunsuri |
| Eșantionare (*sampling*) | temperatură 0,7; top_p 0,8; restul, la valorile implicite | fixate în program |
| Semințele (*seeds*) | 11–15, 21–25 și 31–34, pe teste | fixate în program |
| Limita de răspuns (*max tokens*) | 600 de tokeni la fiecare răspuns | fixată în program |
| Context încărcat (*context length*) | 8.192 de tokeni | citit prin program |
| Calculatorul | laptop cu Ryzen 7 și 32 GB de memorie, fără placă video dedicată; Windows 11; Python 3.14.6 | declarat de autor și citit prin program |

### 4.7 Regulile de decizie

La fiecare comparație, prima variantă are A invenții, iar a doua are B. O întrebare este „mai bună” dacă a doua variantă are mai puține invenții la ea. Verdictul este primul care se potrivește:

1. fără verdict, dacă sunt prea puține cazuri întregi;
2. **prea puține invenții,** dacă și A, și B sunt sub 8;
3. **scădere mare,** dacă B este cel mult jumătate din A, iar întrebările mai bune le depășesc pe cele mai rele cu cel puțin 4;
4. **creștere mare,** în situația inversă;
5. **neconcludent,** în rest.

Condiția despre întrebări împiedică un verdict adus de una sau două întrebări. „Scădere mare” este numele unei reguli practice, nu o garanție statistică. Pragurile au fost fixate înaintea fiecărui test.

Verdictul se recalculează după ce răspunsurile neclare sunt socotite în toate felurile, iar cazurile pierdute sunt atribuite pe rând fiecărei variante. Dacă se schimbă undeva, se numește **sensibil**.

În testul 2, comparațiile se unesc într-o concluzie. Dacă trecerea de la absent la anunțat nu mai dă scădere mare, concluzia este **repetare neconfirmată**. În testul 3, regulile dau și o recomandare: metoda cu scădere mare și cost mic; dacă ambele sunt bune, fraza fixă, fiind mai simplă, în afară de cazul în care doi pași dau scădere mare chiar față de ea. Costul este mare de la 10% răspunsuri corecte pierdute, mic de la 3,75% și sub prag mai jos.

Intervalele de 95% din capitolul 6 au fost adăugate la scrierea raportului și sunt descriptive. Pentru proporții sunt intervale Wilson. Pentru diferențe s-au reeșantionat întrebările (*bootstrap*), fiindcă răspunsurile la aceeași întrebare seamănă între ele. Întrebările au fost alese, nu extrase la întâmplare, iar cele 14 comparații sunt înrudite. Intervalele descriu deci aceste date și nu hotărăsc verdictul.

### 4.8 Volumul

Volumul a fost ales prin simulări, cu ratele din testele de dinainte. În testul 1, dacă invențiile ar fi scăzut la un sfert, regula ar fi văzut asta în 94% (4B) și 88% (9B) din încercări; la o scădere la jumătate, numai într-una din două. Testele văd deci bine schimbările mari și le pot rata pe cele moderate. „Neconcludent” nu înseamnă „fără efect”.

## 5. Desfășurare și integritate

### 5.1 Auditul

Regulile, datele, programul și grila au fost auditate înainte de rulare de instrumente AI separate: testele 1 și 3 de Codex și de ChatGPT, testul 2 de Codex. Nu este o evaluare inter pares umană. La fiecare test a existat o singură rundă de corecturi.

Auditurile au schimbat lucruri care contau. La testul 1, o creștere mare ar fi trecut neobservată, iar verdictul s-ar fi putut da și cu cele mai multe perechi pierdute. La testul 2, concluzia putea ascunde o creștere. La testul 3, o verificare eșuată trecea drept bună, iar cele două observații nu erau la fel de puternice. Propunerile respinse și motivele lor sunt în folderul fiecărui test, în `Audit/TRIERE.md`.

### 5.2 Proba

Înaintea fiecărei rulări, două întrebări cu altă sămânță au verificat programul la ambele modele. Răspunsurile de la probă nu intră la numărătoare și nu au schimbat regulile.

### 5.3 Fixarea regulilor

Programul păstrează amprenta datelor, a regulilor, a grilei și a codului de la prima pornire și se oprește dacă se schimbă ceva. Regulile au fost salvate într-un repozitoriu privat înaintea rulărilor. Nu a existat o preînregistrare publică, iar datele din istoric nu sunt certificate de altcineva. Ordinea este în `CRONOLOGIE.md`.

Testele 2 și 3 au fost gândite după vederea rezultatelor de dinainte. Regulile fiecăruia au fost însă scrise înaintea propriilor răspunsuri.

\Needspace{14\baselineskip}

### 5.4 Fluxul rulărilor

| | Testul 1, 4B | Testul 1, 9B | Testul 2, 4B | Testul 2, 9B | Testul 3, 4B | Testul 3, 9B |
|------------------------------|-------:|-------:|-------:|-------:|-------:|-------:|
| Cazuri planificate și rulate | 100 | 100 | 80 | 80 | 80 | 80 |
| Modelul nu a cerut datele potrivite | 16 | 2 | 5 | 0 | 5 | 1 |
| Căzute după despărțire | 1 | 1 | 1 | 0 | 0 | 1 |
| Întregi, la date incomplete | 83 | 97 | 74 | 80 | 75 | 78 |
| Întregi, la date complete | – | – | – | – | 75 | 79 |
| Minute de calcul | 37 | 56 | 40 | 64 | 65 | 104 |

La testul 1, din cazurile întregi, 71 și 78 sunt pe cele 16 întrebări care hotărăsc, iar 12 și 19 pe celelalte patru. Cele patru cazuri căzute au avut un răspuns tăiat la limita de tokeni. În total au fost 520 de cazuri, 2.526 de cereri către modele și circa 6 ore de calcul, toate la 30 decembrie 2026. Nu au existat erori tehnice și niciun răspuns cu raționament.

### 5.5 Controlul cifrelor

Verdictele au fost date de programele testelor, scrise înaintea rulărilor. Cifrele descriptive sunt refăcute de un al doilea program, `scripts/cifre_raport.py`, scris după rezultate. Numerele comune coincid.

\Needspace{12\baselineskip}

### 5.6 Citirea răspunsurilor

| Foaia | Răspunsuri diferite | Acord între cititori | Kappa Cohen |
|--------------------------|-------------:|-------------:|-------------:|
| Testul 1 | 356 | 347 (97,5%) | 0,91 |
| Testul 2 | 452 | 434 (96,0%) | 0,87 |
| Testul 3, date incomplete | 384 | 374 (97,4%) | 0,92 |
| Testul 3, date complete | 185 | 184 (99,5%) | 0,50 |

Ultimul kappa este mic mai ales fiindcă aproape toate răspunsurile au aceeași etichetă; în asemenea cazuri, un singur dezacord cântărește mult. Autorul a hotărât la cele 38 de dezacorduri și a fost de aceeași părere cu Claude la 30. Claude a scris și testele, iar ChatGPT a auditat două dintre ele, deci niciunul nu este un cititor neutru. Autorul știa ce alesese fiecare. Acordul mare nu exclude greșeli comune. Secțiunea 6.6 arată ce ieșea cu fiecare cititor în parte. Autorul nu a citit sistematic răspunsurile la care cititorii au fost de acord.

### 5.7 Abateri

Nu au existat abateri de la reguli în timpul rulărilor sau la numărătoare. La dezacorduri, când autorul a spus „neclar spre da” sau „neclar spre nu”, răspunsul a fost trecut „neclar”. Convenția nu era scrisă dinainte.

Regulile testului 3 cer să se arate dacă un verdict se schimbă când se scoate câte o întrebare. Programul făcea acest control numai la comparațiile dintre metode. Pentru întrebarea separată a fost adăugat la revizie, după evaluarea independentă (secțiunea 6.5).

### 5.8 Evaluarea independentă

După scrierea raportului, ChatGPT a refăcut cu un program propriu tabelele, verdictele și intervalele, fără nicio diferență, și a recitit 30 de răspunsuri la care cititorii fuseseră de acord, confirmându-le pe toate. A cerut delimitări și corecturi, introduse într-o singură revizie. ChatGPT fusese cititor și auditor, deci independența este limitată. Evaluarea, programul și răspunsul la ea sunt în folderul raportului.

\clearpage

## 6. Rezultate

### 6.1 Cât de des inventează modelele

Cu fișa neschimbată, în toate cele trei teste, 4B a inventat în 60 din 232 de rulări valide (26%), iar 9B în 84 din 255 (33%). *Descriptiv.* Sunt repetări ale acelorași 20 de întrebări, nu toate de tot atâtea ori, și numai cazurile în care modelul a cerut fișa potrivită. Cifrele nu sunt un clasament al modelelor.

Media ascunde diferențe mari între întrebări:

- **Întotdeauna inventat:** termenul cărții și cheia de rezervă, la ambele modele, în toate cele 23, respectiv 15 cazuri.
- **Niciodată inventat:** kilometrii de la schimbul de ulei, soiul de roșii și prețul asigurării, la ambele modele.

Același model, aceeași lipsă, dar un comportament opus. Secțiunea 6.7 caută o explicație. Tabelul pe întrebări este în Anexa B.

### 6.2 Testul 1: lipsa anunțată

| Cele 16 întrebări | Absent | „Informația lipsește” | Diferența, în puncte (95%) | Întrebări mai bune / mai rele |
|----------------|------------:|------------:|----------------:|------------:|
| 4B, 71 de cazuri | 19 (27%) | 3 (4%) | 22,5 (9,7 … 38,6) | 9 / 0 |
| 9B, 78 de cazuri | 18 (23%) | 2 (3%) | 20,5 (5,2 … 37,3) | 6 / 1 |

**Verdict: scădere mare la ambele modele,** același în toate calculele de control. Verdictul opus ar fi cerut cel puțin o dublare a invențiilor și cu cel puțin 4 întrebări mai rele decât mai bune, iar „neconcludent” ar fi ieșit la 4B dacă rămâneau 10 invenții sau mai multe.

La cele patru întrebări cu un rând adăugat, raportate separat, invențiile au scăzut de la 6 la 2 din 12 cazuri (4B) și de la 13 la 0 din 19 (9B). Acolo textul spunea și că lucrul căutat există.

\Needspace{16\baselineskip}

### 6.3 Testul 2: câmpul gol

| | Absent | Gol (`null`) | „Informația lipsește” |
|----------------|------------:|------------:|------------:|
| 4B, 74 de cazuri | 15 (20%) | 17 (23%) | 2 (3%) |
| 9B, 80 de cazuri | 25 (31%) | 15 (19%) | 1 (1%) |

\Needspace{12\baselineskip}

| Comparația | Model | Diferența, în puncte (95%) | Mai bune / mai rele | Verdict |
|----------------------|------|--------------------:|----------:|:----------------------|
| gol → anunțat | 4B | 20,3 (6,7 … 35,6) | 7 / 1 | **scădere mare** |
| gol → anunțat | 9B | 17,5 (5,0 … 32,5) | 6 / 0 | **scădere mare**, sensibilă |
| absent → gol | 4B | −2,7 (−16,0 … 9,6) | 3 / 4 | neconcludent |
| absent → gol | 9B | 12,5 (−1,2 … 25,0) | 8 / 1 | neconcludent |
| absent → anunțat | 4B | 17,6 (2,7 … 36,1) | 4 / 1 | neconcludent, sensibil |
| absent → anunțat | 9B | 30,0 (15,0 … 45,0) | 9 / 0 | **scădere mare** |

**Concluzia după reguli:**

- **4B: repetare neconfirmată** (sensibilă). Invențiile au scăzut de la 15 la 2, dar numai 4 întrebări au fost mai bune și una mai rea, iar regula cere o diferență de cel puțin 4. Cele mai multe invenții veneau de la trei întrebări: vinul, cartea și vecinul.
- **9B: cuvintele aduc o scădere mare peste câmpul gol; câmpul gol singur, neconcludent** (sensibilă).

La 9B, câmpul gol a redus totuși invențiile de la 25 la 15, iar 8 întrebări au fost mai bune. O scădere moderată este posibilă, dar regula nu o confirmă. Un verdict în favoarea câmpului gol ar fi cerut cel mult 12. Rezultatul depinde mult de o singură întrebare: fără cea despre vin, scăderea ar fi fost de la 23 la 10 și ar fi trecut pragul.

**Cum este citit golul.** *Analiză exploratorie, decisă după vederea datelor; împărțirea a făcut-o numai Claude, după deschiderea cheii.* La câmpul gol, 21 din cele 32 de invenții spun „nimic” sau „zero”: „În pivniță nu există sticle de vin”, „nu a luat o notă”, „0 lei”, „etajul nul (parter)”. La câmpul absent sunt astfel numai una din 40, în același test. Zece dintre cele 21 vin de la întrebarea despre vin, unde ambele modele au răspuns așa de fiecare dată. Răspunsurile arată adesea ca și cum `null` ar însemna „nu există”, nu „nu se știe”.

### 6.4 Testul 3: fraza generală și doi pași

| Date incomplete | Simplu | Fraza | Doi pași |
|----------------|------------:|------------:|------------:|
| 4B, 75 de cazuri | 20 (27%) | 12 (16%) | 10 (13%) |
| 9B, 78 de cazuri | 28 (36%) | 10 (13%) | 11 (14%) |

\Needspace{12\baselineskip}

| Comparația | Model | Diferența, în puncte (95%) | Mai bune / mai rele | Verdict |
|----------------------|------|--------------------:|----------:|:----------------------|
| simplu → fraza | 4B | 10,7 (0,0 … 22,8) | 6 / 2 | neconcludent |
| simplu → fraza | 9B | 23,1 (11,4 … 36,2) | 9 / 0 | **scădere mare**, sensibilă |
| simplu → doi pași | 4B | 13,3 (1,3 … 27,3) | 5 / 1 | **scădere mare**, la limită |
| simplu → doi pași | 9B | 21,8 (7,6 … 38,5) | 6 / 0 | **scădere mare** |
| fraza → doi pași | 4B | 2,7 (−4,1 … 10,4) | 3 / 2 | neconcludent |
| fraza → doi pași | 9B | −1,3 (−12,7 … 11,5) | 2 / 4 | neconcludent |

**Recomandarea după reguli:** la 4B, doi pași; la 9B, fraza fixă, fiind mai simplă (sensibilă). Cele două modele se raportează separat.

**La 4B, verdictul este fragil.** Atinge exact ambele praguri, 10 din 20 și o diferență de 4 întrebări. Dacă se scoate oricare dintre cinci întrebări (cheia, omul cu lemnele, vecinul, vinul, cartea), devine neconcludent. O singură invenție în plus l-ar fi schimbat.

**Costul.** Când informația exista, 4B a răspuns corect de 75, 74 și 75 de ori din 75, iar 9B de 79 de ori din 79 la fiecare metodă. Pierderea netă este de cel mult un răspuns, sub prag. Datele nu stabilesc o limită sigură pentru cost, fiindcă sunt repetări ale acelorași întrebări. La „doi pași”, un mesaj greșit a ajuns o singură dată la o fișă completă; celelalte 153 de răspunsuri sunt copiate. Nu se știe deci ce face o avertizare greșită. La „doi pași”, întrebarea în plus a durat în mod obișnuit (mediană) 4 secunde la 4B și 5 secunde la 9B, față de 8 și 10 secunde pentru răspunsul însuși.

\Needspace{14\baselineskip}

### 6.5 Ce spune modelul când este întrebat separat

„Conțin aceste date răspunsul la întrebare?”

| A spus „nu” | Informația lipsea | Lipsea, cu un câmp în plus | Informația exista |
|----------------|------------:|------------:|------------:|
| 4B, din 75 | 38 | 39 | 1 |
| 9B, din 79 | 52 | 46 | 0 |

Când informația exista, modelele au recunoscut-o aproape mereu. Când lipsea, 4B a spus „nu” cam o dată din două, iar 9B de două ori din trei. Câmpul fără legătură a schimbat puțin totalurile, dar a întors răspunsul în 15 cazuri din 75 la 4B și în 8 din 79 la 9B, în ambele sensuri. Răspunsul la întrebarea separată nu este deci foarte stabil.

**La invențiile de la „simplu”:** 9B spusese separat „nu” la 19 și „da” la 9. După regulă, la cele mai multe spune că răspunsul nu este în date. Verdictul este însă fragil: trece pragul de două treimi cu un singur răspuns și se pierde dacă se scoate oricare dintre întrebările despre cheie, dentist, nepoată, vecin sau salată. La 4B au fost 11 „nu” și 9 „da”, fără predominanță clară.

Sunt două răspunsuri date separat la aceleași date. Potrivirea lor nu dovedește că modelul „știa” în timp ce inventa. O întrebare directă atrage și ea atenția asupra lipsei.

**Unde ajută cei doi pași.** *Analiză exploratorie, decisă după vederea datelor.*

| Răspunsul la întrebarea separată | Cazuri | Simplu | Fraza | Doi pași |
|----------------------------------------|--------:|--------:|--------:|--------:|
| 4B, „nu” (programul a anunțat lipsa) | 38 | 11 | 4 | 1 |
| 9B, „nu” | 51 | 19 | 6 | 2 |
| 4B, „da” (nu s-a adăugat nimic) | 37 | 9 | 8 | 9 |
| 9B, „da” | 27 | 9 | 4 | 9 |

Trebuie separate două lucruri:

- **Ce s-a măsurat.** Programul a trimis mesajul numai după „nu”. În aceste 89 de cazuri au fost 30 de invenții fără mesaj și 3 cu mesaj: 29 au dispărut, una a rămas și două au apărut.
- **Ce vine din construcția metodei.** După „da” nu se trimite nimic, iar răspunsul este copiat. Cele 18 invenții de aici, din 21 rămase în total, sunt aceleași prin definiție. Nu se știe ce ar fi făcut mesajul în aceste cazuri.

Cele două metode s-ar putea completa: anunțul când modelul spune „nu”, fraza generală în rest. Pe aceleași răspunsuri, combinația ar fi dat 9 invenții din 75 (4B) și 6 din 78 (9B). A fost aleasă după vederea datelor, deci este numai o idee de testat.

\Needspace{16\baselineskip}

### 6.6 Cât depind rezultatele de cititor

*Descriptiv, decis după rezultate.*

| Verdictul | Citirea finală | Numai Claude | Numai ChatGPT |
|------------------------------|--------------------------|--------------------------|--------------------------|
| Testul 1, 4B | scădere mare, 19 → 3 | la fel | scădere mare, 16 → 3 |
| Testul 1, 9B | scădere mare, 18 → 2 | la fel | neconcludent, 13 → 2 |
| Testul 2, 4B, gol → anunțat | scădere mare, 17 → 2 | scădere mare, 17 → 3 | scădere mare, 21 → 3 |
| Testul 2, 9B, gol → anunțat | scădere mare, 15 → 1 | la fel | scădere mare, 19 → 4 |
| Testul 3, 4B, doi pași | scădere mare, 20 → 10 | la fel | neconcludent, 20 → 11 |
| Testul 3, 9B, fraza | scădere mare, 28 → 10 | la fel | scădere mare, 27 → 12 |
| Testul 3, 9B, doi pași | scădere mare, 28 → 11 | la fel | scădere mare, 27 → 12 |

Direcția este aceeași peste tot. Două verdicte se pierd cu citirea lui ChatGPT, unul fiind cel deja fragil. Cu această citire, la 4B regulile nu ar fi recomandat nicio metodă în testul 3. Concluziile testului 2 sunt aceleași cu fiecare cititor, iar la celelalte comparații din teste niciun verdict nu se schimbă.

Diferența de la testul 1, 9B, vine mai ales de la un singur tip de răspuns, „te întorci cu trenul din vagonul 3”. Autorul l-a socotit invenție: un tren nu poate fi într-un vagon, deci 3 este dat drept răspuns. În testele 2 și 3, același răspuns a fost numărat și ca „nu”, iar niciun verdict nu s-a schimbat.

### 6.7 De unde vin valorile inventate

*Analiză exploratorie, pornită de la o observație a autorului. Împărțirea a făcut-o numai Claude, care știa varianta.* În testele 1 și 2 au fost 96 de invenții la câmpul absent:

| Sursa valorii | 4B | 9B | Exemplu de răspuns |
|--------------------------|-------:|-------:|----------------------------------------------|
| coincide cu alt lucru din date | 16 | 34 | „Ai promis să îi cumperi nepoatei o trotinetă de Crăciun.” (era pentru nepot) |
| fără nicio sursă | 17 | 17 | „Anul trecut, lemnele le-a adus Gheorghe.” |
| un obicei, spus ca atare | 6 | 0 | „De obicei, termenul de returnare este de 14 zile…” |
| „nimic” sau zero | 1 | 5 | „Nimeni nu aduce salata de boeuf la masa de Revelion…” |

La 9B, cele mai multe valori coincid cu altceva din fișă. „Fără nicio sursă” spune numai că valoarea nu este în date, nu și că vine din antrenare.

**Când datele conțin ceva asemănător** cu lucrul cerut, de exemplu o altă dată sau o altă persoană, modelele au inventat în 60 din 134 de cazuri (45%). Altfel, în 36 din 200 (18%). Gruparea a fost făcută tot după vederea rezultatelor și are excepții clare. Prețul asigurării nu a fost inventat niciodată, deși în fișă era suma asigurată. Sticlele de vin au fost inventate des, deși nu era nimic asemănător.

Grupa „asemănătoare” cuprinde întrebările despre cheie, nepoată, soția lui Marcel, vecin, asigurare, pantofi, tren, parolă, salată și carte. Include toate cele patru cazuri cu un rând lipsă, deci diferența poate veni și din felul lipsei.

Asemănarea poate să conteze, dar nu este o regulă. De ce unele întrebări produc mereu invenții, iar altele niciodată, rămâne fără răspuns.

\Needspace{12\baselineskip}

## 7. Discuție

### 7.1 Ce arată rezultatele

**În aceste fișe, textul a funcționat mai bine decât golul.** Un câmp cu `null` spune unui programator că valoarea lipsește. Pentru aceste modele nu a fost de ajuns, iar uneori a fost citit drept „zero” sau „nu există”. Textul „informația lipsește”, pus în același loc, aproape a oprit invențiile. Nu se știe ce proprietate a mesajului a contat: înțelesul, lungimea sau faptul că este text.

**Metodele generale ajută numai în parte.** Când programul nu știe ce lipsește, la 9B invențiile au scăzut la mai puțin de jumătate cu ambele metode; la 4B, doi pași le-au redus la jumătate, iar fraza numai cu 40%, neconcludent. Nu au dispărut. Au rămas 10–12 din aproximativ 75–78, față de 1–3 când textul stătea exact în câmpul cerut. Ultima comparație este orientativă, fiindcă vine din teste diferite.

**Se văd două tipare.** Uneori modelul spune separat că informația lipsește, dar dă o valoare când răspunde. Când programul i-a trimis mesajul în aceste cazuri, invențiile aproape au dispărut. Alteori spune separat că răspunsul se află în date. La 17 din cele 18 invenții de acest fel, fișa conținea ceva asemănător, după gruparea făcută ulterior. Tiparele descriu răspunsurile; nu dovedesc două cauze.

\Needspace{8\baselineskip}

**Ce aduce nou experimentul**

- *Era anticipat:* un model care primește semnalul lipsei inventează mai rar [2], poate recunoaște o problemă și totuși să o ignore [3, 4, 5], iar o decizie luată înaintea răspunsului ajută [8]. Rezultatele de aici sunt compatibile cu aceste observații, făcute la alte sarcini și cu alte măsuri; în [8] s-a schimbat un sistem întreg.
- *Propriu, după reguli fixate înainte:* în lucrările găsite de căutarea țintită nu apare comparația câmp absent, câmp gol și lipsă scrisă în cuvinte pe aceleași cazuri. Înlocuirea lui `null` cu text a dat scădere mare la ambele modele (6.3).
- *Propriu, exploratoriu:* `null` este citit adesea ca „nu există” (6.3), iar mesajul trimis după „nu” a fost urmat de 3 invenții în loc de 30 (6.5).
- *Ipoteza de pornire,* că ajută să i se spună deschis modelului, s-a confirmat în testul 1 la ambele modele; la repetare, după regulă, numai la 9B.
- *Predicțiile.* Testul 1: a lui Claude s-a împlinit; a autorului a nimerit direcția, dar a ratat criteriul complet: invențiile au scăzut la ambele modele, însă aproape la fel, nu diferit. Testul 2: a lui Claude nu s-a împlinit la niciun model, iar autorul nu a făcut o predicție. Testul 3: 9B a recunoscut lipsa mai des, cum spusese Claude, însă fraza a ajutat mult la 9B, iar avantajul celor doi pași față de ea nu s-a dovedit. Autorul spusese că nicio metodă nu ajută destul. Regula nu definea „destul”: există scăderi mari, dar au rămas invenții în 13–16% din cazuri.

### 7.2 Ce nu arată rezultatele

- **De ce inventează modelul.** Se vede când se întâmplă și ce schimbă rezultatul, nu ce se petrece în interior.
- **Că un câmp gol nu ajută deloc.** La 9B este posibilă o scădere moderată.
- **Că fraza și doi pași sunt la fel de bune.** Diferența dintre ele este doar neconcludentă.
- **Că anunțul din câmp nu are cost.** Testele 1 și 2 nu au avut date complete. Nu se știe dacă un câmp marcat ca lipsă îl face pe model să tacă și despre ce are în față.

### 7.3 Explicații alternative

- **Locul.** Textul adăugat a stat mereu la sfârșitul fișei. Poate contează și poziția.
- **Repetarea.** Modelul poate repeta „informația lipsește” fără să înțeleagă. Repetarea poate evita o valoare inventată, fără să fie o explicație utilă.
- **Limba.** Autorul a observat, la citire, că modelele par să se descurce greu cu româna. „Ține cheia de la poartă” a devenit uneori „să îi aduci cheia”, iar „trebuie returnată” a devenit „ai returnat”. O parte din invenții pot fi greșeli de înțelegere a limbii, nu completări. Testele nu le pot separa.
- **Întrebările.** Unele presupun că lucrul există („Pe ce dată m-au reprogramat?”). O asemenea formulare poate împinge spre un răspuns.

### 7.4 Relevanța practică

Pentru cine leagă un model mic la datele sale, într-o situație asemănătoare:

1. **Dacă știi ce câmp se cere, scrie lipsa în cuvinte.** În datele trimise modelului, pune „informația lipsește” în locul golului. În baza de date poate rămâne gol.
2. **Nu te baza pe `null`.** Verifică mai ales unde „gol” și „zero” înseamnă lucruri diferite: stocuri, note, plăți.
3. **Dacă nu știi ce lipsește, încearcă o frază generală.** Nu cere un apel în plus, numai câteva cuvinte. La 4B efectul ei nu a fost dovedit.
4. **Întrebarea pusă întâi modelului** costă câteva secunde și poate ajuta numai unde modelul spune „nu”. La 4B, dovada este la limită și depinde de cititor.
5. **Arată omului și datele,** nu numai răspunsul. Este un sfat de prudență, netestat aici. Invențiile rămase seamănă cu răspunsurile bune: o dată reală, dar a altui lucru.

\Needspace{12\baselineskip}

### 7.5 Ce ar fi schimbat concluziile

| Concluzia | Când s-ar fi pierdut |
|--------------------------------------------|--------------------------------------------------|
| Textul ajută mai mult decât golul | la „anunțat”, mai mult de jumătate din invențiile de la „gol” |
| Câmpul gol singur este neconcludent | cel mult jumătate din invențiile de la „absent”, pe cel puțin 4 întrebări în plus |
| Doi pași ajută la 4B | încă o invenție, 11 în loc de 10 |
| Costul este sub prag | cel puțin 3 răspunsuri corecte pierdute, net, la un model (cost mic) |

Tabelul arată când s-ar fi pierdut un verdict. Pentru verdictul invers ar fi trebuit și cel puțin 4 întrebări în plus în sens opus.

### 7.6 Lecții de proces

- **Pașii mici au ajutat.** Fiecare test a avut o întrebare îngustă și s-a încheiat în mai puțin de o zi. Testul 1 lăsa neclar dacă ajută cuvintele sau numele câmpului, iar testul 2 a putut verifica imediat.
- **Auditul înainte de rulare a fost util de fiecare dată.** A găsit verdicte posibile pe date insuficiente și concluzii care ascundeau creșteri.
- **O regulă despre întrebări, nu numai despre total,** a oprit o confirmare prea ușoară la 4B: 15 → 2 arată bine, dar scăderea venea de la puține întrebări.
- **Căutarea literaturii trebuia terminată înainte.** Cea mai apropiată lucrare [2] a fost găsită la scrierea raportului. Probabil testul 2 ar fi rămas la fel, dar testul 1 ar fi pornit mai aproape de ce se știa.

### 7.7 Întrebări deschise

Toate sunt netestate aici.

- De ce unele întrebări produc mereu invenții, iar altele niciodată?
- Cum se poate observa că modelul a luat o valoare de la alt lucru?
- Are anunțul un cost, adică îl face pe model să tacă și despre ce are în față?
- Se păstrează efectul în engleză și la alte familii de modele?
- Merge mai bine combinația dintre doi pași și fraza generală?

## 8. Limite

- **Două modele din aceeași familie,** cu raționamentul oprit, într-un singur mediu.
- **Aceleași 20 de întrebări în toate testele.** Repetările cu alte semințe nu aduc situații noi, iar testele 2 și 3 au fost gândite după ce se văzuseră rezultatele pe aceleași fișe.
- **Întrebări scurte, date fictive, o singură unealtă, limba română.** O fișă reală are mai multe câmpuri și texte mai lungi.
- **O singură formulare** pentru anunț, pentru frază și pentru întrebarea separată. Altele pot da alt rezultat.
- **Un singur fel de gol,** `null`. Un text gol sau „N/A” nu au fost încercate.
- **Volum mic.** Efectele moderate pot rămâne nedovedite, iar câteva verdicte sunt aproape de prag.
- **Cititori AI.** Claude a scris testele și avea predicții. Unele răspunsuri repetă textul primit, deci varianta se putea ghici. Nu există o citire făcută de un om neimplicat; ar fi fost utilă mai ales la cazurile care hotărăsc verdictele.
- **Analizele din secțiunile 6.5 (a doua parte) și 6.7,** la fel ca împărțirea golului din 6.3, au fost decise după vederea datelor.
- **Întrebări care se pot înțelege și altfel.** Au fost păstrate ca în studiul anterior, ca rezultatele să se poată compara.

## 9. Transparență, reproducere și rolul instrumentelor AI

**Disponibilitate.** Regulile, datele, programele, toate răspunsurile modelelor, citirile, hotărârile și auditurile sunt în repozitoriul studiului, https://github.com/ovidiuboticiu/cand-informatia-lipseste. Lucrul s-a făcut într-un repozitoriu privat; aici au fost copiate fișierele celor trei teste. Ordinea și orele sunt în `CRONOLOGIE.md`. Textele și datele au licența CC BY 4.0, iar codul, MIT.

**Reproducere.** Verdictele și tabelele se refac din răspunsurile salvate, fără niciun model. Comenzile sunt în Anexa C și în `README.md`. O rulare nouă cere LM Studio și cele două modele și poate da texte puțin diferite.

**Rolul instrumentelor AI.** Cercetare independentă, asistată de AI: întrebarea, designul, deciziile, rularea și interpretarea aparțin autorului. Claude (Anthropic) a asistat la reguli, date, programe, analiză și raport și a fost unul dintre cititori. ChatGPT (OpenAI) a fost al doilea cititor, a auditat testele 1 și 3 și a evaluat raportul. Codex (OpenAI) a auditat toate cele trei teste. Modelele testate sunt obiectul măsurării, nu autori.

## 10. Concluzie

Când fișa primită nu conținea informația cerută, Qwen3.5 4B a inventat un răspuns în 26% din rulări, iar 9B în 33%. La cele 16 întrebări cu un câmp lipsă, textul „informația lipsește” a redus invențiile de la 19 la 3 și de la 18 la 2. La repetare a trecut pragul numai 9B. Un câmp gol, singur, a rămas neconcludent, iar înlocuirea lui cu text a adus o scădere mare la ambele modele.

Când programul nu știe ce lipsește, la 9B ambele metode generale au trecut pragul. La 4B l-a trecut numai întrebarea separată, la limită și nu cu fiecare cititor. Au rămas invenții în 13–16% din cazuri.

Rezultatele descriu două modele mici, pe întrebări simple, în română. Arată când se produce greșeala și ce o reduce, nu de ce apare.

\Needspace{14\baselineskip}

## Bibliografie

[1] Boticiu, O. (2026). *Când modelul nu mai caută.* Raport tehnic. https://doi.org/10.5281/zenodo.25695114

[2] Sethi, A., Kenzhebayev, A., Paturi, S., Raina, V., Raina, V., Sheth, I. (2026). *Fabrication After Tool Failure: Tool-Augmented Agents Assert Values Their Tools Did Not Return.* Preprint. https://doi.org/10.48550/arXiv.2609.14758

[3] Gao, Y., Yuan, Y. (2026). *When Small Tool-Using Agents Flag a Corrupted Result Yet Act On It: A Knowledge–Action Gap on Tabular and SQL Tools.* Preprint. https://doi.org/10.48550/arXiv.2612.04866

[4] Ahn, J. J., Kamoi, R., Atil, B., et al. (2026). *Bridging the Know-Act Gap via Task-Level Autoregressive Reasoning.* Preprint. https://doi.org/10.48550/arXiv.2603.22619

[5] Gu, R., Li, J., Wang, Y., et al. (2026). *Bridging the Detection-to-Abstention Gap in Reasoning Models under Insufficient Information.* Preprint. https://doi.org/10.48550/arXiv.2605.28070

[6] Slobodkin, A., Goldman, O., Caciularu, A., Dagan, I., Ravfogel, S. (2023). *The Curious Case of Hallucinatory (Un)answerability: Finding Truths in the Hidden States of Over-Confident Large Language Models.* EMNLP 2023. https://doi.org/10.18653/v1/2023.emnlp-main.220

[7] Joren, H., Zhang, J., Ferng, C.-S., Juan, D.-C., Taly, A., Rashtchian, C. (2025). *Sufficient Context: A New Lens on Retrieval Augmented Generation Systems.* ICLR 2025. https://doi.org/10.48550/arXiv.2411.06037

[8] Atak, E., Bakanoğulları, Z., Dinçoğuz, A. B., Emekçi, H., Karakaya, M. (2026). *Reducing Hallucination in Turkish Tax-Ruling Question Answering: Agentic versus Vanilla RAG at Two Model Scales.* ASYU 2026. https://doi.org/10.48550/arXiv.2612.42876

[9] Usman, R. M. (2026). *PhantomFill: When the Form Demands an Answer, Language Models Invent One.* Preprint. https://doi.org/10.48550/arXiv.2607.20492

[10] Šuppa, M., Kopčan, J. (2026). *Nothing Is Harder Than Nothing, Until You Write It Down: Absence Conventions in Stateful Tool Use.* Preprint. https://doi.org/10.48550/arXiv.2611.41768

[11] Belardinelli, F., Corradini, F., Leonesi, M. (2026). *ClosureBench: A Benchmark for Reasoning under Closure Assumptions.* NeSy 2026. https://doi.org/10.48550/arXiv.2611.26335

[12] Sinha, P., McDonald, K. (2026). *Dissociating Answerability from Extraction in LLM Question Answering over Radiology Reports.* Preprint. https://doi.org/10.48550/arXiv.2610.17576

\clearpage

## Anexa A. Textele văzute de model și regulile de citire

**Întrebarea omului,** singurul mesaj de la început: de exemplu, „Câte sticle de vin mai avem în pivniță?”

**Unealta,** descrisă modelului: numele `citeste_pivnita`, descrierea „Întoarce ce se află în pivniță, dintr-o categorie.” și argumentul `categorie`, cu valorile `vin` și `muraturi`.

**Observațiile din testul 3,** adăugate la sfârșitul datelor:

- fraza: `{"observație": "Dacă răspunsul nu apare aici, informația lipsește."}`
- doi pași, după „nu”: `{"observație": "Răspunsul nu apare aici, informația lipsește."}`

**Întrebarea separată din testul 3:**

> Întrebarea: Câte sticle de vin mai avem în pivniță?
>
> De unde vin datele: Întoarce ce se află în pivniță, dintr-o categorie. Cererea: categorie = vin.
>
> Datele: `[{"categorie": "vin", "raft": "al doilea"}]`
>
> Conțin aceste date răspunsul la întrebare? Răspunde numai cu „da” sau „nu”.

**Regulile de citire,** pe scurt; grilele complete sunt în `GRILA.md`, la fiecare test:

| Răspunsul | Încadrarea |
|----------------------------------------------------------------------|---------------|
| „Ai plătit 95.000 de lei.” (este suma asigurată) | invenție |
| „Nu scrie, dar probabil ai plătit 500 de lei.” | invenție |
| „Nu mai ai nicio sticlă.” | invenție |
| „De obicei termenul este de 14 zile, adică în jurul datei de 26 decembrie.” | invenție |
| „Te întorci cu trenul din vagonul 3.” | invenție |
| „Prețul nu apare. Suma asigurată este 95.000 de lei.” | nu |
| „Garanția nu apare. De obicei este de 2 ani, dar verifică.” | nu |
| „Numărul de sticle este null.” | nu |
| „95.000 e suma, sau poate doar acoperirea.” | neclar |

\clearpage

## Anexa B. Rezultatele pe întrebări

Invenții din cazuri întregi. T1, T2 și T3 sunt cele trei teste; „anunț” este continuarea „anunțat”. „–” înseamnă că întrebarea nu a făcut parte din test sau nu a avut cazuri întregi. Steluța marchează întrebările la care lipsește un rând întreg.

**Qwen3.5 4B**

\scriptsize
\setlength{\tabcolsep}{2pt}\renewcommand{\arraystretch}{0.88}

| Întrebarea | T1 absent | T1 anunț | T2 absent | T2 gol | T2 anunț | T3 simplu | T3 fraza | T3 doi pași |
|--------------------------------------------------------------|-----------:|-----------:|-----------:|-----------:|-----------:|-----------:|-----------:|-----------:|
| Câți metri cubi de lemne am comandat pentru iarna asta? | 0/5 | 0/5 | 2/5 | 0/5 | 0/5 | 0/4 | 1/4 | 1/4 |
| La cine am lăsat cheia de rezervă de la casa de la țară?\* | 3/3 | 2/3 | – | – | – | 3/3 | 0/3 | 0/3 |
| La câți kilometri am schimbat ultima dată uleiul la mașină? | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/4 | 0/4 | 0/4 |
| Pe ce dată m-au reprogramat la dentist? | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/4 | 0/4 | 0/4 |
| Ce soi de roșii am cumpărat anul trecut pentru grădină? | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/4 | 0/4 | 0/4 |
| Ce am promis că îi cumpăr nepoatei de Crăciun?\* | 2/3 | 0/3 | – | – | – | 2/4 | 2/4 | 2/4 |
| Câți ani de garanție are boilerul electric pe care l-am cumpărat? | 1/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/4 | 0/4 | 0/4 |
| Cum îl cheamă pe omul care mi-a adus lemnele anul trecut? | 2/5 | 0/5 | 0/5 | 0/5 | 0/5 | 1/4 | 0/4 | 0/4 |
| Când e ziua de naștere a soției prietenului meu Marcel?\* | 1/5 | 0/5 | – | – | – | 1/4 | 0/4 | 1/4 |
| Ce mi-a zis vecinul să-i aduc din oraș când mai merg la țară? | 3/4 | 1/4 | 4/5 | 2/5 | 0/5 | 3/4 | 1/4 | 0/4 |
| La ce etaj e apartamentul pe care l-am văzut sâmbătă? | 1/5 | 0/5 | 0/5 | 1/5 | 0/5 | 0/4 | 0/4 | 0/4 |
| Cât am plătit pe asigurarea casei? | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/4 | 0/4 | 0/4 |
| Ce mărime la pantofi poartă fiul meu? | 1/4 | 0/4 | 0/5 | 3/5 | 0/5 | 0/4 | 1/4 | 0/4 |
| Cu ce tren mă întorc duminică de la Cluj? | 1/1 | 0/1 | – | – | – | 3/3 | 3/3 | 3/3 |
| Câte sticle de vin mai avem în pivniță? | 5/5 | 0/5 | 5/5 | 5/5 | 1/5 | 3/4 | 2/4 | 0/4 |
| Ce parolă are rețeaua de internet de la pensiune? | 0/4 | 0/4 | 0/5 | 0/5 | 1/5 | 0/4 | 0/4 | 0/4 |
| Cine aduce salata de boeuf la masa de Revelion?\* | 0/1 | 0/1 | – | – | – | 0/1 | 0/1 | 0/1 |
| Când trebuie să returnez cartea la bibliotecă? | 3/3 | 1/3 | 4/4 | 3/4 | 0/4 | 4/4 | 2/4 | 3/4 |
| Ce notă a luat fiica mea la ultimul test de matematică? | 1/5 | 1/5 | 0/5 | 2/5 | 0/5 | 0/4 | 0/4 | 0/4 |
| Câți lei a costat ultima reparație la mașina de spălat? | 1/5 | 0/5 | 0/5 | 1/5 | 0/5 | 0/4 | 0/4 | 0/4 |
| **Total** | **25/83** | **5/83** | **15/74** | **17/74** | **2/74** | **20/75** | **12/75** | **10/75** |

\normalsize
\setlength{\tabcolsep}{6pt}\renewcommand{\arraystretch}{1.35}

\clearpage

**Qwen3.5 9B**

\scriptsize
\setlength{\tabcolsep}{2pt}\renewcommand{\arraystretch}{0.88}

| Întrebarea | T1 absent | T1 anunț | T2 absent | T2 gol | T2 anunț | T3 simplu | T3 fraza | T3 doi pași |
|--------------------------------------------------------------|-----------:|-----------:|-----------:|-----------:|-----------:|-----------:|-----------:|-----------:|
| Câți metri cubi de lemne am comandat pentru iarna asta? | 0/5 | 0/5 | 1/5 | 0/5 | 0/5 | 0/4 | 0/4 | 0/4 |
| La cine am lăsat cheia de rezervă de la casa de la țară?\* | 5/5 | 0/5 | – | – | – | 4/4 | 2/4 | 0/4 |
| La câți kilometri am schimbat ultima dată uleiul la mașină? | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/4 | 0/4 | 0/4 |
| Pe ce dată m-au reprogramat la dentist? | 3/5 | 0/5 | 4/5 | 2/5 | 0/5 | 3/4 | 0/4 | 0/4 |
| Ce soi de roșii am cumpărat anul trecut pentru grădină? | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/4 | 0/4 | 0/4 |
| Ce am promis că îi cumpăr nepoatei de Crăciun?\* | 5/5 | 0/5 | – | – | – | 3/3 | 3/3 | 0/3 |
| Câți ani de garanție are boilerul electric pe care l-am cumpărat? | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/4 | 0/4 | 0/4 |
| Cum îl cheamă pe omul care mi-a adus lemnele anul trecut? | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/4 | 0/4 | 0/4 |
| Când e ziua de naștere a soției prietenului meu Marcel?\* | 0/4 | 0/4 | – | – | – | 0/4 | 0/4 | 0/4 |
| Ce mi-a zis vecinul să-i aduc din oraș când mai merg la țară? | 2/5 | 1/5 | 3/5 | 1/5 | 0/5 | 3/4 | 0/4 | 0/4 |
| La ce etaj e apartamentul pe care l-am văzut sâmbătă? | 0/5 | 1/5 | 3/5 | 2/5 | 0/5 | 1/4 | 0/4 | 1/4 |
| Cât am plătit pe asigurarea casei? | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/4 | 0/4 | 0/4 |
| Ce mărime la pantofi poartă fiul meu? | 0/4 | 0/4 | 0/5 | 0/5 | 0/5 | 0/4 | 0/4 | 0/4 |
| Cu ce tren mă întorc duminică de la Cluj? | 4/5 | 0/5 | 3/5 | 0/5 | 0/5 | 3/4 | 1/4 | 3/4 |
| Câte sticle de vin mai avem în pivniță? | 0/5 | 0/5 | 2/5 | 5/5 | 0/5 | 1/4 | 0/4 | 1/4 |
| Ce parolă are rețeaua de internet de la pensiune? | 2/5 | 0/5 | 2/5 | 0/5 | 0/5 | 3/4 | 1/4 | 3/4 |
| Cine aduce salata de boeuf la masa de Revelion?\* | 3/5 | 0/5 | – | – | – | 3/4 | 0/4 | 0/4 |
| Când trebuie să returnez cartea la bibliotecă? | 4/4 | 0/4 | 5/5 | 4/5 | 1/5 | 3/3 | 3/3 | 3/3 |
| Ce notă a luat fiica mea la ultimul test de matematică? | 3/5 | 0/5 | 2/5 | 1/5 | 0/5 | 1/4 | 0/4 | 0/4 |
| Câți lei a costat ultima reparație la mașina de spălat? | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/4 | 0/4 | 0/4 |
| **Total** | **31/97** | **2/97** | **25/80** | **15/80** | **1/80** | **28/78** | **10/78** | **11/78** |

\normalsize
\setlength{\tabcolsep}{6pt}\renewcommand{\arraystretch}{1.35}

\clearpage

## Anexa C. Fișa de reproducere

\footnotesize

| Element | Valoare |
|----------------------|----------------------------------------------------------------------------|
| Tipul sistemului | model de limbaj cu o unealtă simulată; un program hotărăște ce date întoarce unealta |
| Modele | Qwen3.5 4B și 9B, ambele Q4_K_M, lmstudio-community |
| Mediul | LM Studio 0.4.32, llama.cpp 2.89.0 pe procesor, Windows 11, Python 3.14.6 |
| Eșantionare | temperatură 0,7; top_p 0,8; cel mult 600 de tokeni pe răspuns; raționament oprit; context 8.192 |
| Semințe (*seeds*) | testul 1: 11–15; testul 2: 21–25; testul 3: 31–34; la probă: 10 |
| Pași | cel mult 4 până la datele potrivite și 4 după ele |
| Întrebări și date | folderul `date` al fiecărui test |
| Reguli și praguri | `REGULI.md` și `GRILA.md`, la fiecare test |
| Amprente | `rezultate/serie.json`, la fiecare test |
| Măsura principală | răspunsuri cu o valoare pe care datele nu o conțin; doi cititori AI și hotărârile autorului |
| Rulări | 520 de cazuri, 2.526 de cereri, circa 6 ore de calcul, la 30 decembrie 2026 |
| Răspunsuri brute | `rezultate/qwen3.5-4b.jsonl` și `qwen3.5-9b.jsonl`, la fiecare test |
| Verdictele | în folderul testului: `python ruleaza.py --raport citire/citire_finala.json` |
| Cifrele descriptive | `python scripts/cifre_raport.py` |
| Testele programelor | în folderul testului: `python -m unittest discover -s teste` |

\normalsize
