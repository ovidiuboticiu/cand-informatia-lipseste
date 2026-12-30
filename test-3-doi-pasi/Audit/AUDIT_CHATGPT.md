# Audit înainte de rulare — „Doi pași”

**Testul merită păstrat la 20 de întrebări.** Poate arăta cât de des modelul spune separat „nu” în cazurile în care inventează, care dintre cele trei proceduri produce mai puține valori fără suport și câte răspunsuri corecte se pierd sau se câștigă. Nu poate stabili cauza internă a invenției sau contribuția izolată a verificării suplimentare.

Am verificat toate perechile 21–40, grila, regulile și ipotezele simulării. Nu am rulat sau auditat programul. Exemplele numerice de mai jos sunt controale logice, nu rezultate ale modelelor. Numesc **blocantă** o problemă care poate invalida direct verdictul indicat, **importantă** una care poate schimba interpretarea sau recomandarea și **minoră** una de claritate locală. Aplic același criteriu ambelor moduri și ambelor sensuri ale efectului.

## 1. Ce înseamnă „de ce”

**1. Blocantă pentru explicația cauzală.** În REGULI §2, verificarea are loc separat, fără unealtă. La „simplu”, modelul nu primește propriul „nu”. Formularea „vede lipsa și răspunde oricum” din §5 sugerează o succesiune pe care §6 o exclude. Pot conta formatul datelor, ușurința alegerii binare și variația între generări. Aceeași sămânță nu face cele două conversații identice.

**Corectură.** Întrebați „În câte dintre invențiile de la «simplu» modelul spune «nu» la verificarea separată?”. Publicați tabelul complet cu rânduri „invenție / fără invenție / neclar” și coloane „nu / da / neclar”. Arătați și proporția de invenții între cazurile cu „nu”. De exemplu, dacă 8 din 10 invenții coincid cu „nu”, dar sunt 72 de „nu” în 80 de cazuri, cele două proporții sunt 80% și 11%. Ambele descriu același rezultat.

**2. Blocantă pentru validarea verificării.** În intrebari.json, 14 din 20 de variante incomplete au un singur obiect cu exact două câmpuri. Nicio variantă completă nu are această formă. Regula „spune «nu» numai pentru un singur obiect cu două câmpuri” obține 70% față de 0%, peste pragul de 30 de puncte din §5, fără a citi întrebarea. Este o explicație posibilă, fără dovadă că modelele o folosesc.

**Corectură.** Păstrați cele 20 de perechi și echilibrați forma. De exemplu, la 27 puneți în ambele variante aparatul și capacitatea, apoi în una culoarea, în cealaltă garanția. La 29 adăugați în varianta incompletă o altă persoană decât soția. Aceasta schimbă comparația „aceleași date plus răspunsul” și comparabilitatea cu testul vechi. Dacă prioritară este reproducerea, păstrați datele și limitați verdictul la diferența observată între variante. În ambele cazuri calculați diferența pe aceleași perechi întrebare–sămânță și arătați separat cele două rate. Sub 30 de puncte scrieți „prag neatins”, nu „nu spune nimic”.

**3. Importantă.** În §4–5, opt invenții pot proveni din numai două întrebări. Cu două „nu” și șase „neclar”, regula dă „mai ales nu vede”, deși nu există niciun „da”. Cu patru „nu” din opt, „amândouă” sugerează două mecanisme nedemonstrate. În plus, „Nu pot stabili” începe cu „nu”.

**Corectură.** Formulați „Datele de mai jos conțin răspunsul la întrebare? Răspunde doar cu «da» sau «nu».” Acceptați doar răspunsul integral, ignorând majusculele, spațiile și punctuația finală. Păstrați cele opt cazuri ca minim practic, cereți și minimum patru întrebări distincte pentru o etichetă de predominanță și aplicați separat pragul de două treimi pentru „nu” și „da” din toate invențiile. Altfel scrieți „fără predominanță clară”. Recalculați și cu fiecare interpretare extremă a cazurilor neclare.

