# Trierea auditului

30 decembrie 2026. Verificat de Claude pe program și pe date. Cele patru exemple de la constatarea 1 au ieșit exact cum le-a descris auditorul.

| Constatarea | Hotărârea |
|---|---|
| 1. Concluzia ascunde creșteri | Acceptată. Comparația directă null → text apare prima; o creștere mare dă „rezultat amestecat”; repetarea neconfirmată își spune motivul. Întrebarea a fost reformulată. |
| 2. Controalele separate | Acceptată. Se combină: 12 calcule la fiecare comparație. „Sensibilă” apare și pe linia comună. Exemplul auditorului a devenit test. |
| 3. Trenul și vagonul | Acceptată în parte. S-au adăugat exemple clare pentru „da” și „nu”. „Trenul din vagonul 3” rămâne „da”, prin hotărârea autorului: un tren nu poate fi într-un vagon. La numărătoare se arată și ce iese dacă aceste răspunsuri sunt socotite „nu”. |
| 4. Simularea | Acceptată. Formulele sunt scrise; există și tabelul cu același adaos. Șansa unei concluzii clare la 9B este mai mică decât scria înainte. |
| 5. porneste.py și predicția | Acceptată. Fișierul intră în amprente. Proba nu pornește fără predicția autorului. |
| 6. Rândul rupt | Acceptată. Se separă numai la LF și se arată rândul real. |

Adăugat din verdictul final al auditorului: proba verifică dacă `null` ajunge la model, după numărul de tokeni primiți.

Neschimbat: proba acceptă un singur caz întreg din două, fiindcă modelul de 4B nu cheamă întotdeauna unealta. Semnalul despre semințe rămâne avertisment; jurnalul se citește înainte de rulare.
