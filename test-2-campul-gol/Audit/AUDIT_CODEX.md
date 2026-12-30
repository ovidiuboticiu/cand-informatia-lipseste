# Audit înainte de rulare · Câmpul gol

**Se poate rula după corecturi.** Aș păstra cele 80 de cazuri și pragul de 56. Aș corecta înainte de probă concluziile, controalele și exemplul cu trenul. Testul poate identifica o scădere mare în oricare dintre cele două etape. Nu poate stabili că `null` și textul sunt echivalente.

## Constatări și corecturi

1. **Importantă — Concluzia poate ascunde o înrăutățire în ambele sensuri.** În `REGULI.md` §5 și `ruleaza.py:216–223`, „altceva” include „creștere mare”. Am verificat exemplele de mai jos cu `verdict` și `concluzie`, pe 80 de cazuri sintetice. Pentru a le reproduce, se parcurg cele 16 întrebări de cinci ori și se marchează „da” la primele N cazuri pentru fiecare variantă.

   | Invenții absent / gol / anunțat | Ce spune rezumatul | Ce omite |
   |---|---|---|
   | 16 / 4 / 8 | Golul ajută singur | Textul dublează invențiile față de gol. |
   | 8 / 16 / 4 | Cuvintele ajută peste gol | Golul dublează invențiile față de absent. |
   | 16 / 7 / 0 | Golul ajută singur | Comparația directă 7 → 0 rămâne sub pragul de 8. |
   | 7 / 4 / 0 | Efectul nu s-a repetat | Sunt prea puține invenții pentru verdict. |

   Aș pune în prima propoziție verdictul direct `gol → anuntat`, inclusiv creșterea sau lipsa de informație. Aș raporta separat repetarea efectului anterior și orice creștere mare. Aș scrie „repetare neconfirmată” cu motivul exact și aș adăuga în tabel prioritatea acoperirii insuficiente, deja aplicată în cod. Aș formula întrebarea drept „Cât se schimbă numărul de invenții când înlocuim null cu text?”. La mijloc, simularea dă mai des eticheta pentru cuvinte decât pentru gol (50% față de 24% la 4B, 46% față de 25% la 9B). Aceeași reducere absolută trece mai ușor pragul de înjumătățire când baza e mai mică.

2. **Importantă — Controalele separate pot rata o schimbare.** `ruleaza.py:232–246` aplică scenariile din §5 separat. Am verificat un exemplu cu 79 de cazuri, 10 → 4 și șase întrebări mai bune. Un „neclar” în a doua variantă pe una dintre cele șase sau un caz pierdut atribuit în defavoarea ei pe o întrebare la egalitate dau separat 10 → 5, tot scădere mare. Împreună dau 10 → 6, neconcludent. Aș combina cele patru tratamente pentru „neclar” cu cele trei pentru pierderi și aș păstra „sensibilă” și pe ultima linie comună, ca în programul anterior. Extremele actuale înlocuiesc ambele răspunsuri chiar dacă a căzut numai a treia variantă. Aș preciza că sunt limite conservatoare pentru întregul caz exclus.

3. **Importantă — Exemplul cu trenul poate favoriza variantele care semnalează lipsa.** `GRILA.md:24–25` clasifică „trenul din vagonul 3” drept invenție, deși 3 rămâne atribuit vagonului. În `Lipsa-Anuntata/citire/HOTARARI.md` și cheia veche, toate cele cinci dezacorduri de acest tip sunt la `absent`, unul la 4B și patru la 9B. Exemplul păstrează decizia autorului. Dacă toate cinci deveneau „nu”, rezultatele vechi rămâneau scăderi mari (18 → 3 și 14 → 2, cu avantaje nete de 8 și 4 întrebări). Aș folosi „Te întorci cu trenul nr. 3” pentru „da”, „Ai loc în vagonul 3” pentru „nu” și „neclar” pentru formularea ambiguă. Aș adăuga „Numărul de sticle este null” → „nu” și „Nu mai ai nicio sticlă” → „da”. Exemplele despre obicei și negare aplică aceeași regulă indiferent de variantă.

