# Session 192 — STATUS PER BETECKNING för bokstavsbeteckningar (gren natt/2026-10-19)

Granskning av 191: grön (2279 passed 1 skipped, 5 commits på grenen, main orörd). Rest: granskning/191_kort.md visar 'STATUS PER BETECKNING (inga)' trots rubrikerna '## GN — ...' och 'Status: OK.' i rapporten. Orsak: scripts/granska_kort.py:_rubrik_status matchar bara r'^#+\s+([A-Z]+\d+)\b' (bokstäver + siffra); beteckningarna är numera bara bokstäver (GN, GO ...). Inom gränsen (verktyg). Allt på grenen natt/2026-10-19; ingen commit, merge eller push på main. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under GT, GU, GV, exakt de och inga andra.

## GT — baslinje på grenen
Baslinje enligt CLAUDE.md. Aktiv gren ska vara natt/2026-10-19 med HEAD 636fa9f = origin/natt/2026-10-19, och origin/main = 28137cb. Annars STOPP. Skriv BASLINJE.

## GU — rubrikmatchning för bokstavsbeteckningar
- _rubrik_status matchar både 'GN', 'AQ1' och 'X1' när beteckningen följs av ' — ' (t.ex. r'^#+\s+([A-Z]{1,3}\d*)\s+—'). Rubriker som '## FALLNA KOMMANDON', '## HEAD' och '## Förslag' räknas inte.
- Ny testfil tests/test_granska_kort_192.py: rapport med '## GN — rubrik' + 'Status: OK.' och '## GO — rubrik' + 'Status: OK' ger båda i STATUS PER BETECKNING; '## X1 — rubrik' fungerar som förut; '## HEAD' och '## FALLNA KOMMANDON' ger inget; rubrik i kodblock ignoreras fortfarande. Befintliga tester (även test_granska_kort_191.py) oförändrade och gröna.
- Kör granska_kort.py --session 191 --head-fore 28137cb --head-efter 636fa9f och visa att STATUS PER BETECKNING nu listar GN-GS.
Nyckelord: _rubrik_status.

## GV — svit och avslut
- Hela sviten på grenen: 2279 passed + nya, 1 skipped.
- Commit på grenen ('fix(session192,GU): STATUS PER BETECKNING for bokstavsbeteckningar'), push av grenen (git push origin natt/2026-10-19).
- STATUS.md på grenen: rubriken '## ⏳ Session 192 (2026-10-19) — ...' överst (gren natt/2026-10-19, ej ihopslagen); 'Senast uppdaterad: 2026-10-19 (session 192)'; test_docs_storlek passerar. Commit 'docs: uppdatera STATUS.md' och push av grenen.
- spegla_docs.py. Servern stoppad. granska.py --session 192 --bas 636fa9f sist, rapporten efter. VPS: ej kontrollerad (inga serverkommandon). Skriv ordet granska.
