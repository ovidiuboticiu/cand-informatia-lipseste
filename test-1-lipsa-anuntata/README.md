# Testul 1: lipsa anunțată

Inventează un model mic mai rar dacă unealta scrie, în câmpul cerut, „informația lipsește”?

**Încheiat la 30 decembrie 2026.** Rezultatul este în `REZULTAT.md`, iar interpretarea, în raportul comun, `../raport`.

Verdictul se reface fără niciun model, din acest folder:

    python ruleaza.py --raport citire/citire_finala.json

- `REGULI.md` și `GRILA.md` – ce se compară, cum se hotărăște și cum se citesc răspunsurile. Sunt păstrate așa cum erau înaintea rulării, de aceea spun „nimic rulat”.
- `date` – întrebările și datele fictive; `rate_vechi.json` – ratele folosite la simulare
- `rezultate` – răspunsurile, foile de citire și cheia. Numele `cheie_NU_DESCHIDE.json` a rămas de la citirea oarbă.
- `citire` – citirile și hotărârile autorului; `Audit` – auditurile și trierea lor
- `porneste.py`, `ruleaza.py`, `simulare_praguri.py`, `teste` – programele
