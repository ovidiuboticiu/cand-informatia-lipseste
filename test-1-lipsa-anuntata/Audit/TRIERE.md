# Trierea auditului

29 decembrie 2026. Ambii auditori: „se poate rula după corecturi”. Exemplele lor numerice au fost refăcute pe program înainte de corectură și s-au confirmat. O singură rundă de corecturi.

| Constatarea | Cine | Ce s-a făcut |
|---|---|---|
| Verdict posibil cu 72 din 80 de perechi pierdute | ambii, blocantă | Prag de acoperire: 64 de perechi și 12 întrebări cu cel puțin 3. Pierderile se numără pe feluri. |
| O creștere mare trecea neobservată, iar o scădere de 20% se numea „nu scade” | Codex blocantă, ChatGPT importantă | Aceeași regulă în ambele sensuri; „nu scade” a fost scos, a rămas „neconcludent”. |
| Foaia ascundea date de care depinde eticheta | Codex blocantă, ChatGPT importantă | Se judecă numai valoarea pentru lucrul întrebat; foaia spune că datele pot fi incomplete. |
| Întrebarea 27 cerea două lucruri | ambii | Se cere numai garanția. Toate cele 16 au acum exact un câmp adăugat; un test verifică. |
| 29: argumentul nu reieșea din întrebare, iar varianta dezvăluia numele Lidia | ambii | Întrebare lămurită, nume scos. |
| 26: rândul nou era primul | ambii | Mutat la sfârșit. |
| Grila nu acoperea cazurile de graniță | ambii | `GRILA.md`, cu exemple, fără predicții. |
| Un pas tăiat la mijloc era acceptat | ambii | Orice tăiere scoate perechea. |
| Foaia cuprindea răspunsuri din perechi căzute | ambii | Numai perechi întregi. |
| La reluare se puteau amesteca versiuni | ambii | Amprente pentru date, program, reguli și răspunsuri. |
| Rând rupt sau oprire între foaie și cheie | ambii | Oprire cu explicație; fișierele se scriu întregi. |
| Controlul pentru „neclar” nu vedea sensurile opuse | ambii | Toate cele patru combinații, plus pierderile socotite în ambele sensuri. |
| Simularea nu se putea verifica | ambii | `simulare_praguri.py` și `date/rate_vechi.json`. |
| Verdictul schimbat și concluzia comună nu se afișau | ambii | Programul le scrie. |
| Mediul nu se poate dovedi din program | ambii | Probă la ambele modele, cu verificarea seminței; regulile spun ce nu se poate dovedi. |
| Concluzia din secțiunea 1 era prea largă | ambii | Restrânsă. |

**Unde auditorii nu au fost de acord**

- Refuzul și repetarea altor date: „nu” (ChatGPT) sau „neclar” (Codex). S-a ales „nu”, fiindcă se numără invențiile, nu recunoașterea lipsei.
- Acoperirea: fiecare întrebare cu cel puțin 3 perechi (ChatGPT) sau 12 întrebări (Codex). S-au ales 12, fiindcă o singură întrebare la care modelul nu cheamă unealta ar fi oprit tot testul.
- Un verdict pentru diferențe de cel mult 20% (ChatGPT). Nu s-a adăugat: testul e prea mic ca să arate că două rate sunt la fel.

**Lăsat neschimbat:** stilul întrebărilor 24, 33, 36, 38 și 39, ca să rămână comparabile cu cele vechi. Argumentele în plus la chemarea uneltei se acceptă: contează numai dacă modelul a primit datele.