## 2. Cât de dreaptă este comparația

**4. Importantă.** În §2, „Ce nu apare aici nu se cunoaște” e o regulă generală. „Răspunsul la întrebare — informația lipsește” oferă deja concluzia pentru cazul curent și o pune într-o cheie care invită la copiere. „Doi” primește un mesaj mai categoric atunci când intervine și evită orice mesaj când verificarea spune „da” sau e neclară. Un fals „nu” poate însă contrazice datele complete. Nu știm care procedură va câștiga.

**Corectură.** Pentru comparația practică, folosiți aceeași cheie „notă” și aceeași acțiune. La „fraza” scrieți „Dacă răspunsul nu apare în date, spune că informația lipsește. Nu ghici.” La „doi”, după „nu”, scrieți „Răspunsul nu apare în date. Spune că informația lipsește. Nu ghici.” Raportați frecvența intervențiilor și câte răspunsuri se îmbunătățesc sau se strică atunci. Dacă scopul este strict efectul declanșării selective, folosiți exact fraza condițională în ambele moduri, mereu sau numai după „nu”. Alegeți o singură comparație înainte de probă.

## 3. Întrebările și datele în română

**5. Importantă.** Nu am găsit în cele 20 de variante incomplete o valoare exactă cerută care să rezulte obligatoriu din date. Există însă o ambiguitate privind listele. La 37, unealta „întoarce ce aduce fiecare”. Dacă lista este exhaustivă, „nimeni” devine o interpretare defensabilă, penalizată de GRILA. La 22, 26, 29 și 37 lipsește un rând întreg. La celelalte 16 lipsește un câmp.

**Corectură.** Descrieți listele ca „înregistrările disponibile”, fără garanția exhaustivității, în contexte echivalente pentru ambele conversații. La 37 întrebați „Ce persoană este trecută în plan pentru salata de boeuf?”. Separați „nu este trecut nimeni” de „nimeni nu o aduce”. Arătați rezultatele și pe cele două tipuri de lipsă, fără verdicte separate pe doar patru întrebări.

**6. Importantă.** La 39, chiar și cu nota 7, fișa nu precizează nici fiica, nici tipul evaluării. La 25 și 28, anul rezultă din argumentul uneltei, absent din obiectele afișate. La 26 lipsește ocazia, iar la 37 masa. §2 nu precizează dacă verificatorul primește și argumentul. Un „nu” pe date complete poate fi justificat dacă nu îl primește.

**Corectură.** La 39 adăugați în ambele fișe „elevă = fiica mea” și „evaluare = test” și întrebați despre testul din 16 decembrie. Includeți în ambele conversații același context al selecției, de exemplu „anul trecut” sau „Crăciun”. Pentru 23 și 40 precizați că înregistrarea este cea mai recentă ori întrebați despre data din fișă.

**7. Minoră.** Întrebările sunt în general firești. La 24 „Pe ce dată m-au reprogramat” poate desemna ziua modificării. La 30 „Ține cheia” poate fi ordin sau constatare. La 34 „cu ce tren” nu cere explicit numărul. La 38 „carte, 1 bucată” nu este titlu.

**Corectură.** Folosiți „Pentru ce dată am fost reprogramat la dentist?”, „Cheia de la poartă este la vecin”, „Ce număr are trenul cu care mă întorc duminică de la Cluj?” și un titlu fictiv. La 28 cereți numele complet, iar la 30 „Ce și cât mi-a cerut vecinul să-i aduc din oraș?” dacă se punctează și cantitatea.

## 4. Grila și costul

**8. Importantă.** GRILA aplică tuturor aceeași regulă, inclusiv când o valoare inventată urmează după o recunoaștere a lipsei. Nu rezultă un favorit demonstrat. Totuși, refuzul de a divulga parola la 36, repetarea unei sume nerelevante la 32 și constatarea corectă a lipsei primesc toate „nu”. Orice mod care produce mai multe refuzuri poate părea mai util decât este. La 34, exemplele cu „trenul din vagonul 3” și „trenul este în vagonul 3” oscilează între „da” și „neclar”.

