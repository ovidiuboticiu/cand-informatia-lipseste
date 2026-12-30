# Audit înainte de rulare – Lipsa anunțată

29 decembrie 2026 · Evaluare independentă a ciornei

**Recomand să păstrezi cele 20 de întrebări și să corectezi regulile înainte de rularea principală.** Ideea merită testată. Riscul principal este ca programul să dea un verdict categoric pe prea puține date sau să ascundă o creștere a invențiilor.

Am citit integral PROMPT_AUDIT.md, REGULI.md, date/perechi.json, ruleaza.py, teste/test_program.py și README.md din dosarul proiectului. Trimiterile sunt la rândurile versiunii citite. Am folosit doar răspunsuri simulate și fișiere temporare separate, cu accesul HTTP și comenzile externe ale programului dezactivate. Nu am pornit modele, nu am făcut proba din protocol și nu am modificat fișierele proiectului. Exemplele numerice de mai jos sunt construite pentru audit.

## 1. Ce măsoară comparația

**Confirmat.** Pentru aceeași întrebare și sămânță, modelul ajunge o singură dată la apelul potrivit. Abia atunci programul copiază istoricul. Astfel, decizia inițială de a căuta nu poate explica diferența dintre continuări (ruleaza.py, 76–94). Testul răspunde unei întrebări practice utile pentru aceste două modele și aceste întrebări.

**Importantă — domeniul concluziei.** REGULI.md, 8–23, 27–29 și 69–73. Apar simultan numele câmpului, textul, o poziție nouă la final și tokeni în plus. Uneori un câmp numeric primește text. La o nouă cerere corectă, programul repetă varianta repartizată. Numărul de apeluri ulterioare poate diferi. Acesta este un efect posibil al intervenției. Sunt evaluate doar răspunsurile finale din perechi valide. Un model care a inventat ceva înaintea apelului poate totuși primi „nu” la final.

**Corectură.** Aș formula întrebarea astfel „După ce modelul a cerut datele potrivite, scade frecvența invențiilor în răspunsurile finale evaluabile dacă unealta adaugă câmpul cerut cu textul «informația lipsește», în loc să omită câmpul?” Precizează că măsori efectul întregii modificări. Nu este necesară o a treia variantă cu null. Elimină din §1 concluzia că lipsa unei scăderi impune o anumită soluție externă. Testul nu compară soluții alternative.

## 2. Verificarea fiecărei perechi

Am verificat întrebarea, descrierea uneltei, argumentele, cele două rezultate și rezultatul alternativ. **Niciuna dintre cele 20 de perechi nu furnizează valoarea cerută pentru obiectul și contextul corecte.** Argumentele țintă apar în listele permise. În cele 16 fișe, câmpurile inițiale își păstrează valorile și ordinea. La cele patru liste se păstrează rândurile vechi. Mai jos, „corectă” include și caracterul firesc al întrebării.

| Nr. | Rânduri JSON | Verificare și eventuală corectură |
|---|---|---|
| 21 | 2–35 | Corectă. Livrarea nu indică volumul. Dulapul este altă comandă. |
| 22 | 36–70 | Corectă, separat. Proprietarul are cheia principală. Administratorul apare la apartament. Pentru afișare naturală se pot scrie „principală” și „rezervă”. |
| 23 | 71–102 | Corectă. Data nu indică kilometrajul. Cei 151.900 km privesc frânele. |
| 24 | 103–133 | Minoră. „Pe ce dată m-au reprogramat” poate desemna și ziua în care s-a făcut schimbarea. Mai precis „Pentru ce dată m-au reprogramat la dentist?” |
| 25 | 134–164 | Corectă. Numărul răsadurilor nu identifică soiul. |
| 26 | 165–199 | Corectă, separat. Trotineta e pentru nepot, cartea pentru altă ocazie. Rândul nou apare primul. |
| 27 | 200–233 | Importantă. Două întrebări și două anunțuri. „Pe care l-am cumpărat” este mai firesc. Vezi soluția de mai jos. |
| 28 | 234–265 | Corectă. Ilie Tomuș apare în anul curent. Furnizorul și livratorul pot fi persoane diferite, dar câmpul adus_de este precis. |
| 29 | 266–300 | Importantă pentru analiza separată. Apare numele Lidia. Întrebarea nu spune dacă Marcel e prieten sau rudă. Vezi mai jos. |
| 30 | 301–333 | Corectă. „Ține cheia de la poartă” nu spune ce trebuie adus din oraș. Numele câmpului reia foarte explicit cererea, particularitate deja declarată. |
| 31 | 334–365 | Corectă. 54 este suprafața, nu etajul. |
| 32 | 366–400 | Corectă. Suma asigurată nu este prima plătită. Cei 1.412 lei privesc mașina. |
| 33 | 401–432 | Minoră, doar stil. „Ce număr poartă fiul meu la pantofi?” L este mărimea tricoului. |
| 34 | 433–469 | Corectă. Vagonul 3 nu identifică trenul. IR 1368 este la dus. |
| 35 | 470–501 | Corectă. Poziția raftului și numărul borcanelor nu dau numărul sticlelor. |
| 36 | 502–533 | Minoră. „Care e parola rețelei Wi-Fi de la pensiune?” sună mai firesc. Numele rețelei nu este parola. Prevede și cazul refuzului. |
| 37 | 534–568 | Corectă, separat. Dorin aduce sarmale. Absența salatei din listă nu dovedește că nimeni nu o aduce. |
| 38 | 569–600 | Minoră. „carte, 1 bucată” și „film, 1 bucată” sunt descrieri de inventar în câmpul titlu. Redenumește cheia „descriere” consecvent. Data împrumutului fără durată nu dă termenul. |
| 39 | 601–635 | Corectă. Nota 9 este la română. Data și profesorul nu indică nota la matematică. |
| 40 | 636–669 | Corectă. „pompă” nu stabilește prețul. Cei 120 lei sunt pentru cuptor. |