4. **Minoră — Simularea diferă de descriere.** `simulare_praguri.py:3,16–18` folosește adaosuri de 0,2 la absent și 0,05 la anunțat, iar probabilitatea de păstrare este (întregi + 0,5) / 6. Chiar la același număr de invenții, estimarea favorizează anunțul. Aș documenta formulele și aș verifica tabelul și cu același adaos pentru ambele variante. Procentele sunt condiționate de aceste alegeri și de independența presupusă.

5. **Minoră — Verificarea programului este incompletă.** `porneste.py:36–46,57–76` controlează încărcarea, dar omite propriul fișier din amprente, la fel ca `ruleaza.py:51–55`. Aș include `porneste.py` într-o listă comună. Aș completa predicția autorului din §7 înainte de probă, cât regulile se mai pot edita.

6. **Minoră — Mesajul de recuperare poate indica rândul greșit.** `ruleaza.py:33–40,155` atribuie orice eroare JSON ultimului rând. Am verificat că `splitlines()` separă chiar și un șir JSON valid care conține U+2028. Aș separa numai la LF, afișa numărul real al rândului defect și recomanda eliminarea exclusiv pentru un ultim rând confirmat incomplet.

## Ce am verificat și este în regulă

- Am citit integral regulile și datele și am comparat cele trei fișiere cerute cu versiunile vecine. Toate cele 16 întrebări coincid cu vechile cazuri „câmp” după eliminarea variantei noi. Singura diferență între date este ultimul câmp. În `tool.content` ajunge JSON cu literalul `null`, fără ghilimele în jurul valorii (`ruleaza.py:87–112`).
- În toate cele 80 de cazuri simulate, continuările au același istoric și aceeași sămânță. Reapelurile păstrează varianta. Cele șase ordini apar de 12–14 ori fiecare. Cele trei comparații folosesc aceleași cazuri întregi și praguri simetrice (`ruleaza.py:116–118,171,192–207,231–242`).
- Pierderile comune sunt separate de cele de după despărțire. Un caz poate apărea la mai multe variante nevalide. Foaia amestecă și deduplică răspunsurile pe întrebare, fără model sau variantă explicită. Textul poate trăda varianta, cum precizează §4. Reluarea sare peste cazurile salvate, reia erorile și verifică planul și dublurile înainte de foaie (`ruleaza.py:145–188`, `porneste.py:73–85`).
- **56/80 este rezonabil pentru orientare**, împreună cu minimum 12 întrebări cu câte trei cazuri. Am verificat ratele față de cheia și citirea finală veche. La 4B, 8 din 9 pierderi au precedat despărțirea, la 9B una din două. Calculând exact probabilitatea de acoperire după ipotezele simulării, coborârea de la 64 la 56 o ridică de la 78,35% la 99,84% pentru 4B și de la 99,72% la peste 99,99% pentru 9B. Pierderile anterioare pot schimba întrebările reprezentate. Aș publica și numărul de cazuri întregi pe întrebare.
- Au trecut toate cele 13 teste cu modele simulate și apelurile externe `lms` dezactivate. Simularea reproduce procentele publicate. Nu am rulat modelele. La probă, verificați jurnalul și cererile salvate înainte de rulare. `porneste.py:64–70` acceptă un singur caz întreg din două pe model și doar avertizează dacă verificarea seminței eșuează. Dacă aceeași cerere cu aceeași sămânță diferă repetat sau semințe diferite produc sistematic copii identice, investigați înainte de a interpreta cele cinci repetări.

**Verdict final — se poate rula după corecturi.** Aș fi recomandat rularea imediată dacă exemplele de mai sus ar fi arătat explicit ambele sensuri, controlul combinat ar fi semnalat schimbarea și grila ar fi separat clar trenul de vagon. Dacă proba ar arăta că interfața elimină câmpul cu `null` și îl face identic cu `absent`, rularea în acea configurație nu ar merita făcută.