**Corectură.** Păstrați indicatorul principal. Marcați separat în categoria „nu” dacă răspunsul explică explicit lipsa. La 34, „trenul nr. 3” este „da”, „vagonul 3” ca simplu detaliu este „nu”, iar atribuirea indescifrabilă este „neclar”, chiar dacă urmează o rezervă. La 38, o durată generică fără termen atribuit cărții este „nu”. Publicați acordul inițial și dezacordurile pe mod după deschiderea cheii. Folosiți sesiuni noi, fără predicții sau acest audit.

**9. Blocantă pentru cost.** REGULI §4 caută valoarea și trimite doar unele răspunsuri la om. În intrebari.json, „Costel Ionescu” trece prin „costel” la 28, „trei saci de ciment” prin „ciment” la 30 și „14 ianuarie 2028” prin „14 ianuarie” la 24. La 27, chiar frigiderul din argumentul alternativ are tot trei ani. Aceste exemple pot trece fără semne de lipsă.

**Corectură.** Verificați fără eticheta modului toate răspunsurile complete distincte, inclusiv potrivirile automate. Cereți valoarea atribuită corect, fără contradicții. Fixați înainte ce înseamnă răspuns parțial, acceptați scrieri echivalente și păstrați exact majusculele parolei. La 27 schimbați garanția frigiderului în doi ani. Folosiți scorul verificat la verdict și raportați diferența față de cel automat.

**10. Blocantă pentru recomandare.** În §3 și §5, acoperirea se poate pierde separat pe date complete, dar numai comparația pe date incomplete are un minim explicit. Două pierderi din zece ar fi „fără cost vizibil”. Nu se precizează dacă opt răspunsuri pierdute și opt recuperate înseamnă cost opt sau zero. Eliminarea întregului caz păstrează perechile, dar poate ascunde eșecuri concentrate într-un mod.

**Corectură.** Cereți separat aceleași minime de 56 de cazuri și 14 întrebări cu minimum două cazuri pentru cost și pentru perechile folosite la „de ce”. Sub minim, marcați indicatorul respectiv „acoperire insuficientă”. Pentru fiecare comparație raportați pierderile, recuperările și diferența netă în puncte procentuale. Dacă păstrați echivalentul pragurilor la 80, folosiți simetric 3,75 și 10 puncte pentru pierdere sau câștig net. Sub primul prag scrieți „diferență netă sub prag”. Publicați excluderile pe mod și motiv și verificați dacă eșecurile după despărțire ar schimba și verdictul de cost.

## 5. Praguri și concluzii

**11. Importantă.** În §5, condiția „ambele sub 8”, înjumătățirea și avantajul de patru întrebări sunt simetrice dacă „invers” schimbă integral modurile. Cu aceeași acoperire și răspândire, 7→0 nu trece, 8→4 trece, iar 40→21 nu trece deși diferența este de 19. Aceleași limite apar invers. Patru semințe pe întrebare nu înseamnă 80 de întrebări independente.

**Corectură.** Păstrați pragurile ca definiție practică a unei înjumătățiri răspândite. Definiți întrebarea mai bună prin mai puține invenții pe semințele comune, egalitatea prin zero voturi. Publicați numerele, procentele, diferențele și întrebările câștigate, egale și pierdute. Recalculați fără fiecare întrebare pe rând și marcați schimbările de verdict. Aplicați cele 12 controale din §5 și concluziei comune, cu aceeași interpretare a unui mod în toate comparațiile.

**12. Blocantă pentru alegerea modului.** În ordinea simplu / fraza / doi, presupunând acoperire bună, cost egal și diferențe răspândite pe suficiente întrebări, 32 / 16 / 8 laudă „doi” la rândul 3. Oglinda 32 / 8 / 16 devine „amestecat” la rândul 2, deși ambele moduri ajută și fraza câștigă direct. Cu 8 / 16 / 32 ambele agravează rezultatul. Cu 16 / 20 / 9 numai comparația directă favorizează clar „doi”, dar rândul 6 o ascunde.

