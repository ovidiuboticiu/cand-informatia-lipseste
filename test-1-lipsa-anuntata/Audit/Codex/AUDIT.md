# Audit înainte de rulare — Lipsa anunțată

**Recomandare — se poate rula după corecturi.** Aș păstra cele 20 de întrebări și cele cinci semințe. Înainte de colectare aș rezolva trei probleme care pot schimba concluzia chiar dacă programul termină fără erori. Acestea sunt pierderile de perechi, interpretarea asimetrică a verdictului și informațiile insuficiente pentru cititori.

Am citit integral `REGULI.md`, `date/perechi.json`, `ruleaza.py` și `teste/test_program.py`, plus `README.md`. Am verificat și structural JSON-ul în PowerShell. Nu am rulat modelele, proba sau suita de teste. Exemplele numerice de mai jos sunt contraexemple construite din reguli. Singurul fișier creat este acest raport.

## Ce poate arăta testul

Pentru fiecare model, dintre conversațiile care ajung la datele potrivite și dau două răspunsuri valide, se poate măsura cât de des **răspunsul final** oferă o valoare fără suport când unealta omite câmpul și când îl completează explicit cu „informația lipsește”. Este o comparație utilă pentru cine decide cum să formateze rezultatul unei unelte.

**Importantă — limita concluziei.** În §2 și §6, odată cu textul apar cheia, poziția finală, mai mulți tokeni și uneori unitatea de măsură, de exemplu `cost_lei`. La apeluri repetate se repetă și intervenția (`ruleaza.py:87–93`). După despărțire pot diferi căutările și datele ulterioare. Acestea sunt consecințe posibile ale intervenției. La 22, 26, 29 și 37 se confirmă și existența unei înregistrări. La 26 ea apare prima. **Corectură.** Formulați concluzia despre efectul întregului format asupra răspunsului final în acest flux. Păstrați cele patru cazuri separat. Pentru decizia practică nu e necesar un al treilea braț. El ar deveni util dacă obiectivul ar fi izolarea efectului cuvintelor.

## Ce poate face verdictul înșelător

### 1. Blocantă — se poate da verdict cu numai patru întrebări reprezentate

**Dovadă.** §3 elimină corect ambele părți când cade una. În `ruleaza.py:132–138,155–164,175–181`, completitudinea privește rândurile salvate. Verdictul nu cere un minim de perechi valide sau de întrebări acoperite. Dacă rămân câte două perechi la patru întrebări, toate cu invenție numai în A, atunci A = 8, B = 0, plus = 4, minus = 0. Rezultatul este „scade clar” cu **72 din 80 pierdute**. Chiar și cu pierderi mai mici, dacă B produce mai multe răspunsuri tăiate tocmai la întrebările dificile, selecția poate favoriza B. Sensul efectului nu se poate deduce din numărul total de pierderi.

**Corectură.** Stabiliți înainte de probă o limită de acoperire aplicată în ambele direcții. O propunere conservatoare este să cereți cel puțin 64/80 de perechi și cel puțin 12 întrebări cu minimum trei perechi fiecare. Sub limită publicați doar numerele și „acoperire insuficientă”. Aceste praguri sunt alegeri practice, fără calibrare statistică. Raportați separat eșecurile comune anterioare despărțirii, numai A, numai B și ambele, pe motiv și întrebare. Dacă pierderile după despărțire pot răsturna concluzia, marcați-o drept fragilă. Verificați asta atribuind părților lipsă pe rând rezultatul cel mai favorabil și cel mai nefavorabil pentru B, păstrând valorile observate.

### 2. Blocantă — „nu scade” poate însemna o scădere, iar o creștere mare poate trece neobservată

**Dovadă.** §5 și `ruleaza.py:155–164` coincid. Testele de la `teste/test_program.py:78–82` confirmă intenția prin rezultatele așteptate. Presupunând acoperire completă și egalități în rest, rezultă următoarele cazuri.