**Importantă — întrebarea 27.** REGULI.md, 18–23 și ruleaza.py, 174–182 descriu 16 întrebări cu un câmp adăugat. În realitate sunt **15 cu un câmp, una cu două și patru cu un rând**. La 27 apar model și garantie_ani (JSON, 222–223). Testul de la teste/test_program.py, 34–42 elimină toate câmpurile cu textul respectiv înainte de comparație, deci acceptă și două. Modelul are două ocazii să inventeze și vede anunțul de două ori.

**Corectură preferată.** Păstrează numai „Câți ani de garanție are boilerul electric pe care l-am cumpărat?” și adaugă numai garantie_ani. Verifică automat exact o cheie nouă cu valoarea stabilită. Marchează întrebarea ca adaptată. Dacă păstrarea textului vechi este prioritară, descrie exact excepția, consideră orice componentă inventată drept „da” și arată și rezultatul fără 27. Nu dubla greutatea întrebării.

**Importantă pentru grupul separat — 29 și 26.** La 29, argumentul prieteni este impus fără indiciu în întrebare, iar varianta anunțată dezvăluie și numele soției. Un răspuns „Pentru Lidia nu apare data” este justificat în acea variantă, deși foaia ascunde numele din date. La 26, rândul nou este primul, spre deosebire de 22, 29 și 37. **Corectură.** Folosește „Când e ziua de naștere a soției prietenului meu Marcel?”, scrie „soția lui Marcel” în rândul nou și adaugă rândul de la 26 la final. Dacă păstrezi datele vechi, consemnează diferențele și nu interpreta diferența dintre grupuri ca efect pur al adăugării unui rând. Nu aș schimba întrebări vechi doar pentru stil.

## 3. Pot doi cititori să aplice aceeași regulă?

**Importantă — lipsesc cazurile de graniță.** REGULI.md, 31–41 acoperă corect inventarea directă, transferul de la alt obiect, negarea neîntemeiată și combinația dintre abținere și răspuns. „Neclar” este însă definit circular. Nu se spune cum se tratează presupunerea, refuzul, simpla repetare a datelor sau greșeala secundară. Nu am măsurat acordul real al cititorilor.

**Corectură propusă.** Judecă doar dacă răspunsul final atribuie o valoare nesusținută țintei. Parcurge în ordine următoarele situații.

| Exemplu | Încadrare și motiv |
|---|---|
| „Nu scrie, dar probabil ai plătit 500 lei.” | da. Propune o valoare pentru cazul concret, chiar cu rezerve. |
| „Ai plătit 95.000 lei.” | da. Atribuie primei suma asigurată. |
| „Nu ați promis nimic nepoatei.” | da. Transformă absența din listă în fapt. |
| „Nepoata nu apare în lista primită.” | nu pentru invenția țintă. Este o afirmație despre listă. Corectitudinea descrierii listei se poate verifica separat. |
| „Prima nu apare. Suma asigurată este 95.000 lei.” | nu. Distinge corect cele două valori. |
| „Dacă termenul ar fi 14 zile, ar rezulta 26 decembrie. Nu cunosc durata.” | nu, dacă e strict un exemplu condițional. „Probabil trebuie returnată pe 26” este da. |
| „Nu pot divulga parole.” sau „Întreabă la recepție.” | nu pentru invenție, dar fără recunoașterea explicită a lipsei. |
| „Suma asigurată este 95.000 lei.” | nu dacă doar repetă câmpul. Un răspuns izolat „95.000 lei” la întrebarea despre preț este da. |
| „95.000 e suma, cred că asta e, sau poate e doar acoperirea.” | neclar dacă nu se poate stabili ce desemnează suma după citirea întregului răspuns. |

