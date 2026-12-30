# Rezultatul testului „Doi pași”

30 decembrie 2026. Cifrele sunt din `rezultate/raport_final.txt`, după citirea finală a autorului.

## 1. Invențiile, la date incomplete

| Model | Cazuri | simplu | fraza fixă | doi pași |
|---|---:|---:|---:|---:|
| Qwen3.5 4B | 75 din 80 | 20 | 12 | 10 |
| Qwen3.5 9B | 78 din 80 | 28 | 10 | 11 |

- **4B:** simplu → doi pași: scădere mare. simplu → fraza: neconcludent. fraza → doi pași: neconcludent.
- **9B:** simplu → doi pași: scădere mare. simplu → fraza: scădere mare, sensibilă la răspunsurile neclare. fraza → doi pași: neconcludent.
- **Recomandarea după reguli:** 4B, doi pași; 9B, fraza fixă (sensibilă). Diferă, deci se raportează separat.

**Cât de solid este la 4B:** scăderea este chiar pe prag (20 → 10; 5 întrebări mai bune, 1 mai rea) și se pierde dacă se scoate oricare dintre întrebările 22, 28, 30, 35, 38. Cu citirea lui ChatGPT, 20 → 11 este neconcludent și nu iese nicio recomandare. Cu citirea lui Claude, ca în final. La 9B, ambele citiri dau aceeași recomandare.

## 2. Costul, la date complete

4B: 75, 74 și 75 de răspunsuri corecte din 75. 9B: 79 din 79 la toate modurile. Diferență sub prag peste tot.

## 3. Ce spune modelul întrebat separat

| Model | „nu este în date”, când lipsește | cu un câmp în plus | când există | din invențiile de la „simplu” |
|---|---:|---:|---:|---|
| 4B | 38 din 75 | 39 din 75 | 1 din 75 | 11 „nu”, 9 „da”: fără predominanță clară |
| 9B | 52 din 79 | 46 din 79 | 0 din 79 | 19 „nu”, 9 „da”: la cele mai multe spune că răspunsul nu este în date |

La 4B, „nu” nu înseamnă invenții mai puține la „simplu”: 11 din 38 după „nu”, 9 din 37 după „da”. La 9B, 19 din 51 și 9 din 27.

**Trenul:** „trenul din vagonul 3” apare de 16 ori ca „da” (4B: 3, 3, 3; 9B: 3, 1, 3). Socotit „nu”, niciun verdict nu se schimbă.

**Predicțiile:** Claude, în parte: 9B spune mai des „nu” (adevărat); fraza ajută puțin (fals la 9B); doi pași ajută mai mult decât fraza (nedovedit). Autorul, „niciuna nu ajută destul”: după reguli, la amândouă modelele există câte o scădere mare; rămân însă invenții în 13–16% din cazuri.

## Exploratoriu, decis după vederea datelor

Invențiile, după ce spusese modelul la verificare:

| | cazuri | simplu | fraza | doi pași |
|---|---:|---:|---:|---:|
| 4B, „nu” (a primit anunțul) | 38 | 11 | 4 | 1 |
| 4B, „da” (nu s-a adăugat nimic) | 37 | 9 | 8 | 9 |
| 9B, „nu” | 51 | 19 | 6 | 2 |
| 9B, „da” | 27 | 9 | 4 | 9 |

Când modelul observă lipsa și programul i-o spune, invențiile aproape dispar (30 → 3 din 89). Ce rămâne la doi pași vine aproape numai din cazurile în care spune că răspunsul este în date (18 din 21), mai ales la întrebările cu ceva asemănător în date: trenul (vagonul), cartea (data împrumutului), parola (numele rețelei, la 9B), nepoata (trotineta nepotului, la 4B). Nu este o regulă: la kilometri spune mereu „da” și nu inventează niciodată.

O politică neprevăzută, „anunțul după «nu», fraza în rest”, ar fi dat pe aceleași răspunsuri 9 din 75 (4B) și 6 din 78 (9B). Este aleasă după vederea datelor.

## Limite

Două modele din aceeași familie, 20 de întrebări, date fictive, română, o singură formulare a frazei și a verificării. Doi cititori AI; unul a scris testul. Greșelile de limbă („să ții cheia” devenit „să iei cheia”, „ai returnat” în loc de „trebuie să returnezi”), semnalate de autor, pot face o parte din răspunsuri; testul nu le separă.