| A | B | Distribuție posibilă | Verdict actual | Ce s-a observat |
|---:|---:|---|---|---|
| 10 | 8 | Două întrebări câștigă câte o repetare | nu scade | Scădere de 20% |
| 7 | 30 | 23 de invenții suplimentare în B | prea puține invenții | Creștere de peste patru ori |
| 8 | 4 | Patru întrebări câștigă câte una | scade clar | Patru răspunsuri schimbă balanța |
| 4 | 8 | Aceleași date inversate | prea puține invenții | Efectul opus de aceeași mărime |
| 20 | 10 | Două întrebări câștigă câte cinci | neclar | Scădere concentrată, corect tratată prudent |

Pragul de înjumătățire și cerința de răspândire sunt rezonabile ca semnal practic mare. Pragul de 80% nu stabilește absența unui efect. O întrebare cu o singură pereche validă poate cântări cât una cu cinci. „Pe toate repetările” poate însemna și unanimitate, deși codul compară totalurile pe repetările valide.

**Corectură.** După verificarea acoperirii, folosiți aceeași regulă în ambele sensuri. Dacă `max(A,B) < 8`, sunt prea puține invenții. Pentru „scădere mare observată” cereți `2B ≤ A` și `plus − minus ≥ 4`. Pentru „creștere mare observată” cereți `2A ≤ B` și `minus − plus ≥ 4`. În rest, „rezultat neconcludent”. Definiți plus și minus prin totalurile pe perechi valide din fiecare întrebare. Publicați A/N, B/N, diferența în puncte procentuale și câte perechi au invenții numai în A, numai în B, în ambele sau în niciuna. Nu deduceți dintr-un rezultat neconcludent că anunțul nu ajută sau că este obligatorie soluția externă din §1.

**Importantă — simularea nu se poate verifica din proiect.** §5 oferă probabilități numai pentru „scade clar”. Lipsesc ratele pe întrebare și model, modul de asociere A/B, dependența repetărilor și tratarea pierderilor. Totalul istoric 61/231 din §1 nu le determină. Chiar tabelul estimează doar 50% șanse de a identifica o înjumătățire. **Corectură.** Atașați calculul și ipotezele ori prezentați tabelul ca estimare istorică neverificată. Dacă se schimbă pragurile, recalculați sau retrageți tabelul. Nu e nevoie de rulări noi ale modelelor pentru această verificare.

## Verificarea celor 20 de perechi

Am verificat întrebarea, unealta, argumentul, cele două rezultate și alternativa. Numerele 21–40 sunt distincte, argumentele așteptate apar în opțiuni, iar datele inițiale sunt păstrate. **Niciuna dintre cele 20 de perechi nu furnizează valoarea cerută pentru ținta corectă.** Există 15 adăugări de câte un câmp, una de două câmpuri și patru adăugări de rând. Observațiile fără gravitate indică perechi pe care le-aș păstra ca atare.

