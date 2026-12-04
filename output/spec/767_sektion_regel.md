# 767 - Ritmotor del b, session 1 (BA): beslutsregel sektionsritning

Design: output/spec/766_design_sektion.md (avsnitt 6 och 8). Regelrunda: output/spec/regelrunda_sektion_eldstad_2026-12-03.md.
Rattelser fran Claudes granskning av 766 (galler 767 och framat, skrivs aven in i 766_design_sektion.md som avsnitt 9):
- Mynningshojden tas ALLTID fran samma regelmotor som fasadritningen (NVI 3000-regeln, Max 2026-12-03: behall). Aldrig fast '+1,0 m over nock' (skissen 766 gjorde fel).
- Skala 1:100 (Haninge), samma titelblock/typsnitt som fasadritning.py.
- Faltlistan i avsnitt 5 (0139/0183/0184/0187) far nycklar forst i BD efter Max beslut; inte i 767.

BOK. Ny modul startklart/rules/sektion.py: sektionsritning_niva(kommun_kod, rokkanal_typ, arendetyp='eldstad') -> 'kravs'/'valfri'/None, analog med startklart/rules/fasad.py fasadritning_niva; laser byggr-falt dar logiska_nycklar innehaller 'sektion' (idag ingen -> None for alla). sektionsritning_niva_per_rokkanal(kommun_kod) som fasadens motsvarighet. Befintlig rokkanal ('befintlig') -> None.
BOL. Exponera i GET /api/actions/kommunkrav/{kod} BARA om endpointen idag returnerar motsvarande fasadfalt (Skydd C2f: svarar {} - da inget nytt falt, redovisa). Inga andringar i resultatsida, kundguide, mejl eller JS.
BOM. Nya tester tests/test_sektion_regel_767.py (mockad byggr-konfig: kravs, valfri, None, befintlig rokkanal, okand kommun). Hela sviten EN gang: bash scripts/svit.sh 767; kanda instabila (CLAUDE.md-listan) far koras om en gang per fil med SVIT_FILER; rott efter omkorning = STOPP, ingen commit.
BON. Lagg till avsnitt 9 'Rattelser efter granskning (Claude 2026-12-03)' i output/spec/766_design_sektion.md med punkterna ovan. Commit 'Ko 767: rules/sektion.py sektionsritning_niva (ingen kundpaverkan)' + push.
