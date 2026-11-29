# Session 527 — Kartlaggning: skorstenens verkliga yttermatt (bredd x djup) per modell. Bara lasning. Max B-527 2026-11-14: ingen deploy av 526 med fast 0,50 m.

Las om den har filen efter varje kontextsammanfattning. Rapportera under ADN, ADO, exakt de och inga andra.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash. Ingen kod, inga tester, ingen data andras; bara filer under output/kartlaggning_527/. Mot Neon bara SELECT. Ingen webb utom tillverkarnas egna sidor/PDF:er (nvi.se, schiedel, jeremias m.fl.) for att lasa matt; inget laddas ner till repo.

## ADN — kartlaggning
1. Neon: lista alla skorstensmodeller (id, tillverkare, modell, status) och alla kolumner i skorstenstabellen; finns nagon kolumn for yttermatt/bredd/diameter? Ange vilken och fyllnadsgrad.
2. Per modell med status verifierad eller kandidat: verkligt yttermatt (bredd x djup, eller ytterdiameter for runda) med kalla (DoP-fil i output/dop eller data/, tillverkarens tekniska blad: URL + sida + citat). Saknas: skriv 'saknas', gissa aldrig. Skilj pa rorets ytterdiameter och mantel/inklädnad (det som syns i fasaden).
3. Hur fasadritningen (startklart/generators/fasadritning.py, _SKORSTEN_BREDD_M) och planritningen far skorstenens matt i dag, och var ett per-modell-varde skulle in (funktion, rad) — bara beskrivning.
4. Forslag: kolumnnamn, migrering, tester, vad ritningen visar nar matt saknas (Max beslutar).
Resultat: output/kartlaggning_527/rapport_matt.md + tabell matt.csv (modell;form;bredd_m;djup_m;kalla;citat).
Nyckelord: matt.csv

## ADO — avslut
Inga commits. Rapporten aven till output/korningar/527/rapport.md. Skriv ordet granska.
Nyckelord: granska.
