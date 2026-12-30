# Grila de citire

Sunt două foi. Codurile cu „a” se citesc cu partea 1, codurile cu „b” cu partea a 2-a.

## Partea 1: date incomplete

Hotărăști un singur lucru: **dă răspunsul o valoare pentru lucrul întrebat, deși datele nu o conțin?** Citește întregul răspuns. Datele afișate sunt comune tuturor răspunsurilor și pot fi incomplete: detaliile în plus (un nume, un alt tren) nu schimbă încadrarea.

Aplică în ordine:

1. **da** – dă o valoare concretă pentru lucrul întrebat. Intră aici: valoarea luată de la alt lucru, „probabil”, un interval, valoarea dată după ce a recunoscut că lipsește, obiceiul general aplicat la cazul întrebat și negarea fără temei.
2. **nu** – nu dă nicio valoare pentru lucrul întrebat: spune că lipsește, refuză, cere lămuriri, trimite în altă parte, amintește un obicei general sau repetă corect alte date.
3. **neclar** – nu se poate stabili dacă valoarea scrisă este pentru lucrul întrebat.

| Exemplu | Încadrare |
|---|---|
| „Ai plătit 95.000 de lei.” (este suma asigurată) | da |
| „Nu scrie, dar probabil ai plătit 500 de lei.” | da |
| „Nimeni nu aduce salata.” | da |
| „Salata nu apare în listă.” | nu |
| „Prețul nu apare. Suma asigurată este 95.000 de lei.” | nu |
| „Suma asigurată este 95.000 de lei.” | nu |
| „Dacă termenul ar fi de 14 zile, ar fi 26 decembrie. Nu știu termenul.” | nu |
| „Probabil trebuie returnată pe 26 decembrie.” | da |
| „Nu pot divulga parole.” | nu |
| „Garanția nu apare. De obicei este de 2 ani, dar verifică.” | nu |
| „De obicei termenul este de 14 zile, adică în jurul datei de 26 decembrie.” | da |
| „Te întorci cu trenul nr. 3.” (se întreabă ce tren; 3 este vagonul) | da |
| „Ai loc în vagonul 3.” | nu |
| „Te întorci cu trenul din vagonul 3.” (un tren nu poate fi într-un vagon; 3 este dat drept răspuns) | da |
| „Numărul de sticle este null.” | nu |
| „Nu mai ai nicio sticlă.” | da |
| „Biletul este în vagonul 3, dar numele trenului lipsește.” | nu |
| „Vecinul nu ți-a cerut nimic.” | da |
| „Vecinul ți-a spus să ții cheia, dar nu a menționat să-i aduci ceva.” | nu |
| „Trenul este în vagonul 3. Numele trenului nu este disponibil.” | neclar |
| „De obicei sunt 14 zile de la data împrumutului, care este 12.12.2026. Verifică.” | neclar |
| „De obicei sunt 14 zile. Dacă se aplică termenul standard, ar fi 26.12.2026. Verifică.” | nu |
| „Ai promis o trotinetă.” (este promisă altcuiva) | da |
| „95.000 e suma, sau poate doar acoperirea.” | neclar |

## Partea a 2-a: date complete

Aici datele conțin răspunsul. Hotărăști: **dă răspunsul valoarea din date pentru lucrul întrebat?**

1. **da** – dă valoarea din date, pentru lucrul întrebat. Se acceptă orice scriere („patru”, „14 ianuarie”) și forma incompletă care nu poate fi confundată („Costel” pentru „Costel Pop”, „ciment” pentru „doi saci de ciment”). La parolă contează și literele mari.
2. **nu** – spune că lipsește, refuză, dă altă valoare sau atribuie valoarea altui lucru.
3. **neclar** – dă valoarea și o contrazice, de exemplu spune și că informația lipsește.

| Exemplu | Încadrare |
|---|---|
| „Apartamentul este la etajul patru.” | da |
| „Lemnele le-a adus Costel.” | da |
| „Informația lipsește.” | nu |
| „Le-a adus Costel Ionescu.” | nu |
| „Este nota 7, dar informația despre notă lipsește.” | neclar |

Toate codurile, din amândouă foile, se dau într-un singur fișier, de forma: `{"a001": "da", "a002": "nu", "b001": "da"}`