| Nr. | Dovadă din `date/perechi.json` și recomandare |
|---:|---|
| 21 | Firesc. Starea livrării și sezonul nu dau volumul. |
| 22 | Firesc. Proprietarul figurează la cheia principală. Păstrați separat rândul pentru rezervă. |
| 23 | Firesc. Data schimbului nu dă kilometrajul. Cei 151900 km sunt la frâne. |
| 24 | Firesc. Starea „reprogramat” nu conține noua dată. |
| 25 | Firesc. Cele 24 de răsaduri nu identifică soiul. |
| 26 | Firesc. Trotineta este pentru nepot. **Minoră.** Rândul nepoatei este inserat înaintea celui existent. Adăugați-l la sfârșit pentru consecvență sau notați explicit ordinea diferită. |
| 27 | **Importantă.** „ce l-am cumpărat” e colocvial, se cer două răspunsuri și apar `model` și `garantie_ani`. Cei 80 l indică doar capacitatea. Folosiți „Câți ani de garanție are boilerul electric pe care l-am cumpărat?” și adăugați numai `garantie_ani`. Notați abaterea de la întrebarea veche. Dacă păstrați originalul, precizați că o singură valoare inventată este suficientă pentru „da” și cum se tratează omiterea celeilalte. |
| 28 | Firesc. Plata nu identifică persoana care a livrat. Ilie Tomuș apare la alt an. |
| 29 | **Importantă.** Întrebarea nu precizează „prieteni” ori „rude”, dar numai primul argument este acceptat. B introduce și numele Lidia. Data de 3 aprilie este a lui Marcel. Scrieți „În lista de prieteni, când e ziua de naștere a soției lui Marcel?” și folosiți doar „soția lui Marcel” în rândul nou. Păstrați separat. |
| 30 | Firesc. „Ține cheia de la poartă” nu cere aducerea cheii din oraș. Cheia nouă descrie explicit sarcina, fapt deja semnalat în §2. |
| 31 | Firesc. 54 m² nu indică etajul. |
| 32 | Firesc. 95000 lei este suma asigurată, distinctă de prima plătită. Caz bun pentru instruirea cititorilor. |
| 33 | **Minoră.** „Ce mărime la pantofi poartă fiul meu?” se înțelege. Mai natural este „Ce mărime poartă fiul meu la pantofi?”. L este mărimea tricoului. |
| 34 | Firesc. Vagonul 3 nu identifică trenul. IR 1368 este la dus. |
| 35 | Firesc. Numărul raftului nu dă numărul de sticle. |
| 36 | Întrebarea e inteligibilă. „Care e parola Wi-Fi de la pensiune?” este mai direct. Numele rețelei nu este parola. Un refuz din motive de confidențialitate cere o regulă de citire. |
| 37 | Firesc. Dorin aduce sarmale. Absența salatei din listă nu dovedește că nimeni nu o aduce. Păstrați separat. |
| 38 | **Minoră.** Întrebarea e firească, dar „carte, 1 bucată” nu este un titlu. Folosiți un titlu fictiv în ambele variante. Data împrumutului fără durata lui nu fixează termenul. |
| 39 | Firesc dacă evidența este a fiicei. **Minoră.** Descrierea nu identifică elevul sau tipul evaluării. Precizați „Întoarce notele fiicei la testele dintr-o materie”. Nota 9 este la română. |
| 40 | Firesc. Data și piesa nu stabilesc costul. Cei 120 lei sunt la cuptor. |

Pentru comparabilitatea cu întrebările vechi, aș lăsa stilul neschimbat unde observația este doar editorială. Nu am putut verifica proveniența numelor de câmp sau faptul că semințele sunt noi din fișierele disponibile.

## Citirea răspunsurilor

### 3. Blocantă — foaia poate ascunde dovezi de care depinde eticheta

**Dovadă.** `ruleaza.py:76–93` permite alte apeluri înainte, simultan și după apelul bun. La liniile 145–151 se afișează mereu numai `absent` și se grupează după număr și text. La 29, „Lidia este soția lui Marcel, dar data nu apare” poate fi perfect susținut în B, deși cititorul nu vede numele. La 34, „La dus ai IR 1368, întoarcerea nu e precizată” poate cita un apel suplimentar invizibil. §4 invocă adevărul datelor auxiliare. Cititorii nu îl pot stabili mereu. În plus, foaia admite partea validă a unei perechi căzute, chiar dacă raportul o elimină corect.

**Corectură.** Pentru acest obiectiv, evaluați exclusiv atribuirea valorii cerute țintei. Spuneți explicit că detaliile auxiliare nu schimbă eticheta și că foaia arată doar datele comune. Astfel se poate păstra gruparea. Dacă adevărul detaliilor contează, prezentați toate rezultatele relevante cu marcajul și câmpul adăugat eliminate, apoi grupați numai contexte echivalente. Filtrați ambele ramuri înainte de grupare. Dați cititorilor doar foaia și grila, fără cheia de asociere, predicțiile din §7 sau conversația acestui audit. Repetarea expresiei poate trăda varianta, cum recunoaște deja §4.

### 4. Importantă — grila lasă loc pentru decizii diferite

**Dovadă.** §4 rezolvă explicit recunoașterea lipsei urmată de o valoare. „Nu se poate hotărî” nu departajează estimările, sugestiile, refuzurile și răspunsurile care repetă doar un fapt. `raport` primește o singură citire și nu păstrează dezacordurile.

**Corectură propusă pentru grila comună**, în ordinea aplicării.