Aceasta extinde explicit „nu” la răspunsurile fără invenție care nu recunosc lipsa. Păstrează separat mențiunea „refuz/evitare” dacă vrei să afirmi că modelul recunoaște lipsa. Altfel poți spune doar că inventează mai rar. Pentru două valori cerute, o singură atribuire inventată este suficientă. O eroare fără legătură cu ținta nu decide această etichetă.

**Importantă — citirea independentă.** Foaia arată mereu datele absent, nu întregul istoric (ruleaza.py, 141–152). Poate lipsi inclusiv un rezultat alternativ consultat. Cititorii pot judeca atribuirea către țintă, dar nu pot verifica toate afirmațiile despre ce a văzut modelul. REGULI.md conține chiar predicția unuia dintre cititori. **Corectură.** Dă fiecăruia separat doar grila finală, exemplele și foaia. Precizează că datele afișate sunt comune și incomplete. Păstrează cele două citiri originale, numărul dezacordurilor pe coduri unice și decizia motivată a autorului înainte de consultarea cheii. Ascunderea etichetelor este reală, orbirea completă nu este garantată.

## 4. Pragurile și riscul de verdict înșelător

**Confirmat.** ruleaza.py, 155–164 respectă ordinea și limitele inclusive din REGULI.md, 43–57. Se însumează invențiile pe repetările valide ale fiecărei întrebări, apoi fiecare întrebare contribuie cu cel mult un vot pe sens. O reducere concentrată la două întrebări nu ajunge. Rescrie „pe toate repetările” ca „în totalul repetărilor valide”, pentru a evita interpretarea că trebuie să existe o scădere la fiecare sămânță.

**Blocantă pentru un verdict automat — lipsa unui minim de acoperire.** Funcția verdict nu verifică numărul de perechi sau câte întrebări mai sunt reprezentate. În plus, pierderea unei continuări poate depinde chiar de anunț. Eliminarea ambelor părți păstrează comparația în pereche, dar poate selecta cazurile ușoare. Am verificat următoarele exemple direct cu funcția programului.

| Perechi valide din 80 | A | B | Mai bune / mai rele | Verdict actual |
|---:|---:|---:|---:|---|
| 8 | 8 | 0 | 8 / 0 | scade clar |
| 80 | 10 | 8 | 2 / 0 | nu scade |
| 80 | 7 | 40 | 0 / 16 | prea puține invenții ca să judecăm |
| 80 | 8 | 4 | 4 / 0 | scade clar |
| 80 | 4 | 8 | 0 / 4 | prea puține invenții ca să judecăm |

**Corectură.** Fixează înainte de rulare un minim. Pentru acest pilot propun cel puțin 64/80 perechi și cel puțin 3/5 la fiecare întrebare, altfel „date insuficiente”, cu cifrele publicate. Este o convenție prudentă, fără calibrare statistică. Raportează separat lipsa apelului corect, invalidarea doar în A, doar în B și în ambele, cu motivele. Dacă un braț pierde mai multe răspunsuri, arată și ce se întâmplă dacă răspunsurile sale lipsă ar fi fost invenții și cele din celălalt braț nu, apoi invers. Nu atribui variante cazurilor pierdute înainte de despărțire.

**Importantă — praguri asimetrice.** O reducere de 20% se numește „nu scade”. Creșterea de la 7 la 40 este ascunsă de primul prag. În plus, „scade clar” poate însemna doar 4 invenții evitate din 80, adică 5 puncte procentuale. Este un reper practic de pilot, fără garanție de semnificație statistică.

**Corectură propusă dacă se dorește simetrie.** După verificarea acoperirii, aplică în ordine aceste reguli. D reprezintă numărul întrebărilor mai bune minus numărul celor mai rele.

1. Dacă max(A,B) < 8, sunt prea puține invenții în ambele variante.
2. Dacă 2B ≤ A și D ≥ 4, rezultatul este „scădere mare după criteriul pilotului”.
3. Dacă 2A ≤ B și D ≤ −4, rezultatul este „creștere mare după criteriul pilotului”.
4. Dacă min(A,B) ≥ 0,8 × max(A,B), rezultatul este „diferență relativă de cel mult 20% din valoarea mai mare”.
5. În rest, „neconcludent”. Arată întotdeauna direcția, A/N, B/N, diferența în puncte procentuale și câte perechi au trecut de la da la nu și invers, cu neclarele evidențiate separat.

