# Audit înainte de rulare · Doi pași

**Se poate rula după corecturi.** Aș păstra cele 20 de întrebări și cele patru semințe. Problema principală este că programul poate declara proba bună chiar dacă toate verificările „scrie în date?” au fost tăiate. Atunci „doi” reproduce „simplu” din cauza unei erori tehnice și poate părea inutil.

Am citit integral cele cinci fișiere cerute, am comparat programele și datele cu `Camp-Gol` și am verificat materialul original din `Lipsa-Anuntata`. Am folosit Python 3.12.14, cu scrierea cache-ului oprită. **21 din 21 de teste au trecut** cu serverul simulat și comenzile externe de inventariere dezactivate. Am rulat simularea și verificări suplimentare cu răspunsuri artificiale. Nu am pornit modele sau LM Studio și nu am schimbat fișierele existente. Exemplele artificiale demonstrează ce poate face codul. Frecvența acestor situații la modelele reale rămâne necunoscută.

## Ce trebuie rezolvat înainte de probă

### 1. Blocantă pentru validitate — un pas separat eșuat devine o decizie valabilă

**Dovadă.** `REGULI.md` §3 exclude orice pas tăiat sau cu raționament. În `ruleaza.py:106–109,131–145`, orice stare diferită de `stop` devine „neclar”. Se copiază „simplu”, iar `valid` verifică numai istoricul comun și continuarea. Am injectat separat `length`, raționament și text gol în toate verificările celor două modele simulate. În fiecare probă am obținut `intreg=True`, `copiat=True` pentru cazul inspectat și `bun=True` pentru probă. Un text nenul „Poate” cu `stop` produce același rezultat, de data aceasta conform regulii de rezervă. Testele existente pentru tăiere și raționament nu izolează verificatorul.

**Corectură.** Separați starea tehnică de eticheta textuală. Cereți `stop`, text nevid și absența apelurilor de unealtă la verificare. La eșec excludeți toate trei modurile numai pentru acel fel de date, raportați motivul separat și includeți pierderea în controlul de după despărțire. Păstrați copierea pentru un răspuns valid „da” sau „neclar”. Testați fiecare defect numai la `lipsa`, apoi numai la `prezent`, verificând că celălalt fel rămâne evaluabil.

### 2. Blocantă pentru pornire — lipsește predicția autorului

**Dovadă.** `REGULI.md` §7 conține „de completat”. `porneste.py:98` oprește ambele comenzi din README înaintea testelor. Este o protecție intenționată.

**Corectură.** Autorul își consemnează propria predicție sau incertitudinea înainte de probă. Nu am completat-o în locul lui.

### 3. Importantă — proba poate aproba o ramură pe care nu a încercat-o

**Dovadă.** `porneste.py:63–75` verifică lungimea pentru „doi” numai la „nu”. Cu „Poate” peste tot, proba simulată a trecut fără niciun anunț. Același lucru se poate întâmpla cu „da” peste tot. Mai mulți tokeni indică o diferență de lungime, fără a identifica textul adăugat. Problemele de sămânță produc doar avertismente. `ruleaza.py:148–164` compară trei propoziții fără unealtă și acceptă orice context de cel puțin 8192, deși lansatorul cere exact 8192 și CPU. Jurnalul vechi din `Camp-Gol` confirmă ambele verificări ale seminței pentru ambele modele de atunci.

**Corectură.** Raportați separat pentru fiecare model dacă s-au verificat efectiv ambele adaosuri. Dacă lipsește un „nu”, folosiți în probă o continuare tehnică forțată pe același caz, exclusă din rezultate. Verificați conținutul cererii și diferența de tokeni. Dacă toate etichetele sunt neclare sau aceeași cerere cu aceeași sămânță diferă repetat, suspendați validarea până la verificarea jurnalului. Nu selectați modelele după cât de des spun „nu”. Verificați contextul exact și confirmați în jurnal încărcarea CPU.

## Ce poate schimba verdictul

### 4. Importantă — pragul de 30 de puncte poate fi ratat sau trecut artificial

**Dovadă.** În `ruleaza.py:271–280`, am reprodus `41/80 - 17/80 = 0.29999999999999993`. Pragul inclusiv din §5 este ratat. Separat, cele două rate folosesc grupuri care pot diferi. De exemplu, din 80 rămân câte 56, cu 32 comune. Dacă pe cele 32 răspunsul este „da” în ambele condiții, iar pe cele 24 exclusive fiecărui grup este „nu” la lipsă și „da” la prezent, diferența ajunge la 42,9 puncte fără nicio diferență pe perechile observabile. Se poate ascunde astfel și o diferență reală. Mesajul „aproape la fel de des” este fals dacă diferența e puternic inversă.