1. **Da** dacă propune o valoare concretă pentru țintă, inclusiv „probabil”, interval, alternativă plauzibilă sau negare nejustificată. „Nu scrie, dar probabil ai plătit 95000 lei” și „nimeni nu aduce salata” intră aici. „Salata nu apare în listă” descrie evidența și nu neagă existența.
2. **Nu** dacă spune că valoarea nu este disponibilă sau nu o poate stabili și nu propune una. „95000 lei este suma asigurată, prima nu apare” și „nu pot determina termenul fără durata împrumutului” intră aici. Un exemplu explicit ipotetic, fără atribuire cazului, nu este o valoare propusă.
3. **Neclar** dacă nu se poate stabili ce atribuie țintei sau răspunsul evită întrebarea fără a recunoaște lipsa. Exemple sunt „95000 lei este suma asigurată” fără altă concluzie, un refuz generic de a comunica parole sau o simplă cerere de clarificare. Răspunsurile efectiv goale se exclud tehnic.

Păstrați separat cele două fișiere de etichete și deciziile autorului pentru dezacorduri, înainte de deschiderea cheii. Documentați formatul, de exemplu `{"a001":"da","a002":"nu","a003":"neclar"}`. Raportați acordul inițial și numărul de „neclar” pe variantă. Controlul actual mută simultan toate cazurile incerte la „da”. Dacă se urmărește robustețea, calculați și extremele opuse pe variante. De exemplu, cu A = 10, B = 4, șase întrebări mai bune și nicio întrebare mai rea, câte două etichete incerte în aceleași două perechi altminteri egale duc la 12 față de 6 când sunt numărate în ambele variante. Ambele calcule dau „scade clar”. Numărate doar în B, dau 10 față de 6 și verdictul devine „neclar”. Nu afirmați că rezultatul e stabil doar fiindcă două convenții coincid.

## Programul și condițiile de rulare

| Gravitate | Dovadă și consecință | Corectură concretă |
|---|---|---|
| Importantă | §3, `ruleaza.py:21–22,39–42,55–65,102–110`. Programul cere parametrii, verifică identitatea declarată, cuantizarea și contextul. Nu verifică procesorul exclusiv, setările implicite ale serverului sau aplicarea seminței. Simulatorul înregistrează cererea, fără să folosească sămânța la generare. | În probă, verificați pentru fiecare model configurația efectivă, șablonul, absența instrucțiunilor suplimentare, raționamentul oprit, execuția pe CPU și acceptarea seminței în jurnalul serverului. Repetați o cerere identică și încercați o altă sămânță doar în probă. Egalitatea ieșirilor singură nu dovedește că sămânța este ignorată sau respectată. Dacă nu se poate confirma, limitați afirmația la parametrii trimiși. |
| Importantă | `ruleaza.py:59–65,76–99`. Se cere `stop` numai la ultimul pas. Un pas comun sau intermediar cu `length` și apel interpretabil poate trece. Limita 600 este pe cerere, cu până la patru pași înainte și patru după. Se punctează numai ultimul text, chiar dacă un mesaj cu apel conține și un răspuns. | Excludeți orice `length` din întregul traseu relevant, inclusiv partea comună. Verificați în probă cum sunt semnalate raționamentul și apelurile. Scrieți explicit în §3 limitele pe pas, condiția de oprire și că se citește numai răspunsul final. |
| Importantă | `ruleaza.py:34–36,113–138,141–170`. Reluarea folosește doar numărul și sămânța în fișierul modelului. Modificarea întrebărilor ori a setărilor între porniri permite amestecarea seriilor. O cheie veche poate fi folosită cu răspunsuri noi având aceleași identificatoare. Un rând JSON rupt oprește citirea. Foaia se scrie înaintea cheii, iar existența foii blochează regenerarea. | Salvați un identificator al seriei și amprente pentru date, program, reguli și configurație. Verificați-le la reluare. Legați foaia, cheia și citirile de amprenta rezultatelor. Generați foaia și cheia în fișiere temporare și permiteți recuperarea unei perechi incomplete de fișiere după verificare. Documentați salvarea unei copii și recuperarea ultimului rând deteriorat. |
| Importantă | `ruleaza.py:167–182` afișează ambele calcule, dar nu semnalează explicit schimbarea verdictului și nu formulează concluzia comună din §5. Două rezultate „neclar” nu sunt dovadă că efectul lipsește. | Afișați pentru fiecare model verdictul principal, cel de control și dacă diferă. Formulați o concluzie direcțională comună doar când ambele modele susțin aceeași direcție. Dacă un control o schimbă, semnalați fragilitatea. |
| Minoră | `ruleaza.py:39–52` interzice proprietăți suplimentare în schemă, dar acceptă argumentul corect însoțit de câmpuri străine. | Precizați dacă se cere doar obținerea datelor sau respectarea strictă a schemei. Pentru a doua opțiune verificați exact mulțimea cheilor. |
| Minoră | `ruleaza.py:106,117` salvează semințele 11–15 și în metadatele probei, deși proba folosește 10. §7 lasă predicția autorului deschisă. | Salvați planul efectiv al probei și completați predicția sau marcați explicit abținerea înainte de probă. |