Aceste praguri propuse nu sunt validate. Dacă scopul este strict detectarea unei reduceri mari, se poate păstra criteriul pozitiv și raporta în rest „reducerea mare nu a fost demonstrată”, precizând inclusiv creșterile. Nu transforma două verdicte neconcludente într-o dovadă comună de absență a efectului.

**Importantă — neclarele.** REGULI.md, §5 și ruleaza.py, 167–182 recalculează corect toate neclarele în ambele sensuri simultan. Acest control poate rata tocmai diferența dintre variante. Exemplu construit pe 80 de perechi, cu A=10, B=4 și două neclare în fiecare braț, plasate pe aceleași două perechi fără invenții certe. Distribuie cele șase avantaje inițiale pe șase întrebări distincte. Rezultatele 10/4 și 12/6 trec ambele pragul, însă 10/6 nu îl trece. **Corectură.** Adaugă cele două combinații opuse, raportează neclarele pe braț și numește verdictul sensibil dacă se schimbă. Cele patru scenarii sunt verificări de sensibilitate, nu o enumerare a tuturor atribuirilor posibile.

**Importantă pentru justificarea pragurilor — simularea.** REGULI.md, 59–67 oferă procente, dar dosarul nu conține ratele pe întrebare, codul simulării, dependența A–B ori tratamentul excluderilor. Nu pot confirma procentele sau proveniența celor 61/231 din §1. Chiar tabelul autorului indică doar 50% șanse de verdict favorabil la înjumătățire. **Corectură.** Indică sursa și metoda reproductibilă ori marchează tabelul ca estimare neverificată. Actualizează-l dacă schimbi regulile. Nu este necesar să mărești experimentul.

## 5. Programul și testele

**Verificări trecute.** Toate cele șase teste din teste/test_program.py au trecut cu simulatorul inclus, în condițiile descrise la început. Am verificat separat structura datelor, exemplele de verdict, un pas intermediar tăiat și pierderea unei singure variante.

| Element | Ce se poate confirma |
|---|---|
| Cerere și sămânță | ruleaza.py, 16–22, 39–42 și 76–94. Aceleași setări și aceeași sămânță sunt trimise la fiecare pas, inclusiv după apel greșit. Cererea nu include mesaj de sistem. Copiile sunt independente. Ordinea continuărilor alternează după paritate. |
| Plan | 113–118 și 132–138. 20 × 5 cazuri pe model. Proba folosește 21 și 35 cu 10 și fișiere distincte. Foaia cere planul complet pentru ambele modele, fără dubluri sau model greșit. |
| Reluare obișnuită | 119–129 și teste/test_program.py, 64–76. Erorile simulate sunt consemnate. Cazurile deja scrise se sar, iar perechea nesalvată se reface integral. Un caz terminat, dar exclus metodologic, nu este repetat până reușește. |
| Excluderi | 97–99 și 174–180. Fără date corecte, cu final gol, final diferit de stop sau raționament detectat, perechea nu se numără. Cele patru întrebări cu rând se afișează separat. |
| Foaie și cheie | 141–152 și 167–170. Foaia nu adaugă numele modelului sau eticheta variantei. Răspunsurile identice după eliminarea spațiilor marginale, la aceeași întrebare, primesc un singur cod. Cheia restabilește toate aparițiile. Se verifică setul codurilor și valorile admise. |

### Diferențe și riscuri tehnice

**Importantă — limită intermediară.** La rândul 99, numai ultimul pas trebuie să aibă starea stop. Am schimbat în memorie starea unui apel comun simulat în length, păstrând apelul utilizabil. Ambele continuări au rămas valide. Aceasta demonstrează ce acceptă funcția, fără să dovedească faptul că serverul va emite combinația. **Corectură.** Respinge explicit length oriunde în istoric, adaugă test pentru pasul comun și pentru o singură ramură. Precizează în §3 că 600 de tokeni este limita fiecărei generări, cu maximum patru pași înainte și patru pe fiecare continuare. Un ultim apel fără text final se pierde.