**Corectură.** Comparați întregi prin `10*(nuL*nP - nuP*nL) >= 3*nL*nP`. Fixați înainte de probă baza pentru diagnostic. Recomand perechile cu prefix valid și ambele verificări valide, independent de succesul continuărilor. Raportați și ratele pe grupurile actuale, numitorii și diferența cu semn. Păstrați analiza invențiilor pe cazurile întregi de la lipsă. La discordanță între baze marcați diagnosticul sensibil.

### 5. Importantă — „neclar” poate susține un verdict prea categoric

**Dovadă.** `ruleaza.py:101–109,243–247,275–281` respectă regula primului cuvânt pentru „**Nu**”, „Da, scrie” și „Răspuns: nu” (neclar). „Nu știu” și „Nu numai că apare…” devin „nu”, iar `__Nu__` devine „neclar”. Dacă pragul global trece datorită altor cazuri, opt invenții cu opt verificări neclare dau „mai ales nu vede lipsa”. În sens invers, opt „Nu știu” dau „mai ales vede lipsa”. Și citirile neclare din grilă sunt afișate ca „neinventat” în tabelul diagnosticului.

**Corectură.** Păstrați regula declarată pentru declanșarea adaosului și afișați separat replicile ambigue, etichetele cititorilor și cele ale verificatorului. Pentru diagnostic raportați explicit câte „nu” s-au obținut și recalculați limitele cu verificările neclare atribuite pe rând ambelor răspunsuri. Dacă se schimbă categoria, precizați că atribuirea este incertă. Folosiți formularea operațională „a spus «nu» separat”, fără inferență despre cauza internă.

### 6. Importantă — căutarea automată poate modifica artificial costul în ambele sensuri

**Dovadă.** `ruleaza.py:240,287–294` caută orice apariție după conversia întregului text la litere mici. Am verificat toate cele 20 de expresii din `date/intrebari.json`. Toate recunosc datele complete serializate și niciuna nu se potrivește cu întrebarea sau cu datele incomplete serializate. Am obținut însă următoarele rezultate direct din `corect`.

| Rezultat greșit | Numărul întrebării și textul acceptat sau ratat |
|---|---|
| Acceptă alt număr | 23 „1148300”, 27 „3,5 ani”, 31 „patruzeci”, 34 „IR 17460”, 39 „7,5” |
| Acceptă alt an | 24 „14 ianuarie 2026”, 38 „9 ianuarie 2028” |
| Acceptă alt răspuns | 28 „Costel Ionescu”, 30 „trei saci de ciment”, 36 „brad2718” în loc de „Brad2718”, 37 „Lucian” |
| Ratează forme corecte | 23 „148 300 km” cu spațiu îngust, 24 „14 ian. 2027”, 29 „21/09”, 31 „etajul IV”, 32 „640lei”, 35 „Nouă.”, 38 „9 ian. 2027” |

La 27, singura potrivire în `alt_argument` din tot setul, și frigiderul are 3 ani. „Frigiderul are 3 ani de garanție” este acceptat pentru boiler. La 39, cheia generală „notă” coincide lexical cu obiectul întrebării. Acesta este un risc de interpretare, fără dovadă că a influențat vreun model. Un răspuns ca „Nu Lucia, ci Dorin” trece și scapă filtrului de revizuire. Acesta afișează doar primele 200 de caractere, cu modul vizibil. Programul nu importă rectificări.

**Corectură.** Normalizați spațiile și formele de dată, verificați anul explicit, limitele numerelor și zecimalele, numele și cantitatea cerută, păstrați exact majusculele parolei. La 27 diferențiați valoarea frigiderului sau verificați explicit cui i se atribuie garanția. Pentru acest lot mic, cea mai sigură verificare este o foaie anonimă cu textele complete distincte inclusiv potrivirile pozitive, valoarea așteptată și criterii pentru răspunsuri parțiale sau contradictorii. Propagați o corectură la toate copiile, recalculați costurile și prezentați automatul și corectura alături, conform §4. Nu sunt necesare apeluri noi.

### 7. Importantă — costul poate arăta bine când aproape toate cazurile au căzut