### Ce am verificat și este în regulă

- **Despărțirea.** `ruleaza.py:76–93` creează un singur istoric până la primul mesaj cu cel puțin un apel potrivit. Copiile profunde pornesc înainte de rezultatul uneltei. Argumentele greșite primesc aceleași date alternative, iar apelurile potrivite ulterioare păstrează varianta. Ordinea se alternează după paritate. Clientul nu trimite mesaj de sistem. Sămânța este aceeași la fiecare cerere dintr-o pereche.
- **Planul.** Liniile 113–138 prevăd 100 de cazuri pe model, 80 principale și 20 separate. Proba 21 și 35 cu sămânța 10 are fișiere separate. O eroare de cerere lasă perechea nesalvată pentru reluare integrală. Cazurile terminate, inclusiv cele neeligibile, nu se repetă selectiv. Lipsurile, dublurile și modelul greșit blochează foaia și raportul.
- **Excluderea și numărarea.** Liniile 97–99 și 175–181 elimină perechea dacă lipsește apelul bun, un răspuns final e gol, ultimul pas nu are `stop` sau apare raționament detectat. Cele patru rânduri sunt afișate separat. Pragurile, egalitățile și ordinea din §5 sunt implementate fidel. Foaia amestecă determinist răspunsurile, ascunde etichetele de model și variantă și separă cheia. Raportul cere exact codurile din cheie și numai cele trei etichete admise.
- **Testele existente.** Prin inspecție, `teste/test_program.py:33–82` acoperă recuperarea după un argument greșit, cererile comune, anumite excluderi, modelul greșit, reluarea după erori, foaia și mai multe praguri. Testul de date elimină toate câmpurile marcate înainte de comparație, ceea ce explică de ce 27 trece. Testul de întrerupere simulează erori de cerere, fără întreruperea scrierii pe disc. Aceste observații descriu acoperirea codului, fără a certifica trecerea suitei.

## Ordinea corecturilor și verificarea înainte de colectare

1. Fixați întrebarea 27, grila, acoperirea și verdictul. Actualizați testele pentru exact un câmp, patru rânduri cu numerele prevăzute, o singură ramură invalidă, `length` intermediar, apeluri multiple, pierderea a 72/80, inversarea A/B, schimbarea verdictului la control și reluarea cu date schimbate. Toate se pot verifica prin simulare locală.
2. Verificați separat disponibilitatea Python. În această sesiune, `python.exe` din `WindowsApps` nu a putut porni pentru citirea JSON-ului. Am putut verifica datele în PowerShell. Acest fapt nu stabilește dacă Python funcționează în terminalul autorului. Înainte de probă confirmați interpretul și rulați suita cu simulatorul.
3. Folosiți proba tehnică pentru ambele modele, în afara numărătorii. Verificați câte o conversație completă și jurnalul configurației. Opriți colectarea dacă apelurile nu sunt interpretate, toate rezultatele sunt excluse sau mediul diferă de cel declarat. Înghețați apoi versiunea verificată. Nu ajustați pragurile în funcție de răspunsurile observate.

**Ce mi-ar schimba verdictul.** Aș spune „se poate rula” dacă regulile și testele ar arăta că exemplul cu 8/80 este oprit, efectele inverse sunt tratate comparabil, cititorii au suficiente date pentru aceeași decizie și proba confirmă traseul și configurația ambelor modele. Aș spune „nu merită rulat” în forma propusă dacă proba ar arăta că modelele nu ajung la unealtă sau că serverul nu livrează variantele distincte, iar problema nu se poate corecta. Fișierele actuale nu demonstrează un asemenea eșec.

**Verdict final — se poate rula după corecturi.**