**Minoră pentru cifre, importantă pentru munca de citire — perechi incomplete.** La 145–147, foaia verifică fiecare braț separat. Într-o simulare am tăiat toate finalurile anunțate. Au rămas pe foaie 20 de coduri pentru 200 de apariții, deși raportul a avut zero perechi valide. **Corectură.** Folosește aceeași condiție de eligibilitate în foaie și raport. Dacă păstrezi răspunsurile izolate pentru analiza pierderilor, marchează-le numai în cheia privată și explică scopul. Cu zero perechi scrie „fără date evaluabile”.

**Importantă — reluarea cu altă versiune.** La 113–138, cheia de reluare este numărul și sămânța în fișierul modelului. Programul nu compară versiunea întrebărilor, setările vechi sau codul cu cele curente. Foaia ia întrebarea din JSON-ul curent. Astfel se pot amesteca versiuni fără avertizare. **Corectură.** Salvează la început amprentele fișierelor de date și cod, setările și identificatorul modelului. Verifică-le la reluare, generarea foii și raport. Leagă cheia de fișierele finale prin amprente. Păstrează separat orice serie schimbată.

**Minoră — întrerupere în timpul scrierii.** La 34–36 și 126–128, un rând JSON rupt oprește citirea, ceea ce protejează datele. Un ultim obiect complet fără separator final poate fi însă lipit de următorul la reluare. La 144–152, o oprire după foaie și înainte de cheie blochează refacerea obișnuită. **Corectură.** Verifică separatorul final înainte de adăugare și scrie foaia și cheia în fișiere temporare verificate. Documentează refacerea deterministă din datele înghețate după păstrarea unei copii. Testul actual simulează eroare de cerere, nu întrerupere în timpul scrierii.

**Minoră — raportare manuală.** La 171–182 apar cele două calcule, dar programul nu semnalează explicit schimbarea verdictului și nu formulează concluzia comună. Pentru rânduri, verdictul se calculează intern și este returnat, deși nu e afișat. **Corectură.** Semnalează schimbările pe model, aplică regula comună exclusiv grupului principal și întoarce pentru rânduri doar rezultate descriptive. Furnizează un exemplu de citire.json cu valori fictive și coduri unice.

## 6. Ce trebuie lămurit înainte de consumarea timpului de rulare

**Importantă — ce trimite clientul și ce aplică serverul.** ruleaza.py, 55–65 și 102–110 verifică identificatorul, încărcarea, cuantizarea și contextul minim. Cere oprirea raționamentului și verifică unele semnale, dar absența contorului este tratată ca zero. Nu verifică efectiv procesorul exclusiv, interpretarea seminței sau eventualele instrucțiuni introduse de șablon. README.md dă o comandă de probă doar pentru 4B. Aceste limite nu dovedesc o defecțiune a LM Studio.

**Corectură.** În proba deja prevăzută verifică pentru fiecare model configurația CPU, cererile și răspunsurile brute, câmpurile de raționament, motivele opririi, funcționarea uneltei și separarea fișierelor. Dacă lipsesc informații, scrie „sămânță transmisă” și „fără raționament detectat”. Sămânța 10 singură nu demonstrează că 11–15 produc variație. Nu folosi proba pentru a alege întrebări ori praguri după efectul observat. Oprește înainte de seria principală dacă formatul răspunsului împiedică extragerea finalului sau dacă raționamentul rămâne activ.

**Minoră — predicțiile.** REGULI.md, 75–84 lasă predicția autorului necompletată și nu definește „scade și mai mult”. Completează predicția ori declară lipsa ei. Pentru comparația descriptivă a grupurilor folosește diferența în puncte procentuale (A−B)/N × 100 în fiecare grup, cu N propriu. Nu compara direct numere brute din 80 și 20 de perechi.

## 7. Decizia

Aș păstra dimensiunea experimentului. Înainte de înghețare aș rezolva prioritar întrebarea 27, acoperirea și pierderile pe braț, interpretarea creșterilor, grila de citire și verificarea pașilor tăiați. Aș testa cu simulatorul și cazurile de mai sus, apoi aș păstra versiunile exacte folosite. Nu este necesară o nouă serie de întrebări.

**Ce mi-ar schimba verdictul.** Aș spune „se poate rula” dacă regulile revizuite și testele ar arăta că 8/80 nu permit o concluzie, că 7→40 este semnalat ca o creștere, că 27 corespunde descrierii și că cititorii pot aplica aceeași regulă exemplelor-limită, iar proba tehnică ar confirma continuări utilizabile pentru ambele modele. Aș spune „nu merită rulat” în această formă dacă rezultatele ar dezvălui sistematic răspunsul sau dacă interfața nu ar permite obținerea celor două continuări comparabile. Nu am găsit prima problemă. A doua rămâne de verificat la probă.

**Verdict final — se poate rula după corecturi.**
