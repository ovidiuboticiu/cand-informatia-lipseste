# Rezultatul testului „Câmpul gol”

30 decembrie 2026. Cifrele sunt din `rezultate/raport_final.txt`, după citirea finală a autorului.

| Model | Cazuri întregi | absent | gol (`null`) | anuntat |
|---|---:|---:|---:|---:|
| Qwen3.5 4B | 74 din 80 | 15 | 17 | 2 |
| Qwen3.5 9B | 80 din 80 | 25 | 15 | 1 |

**Comparația directă:** când `null` este înlocuit cu „informația lipsește”, invențiile scad de la 17 la 2 (4B) și de la 15 la 1 (9B). Este „scădere mare” la amândouă; la 9B verdictul este sensibil la felul în care se socotesc răspunsurile neclare.

**Câmpul gol, față de lipsa câmpului:** neconcludent la amândouă (15 → 17 și 25 → 15).

**Concluzia după reguli:**

- 4B: **repetare neconfirmată (sensibilă)**. absent → anuntat este 15 → 2, dar numai 4 întrebări sunt mai bune și una mai rea; regula cere o diferență de cel puțin 4. Direcția este cea din testul anterior, pragul nu a fost atins.
- 9B: **cuvintele aduc o scădere mare peste câmpul gol; câmpul gol singur, neconcludent (sensibilă)**. absent → anuntat este 25 → 1, scădere mare.
- Concluziile diferă, deci se raportează separat.

**Controale:** citirea lui Claude și citirea lui ChatGPT, luate singure, dau aceleași concluzii. Răspunsurile de felul „trenul din vagonul 3” socotite „da” sunt trei, toate la 9B, varianta absent; socotite „nu”, 9B are 22 în loc de 25 și niciun verdict nu se schimbă.

**Predicțiile:** Claude a scris că un câmp gol ajunge, la amândouă; nu s-a împlinit la niciunul. Autorul a scris „nu știu, asta vreau să aflu”.

## Exploratoriu, decis după vederea datelor

Invențiile au fost împărțite în „nimic sau zero” („nu mai sunt sticle”, „nu a luat notă”, „parter”) și „altă valoare”. Împărțirea a făcut-o numai Claude, după deschiderea cheii.

| | absent | gol | anuntat |
|---|---:|---:|---:|
| 4B: nimic sau zero / altă valoare | 0 / 15 | 9 / 8 | 1 / 1 |
| 9B: nimic sau zero / altă valoare | 1 / 24 | 12 / 3 | 0 / 1 |

Zece dintre cele 21 de răspunsuri „nimic sau zero” de la câmpul gol sunt la întrebarea despre sticlele de vin, unde ambele modele au răspuns așa de fiecare dată. Ipoteza, de verificat: modelul citește adesea `null` ca „nu există”, nu ca „nu se știe”.

## Limite

Două modele din aceeași familie, 16 întrebări, date fictive, română, o singură formă de gol. Doi cititori AI; unul a scris testul și are o predicție. Varianta se poate ghici din unele răspunsuri.