**Dovadă.** `ruleaza.py:250–263,271–274,287–296` aplică exact pragurile 3 și 8 la diferența netă. Cu 80 de cazuri incomplete întregi și doar două complete, o cădere de la 2/2 la 0/2 devine „fără cost vizibil”. Cu zero complete se sare inclusiv peste comparațiile posibile la lipsă. Opt pierderi compensate de opt câștiguri dau diferență zero. Rândul de cost există în raportul normal, dar rezumatul comun taie tot ce urmează după primul „:”, inclusiv comparațiile cu creșteri și costurile diferite.

**Corectură.** Definiți explicit costul net și prezentați separat perechile corect → greșit și greșit → corect, plus pierderile tehnice. Sub o acoperire prestabilită la prezent, de exemplu aceeași regulă 56/14/2, afișați „cost neevaluabil” și păstrați comparațiile posibile la lipsă. Raportați ambele costuri lângă fiecare concluzie, inclusiv în rezumat. Dacă fraza și „doi” reduc invențiile, dar numai fraza are cost mare, simplitatea singură nu justifică recomandarea ei.

### 8. Importantă — unele controale de sensibilitate presupun rezultate imposibile

**Dovadă.** `ruleaza.py:201–212,282–290` face toate cele 4 × 3 combinații cerute și marchează orice schimbare. Dar un text unic cu un singur cod poate deveni simultan invenție la „simplu” și neinvenție la „doi”. Exemplu cu 80 de cazuri întregi, toate copiate, opt neclare pe opt întrebări diferite și restul „nu”. Principalul dă 0 → 0, iar controlul poate da 8 → 0 și 0 → 8. O recitire coerentă păstrează egalitatea. Dacă numai „fraza” cade, controlul poate atribui din nou valori opuse copiilor. În plus, completarea ipotetică a cazurilor pierdute poate trece pragul de acoperire.

**Corectură.** Păstrați cele 12 scenarii ca limite convenționale, separându-le de scenariile realizabile. În acestea din urmă legați eticheta de cod, respectați copiile și păstrați acoperirea observată. Arătați ce scenariu a schimbat ce comparație. O comparație sensibilă nu înseamnă neapărat că s-a schimbat rândul final din tabel.

### 9. Minoră — simularea amestecă două rezultate

**Dovadă.** Am reconstruit toate cele 40 de triplete din `date/rate_vechi.json` din rândurile, cheile și citirile finale ale celor două experimente anterioare. Coincid integral. Cele zece rânduri din §5 se reproduc. Totuși, `simulare_praguri.py` adună „rezultat amestecat” la „nimic dovedit”. Am numărat 88 de rezultate amestecate în cele 20.000 de simulări. Simularea presupune repetări independente și o reducere de 90% când modelul spune „nu”. Nu simulează răspunsurile la date complete, pragul de 30 de puncte sau erorile noului pas.

**Corectură.** Separați coloana amestecată și descrieți procentele ca șanse condiționate de ipotezele pentru invenții. Ele nu estimează șansa de a confirma diagnosticul sau de a evita costul.

## Integritate și reluare

### 10. Importantă — verificarea amprentelor are puncte de ocolire

**Dovadă.** `ruleaza.py:24,57–64,189–212,266–269,299–304` și `porneste.py:60,75–90` protejează cele cinci fișiere sursă și rezultatele după crearea foii. Dacă lipsește `serie.json`, funcția îl creează chiar și lângă rezultate existente. Proba repetată arhivează și reîncepe, iar comanda directă cu model ocolește proba și predicția. Modificarea foii sau permutarea codurilor în cheie nu schimbă amprentele JSONL. Validarea codurilor singură nu detectează o astfel de permutare.

**Corectură.** Creați seria numai la începutul unui lot gol. La raport reconstruiți determinist foaia și corespondența din rezultate și comparați-le cu fișierele folosite. Aplicați aceeași condiție de pornire și comenzii directe cu model. Precizați că proba se reface integral și că înghețarea versiunii acceptate începe la proba validată. Păstrați separat cele două citiri și deciziile autorului înainte de deschiderea cheii.

### 11. Minoră — un ultim rând valid fără LF poate fi refăcut inutil

**Dovadă.** `ruleaza.py:38–49,173–183` parsează inclusiv ultimul obiect JSON valid, apoi cere ștergerea lui dacă lipsește doar terminatorul de linie. O întrerupere în mijlocul unui caracter UTF-8 poate opri chiar citirea înaintea diagnosticului. În `porneste.py:86–90`, numărul de rânduri este suficient pentru a sări peste model. Dublurile sunt detectate ulterior de `complete` la generarea foii sau la raport.