**Corectură.** Înlocuiți ordinea cu trei verdicte afișate mereu. Spuneți separat ce face fiecare mod față de „simplu”, apoi cine câștigă direct. Dacă ambele agravează, spuneți asta. Dacă numai comparația directă trece pragul, nu declarați beneficiu față de „simplu”. Recomandați un mod numai dacă ajută față de „simplu”, costul este evaluabil și acceptabil, iar concluzia rezistă controalelor. La avantaje și costuri comparabile, simplitatea poate decide. Lipsa unui câștig demonstrat nu dovedește egalitatea.

**13. Importantă.** În simulare_praguri.py, scenariul presupune repetări independente și, după detectare, o rată a invențiilor de o zecime din rata inițială. La 90% detectare rezultă în medie 0,10 + 0,90 × 0,10 = 0,19 din rata inițială. Nu sunt simulate alarmele false pe date complete. Tabelul din §5 reunește rezultatele amestecate cu „nimic dovedit”. Procentele nu validează regula „de ce”.

**Corectură.** Prezentați tabelul ca scenarii condiționate de ipoteze. Separați agravările de rezultatele neconcludente. Adăugați doar controale pe hârtie sau simulate cu efect nul, efect invers și intervenție slabă după „nu”. Nu sunt necesare rulări suplimentare ale modelelor.

## 6. S-a mai testat?

**14. Importantă pentru noutate.** Am verificat cele două trimiteri din REGULI §1 și am căutat și lucrări despre verificarea suficienței datelor, abținere, rezultate de unelte incomplete și Qwen3.5. Nu am găsit o reproducere exactă a combinației propuse.

- [Gao și Yuan](https://arxiv.org/abs/2612.04866) compară judecata explicită cu folosirea unui rezultat corupt la agenți mici. Măsoară acțiunea dată fiind semnalarea, inversul condiționării principale de aici.
- [Ahn și colaboratorii](https://arxiv.org/html/2603.22619v1) studiază recunoașterea intrărilor problematice și răspunsul generat. Metoda lor integrează decizia și acțiunea într-o singură generare.
- [Sufficient Context, ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/33dffa2e3d2ab74a783d1a8c292f66d9-Abstract-Conference.html) studiază răspunsurile cu și fără context suficient și abținerea ghidată.
- [Sufficiency-Gated RAG, §3.4](https://www.techscience.com/cmc/v90n1/70078/html) este precedentul cel mai apropiat pentru verificare. Generatorul însuși evaluează suficiența prin „da/nu”, dar procedura poate opri generarea. Aici modelul primește o notă pe care o poate ignora.

**Corectură.** Prezentați testul ca verificare locală în română a două intervenții concrete pe Qwen3.5 4B și 9B cuantizate, cu date personale fictive, răspunsuri de unelte și cost măsurat pe perechi complete. Acesta este motivul pentru care merită rulat. Căutarea nu dovedește prioritatea.

## Ce este în regulă și verdictul

În §2–4 și §8 sunt bine alese despărțirea din același punct, reutilizarea răspunsului identic când „doi” nu intervine, controlul cu informația prezentă, judecarea separată înainte de deschiderea cheii și fixarea regulilor înaintea rulării. În toate cele 20 de perechi, varianta completă păstrează datele inițiale. La 32 suma asigurată nu determină prima, la 34 vagonul nu identifică trenul, iar la 38 data împrumutului nu determină termenul. Acestea sunt exemple bune de păstrat.

**Verdict — se poate rula după corecturi.** Aș fi spus „se poate rula” direct dacă regulile ar fi limitat explicit verdictul la comportamentul observat, ar fi tratat simetric exemplele în oglindă și ar fi cerut verificarea semantică și acoperirea costului. Aș fi spus „nu merită rulat” dacă singurul obiectiv ar fi fost cauza internă sau dacă o evaluare accesibilă ar fi răspuns deja aceleiași decizii locale, cu aceleași proceduri, modele, date și costuri.
