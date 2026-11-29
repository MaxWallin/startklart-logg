# Session 657 — Pilotkontrollen datadriven: alla kommuner med profil (bl.a. Ostersund 2380, Lulea 2580). Pa main, ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BCI, BCJ, exakt de och inga andra.

## Bakgrund
Testverktyget pilotkontrollen visar 5 av 10 kommuner: listan (MATRIS) ar hardkodad. Den ska byggas ur kommunprofilerna (las_profil / profilfilerna), sa nya kommuner kommer med automatiskt. Kundflodet, PDF:er och regler andras inte.

## BCI — kartlaggning
1. git status ren pa main, git pull --ff-only. Annars STOPP.
2. Hitta pilotkontrollen och MATRIS: grep -rn 'MATRIS' scripts/ tests/ startklart/ (redovisa traffar). Hitta las_profil och var profilerna ligger; lista kommunkoderna som har profil.
3. Ligger MATRIS i startklart/ eller static/ (kod som kors i produktion): STOPP med rapport och forslag, inget andras.
Nyckelord: MATRIS.

## BCJ — andring och test
1. Ersatt den hardkodade listan med en lista byggd ur profilerna (kod, namn). Behall befintlig utdata-form for de 5 som finns i dag. _grund (grundprofilen) raknas inte som kommun.
2. Ny testfil tests/test_pilotkontroll_657.py: listan innehaller alla kommunkoder med profil, bl.a. 2380 och 2580, och inte _grund.
3. Kor pilotkontrollen en gang lokalt (inte mot produktion; kraver den natverk eller server: hoppa over och skriv det) och kor bash scripts/k.sh python3 -m pytest -q tests/test_pilotkontroll_657.py samt befintliga testfiler som importerar pilotkontrollen. Inte grona: atergaa med git checkout -- <filer>, STOPP.
4. Commit pa main ('Ko 657: pilotkontrollen datadriven ur profilerna'), git push origin main.
Nyckelord: SAMLAT.