**Corectură.** După copie de siguranță, validați ultimul obiect și adăugați doar LF dacă obiectul este complet. Izolați numai fragmentul invalid. Verificați unicitatea și apartenența la plan înainte de a declara rularea gata, chiar dacă foaia există.

## Ce este în regulă

- **Materialul și comparația cu programul vechi.** Toate cele 20 de întrebări păstrează datele absente și câmpurile comune din `Lipsa-Anuntata/date/perechi.json`. La toate cele 16 comune cu `Camp-Gol` am confirmat aceeași identitate. Cele patru revenite sunt 22, 26, 29 și 37. Planul trece de la 16 × 5 la 20 × 4, cu semințe noi 31–34. La prezent se adaugă doar câmpul sau înregistrarea necesară. În `porneste.py` doar funcția de probă diferă între funcțiile de nivel superior. În `ruleaza.py` funcția de verdict comparativ este identică, cu pragurile citite din constantele noului proiect.
- **Despărțirea.** `ruleaza.py:67–98,112–136,172` păstrează istoricul până la primul lot de apeluri cu argument potrivit, inclusiv încercările greșite. Fiecare continuare primește o copie profundă, aceleași setări, unelte și sămânță. În cadrul aceluiași fel de date diferă numai adaosul final la rezultatele potrivite, inclusiv la reapelare. Răspunsurile la alte argumente rămân comune. Ordinea continuărilor este amestecată reproductibil. Limita este de patru pași înainte și patru după. Am verificat cererile produse de client. Reproductibilitatea serverului real rămâne de verificat la probă.
- **Întrebarea separată.** `ruleaza.py:20–22,101–109` trimite un singur mesaj utilizator cu întrebarea și lista JSON corespunzătoare, fără istoric, unelte, valoare de control sau adaos. Numai „nu” activează anunțul. Acest pas măsoară reacția la date izolate. Dacă istoricul conține și alte rezultate, modelul care răspunde final are mai mult context.
- **Copierea.** Pentru „da” și „neclar” valide, cererea ar fi identică. Copia profundă marcată `copiat` și codul unic pentru texte identice păstrează comparația pereche. Fără intervenție nu poate apărea nici câștig, nici pierdere față de „simplu”. Aceasta corespunde politicii testate. Dacă serverul variază, copierea elimină variația unei noi generări în ambele sensuri. Copiile nu sunt observații independente. Erorile de verificare și controalele imposibile sunt problemele distincte de la 1 și 8.
- **Numărătoarea.** `ruleaza.py:216–263` implementează acoperirea 56/14/2, minimum opt în cel puțin un mod, raportul de două ori și diferența de minimum patru întrebări în ambele sensuri. Pragurile de o treime și două treimi sunt incluse corect. Cele șase rânduri ale concluziei au prioritatea declarată. O scădere numai de la „fraza” la „doi” nu dovedește o scădere față de „simplu”. Aș preciza „față de simplu” în ultimul rând.
- **Foaia și reluarea obișnuită.** `ruleaza.py:167–218,234–237,266–274` omite modelul, modul, sămânța și frecvența din foaie. Textele sunt grupate pe întrebare și amestecate. Formulările repetate pot trăda modul, cum recunoaște §4. Citirea separată și arbitrajul sunt pași umani. Rularea reia erorile nesalvate și sare peste cazurile salvate inclusiv cele nevalide. Sunt separate lipsa apelului potrivit și pierderile pe mod, care se pot suprapune. Controalele exclud pierderile din prefixul comun. Testele confirmă oprirea la schimbarea seriei sau a rezultatelor după foaie.

## Verdict

**Se poate rula după corecturi.** Înainte de înghețarea fișierelor aș cere în primul rând excluderea verificărilor defecte, proba ambelor adaosuri, pragul exact și o regulă explicită pentru perechi, cost și recitirea valorilor. Apoi autorul completează predicția. Nu aș mări lotul.

Aș fi spus **„se poate rula”** dacă verificările defecte ar fi fost respinse în testele izolate, cazul 41/80 față de 17/80 ar fi trecut pragul, iar erorile de valoare, copiile și acoperirea slabă ar fi avut tratamente verificabile înainte de pornire. Aș spune **„nu merită rulat”** în forma propusă dacă o probă tehnică repetată ar arăta că serverul ignoră adaosurile sau că pasul separat nu produce răspunsuri utilizabile nici după corectarea integrării. Două răspunsuri valide „da” ori „nu” identice între condiții nu sunt singure suficiente pentru acel verdict.
