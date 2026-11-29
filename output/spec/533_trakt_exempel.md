# Session 533 — Exempeltext i traktfaltet: 't.ex. STOCKHOLM' -> 't.ex. BRYGGAN'. Max 2026-11-14 12:45: 'exempeltrakten nar man soker pa en fastighet ar T.ex. Stockholm. Det ar kommunen. Andra till nagot generiskt, typ Bryggan.' Pa main. Ingen deploy.

Rapportera under AEM, AEN, AEO, exakt de och inga andra.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash. Bara placeholder-/exempeltexter for trakt andras: static/ (html/js), index.html ?v= hojs enligt test_cacheversion_519. Ingen logik andras. Befintliga tester som kontrollerar den gamla exempeltexten far andras (Max beslut) och redovisas med fil, rad, fore/efter; andra tester andras inte.
- HELA SVITEN KORS INTE.

## AEM — andring
Krav output/ko/532/KLAR eller AVBRUTEN. git switch main, git pull --ff-only, HEAD = origin/main (40 tecken).
grep -rn -i 'stockholm' static/ startklart/ (redovisa alla traffar). Andra ALLA exempeltexter for traktfaltet i alla floden (eldstad, rivning, ovriga) till 't.ex. BRYGGAN' (samma versaler/format som i dag). Traffar som inte ar exempeltext for trakt (t.ex. kommunlistor, koordinatsystem) rors inte — lista dem.
Ny tests/test_trakt_exempel_533.py: ingen placeholder for trakt innehaller 'STOCKHOLM' (case-insensitive) i static/; minst en innehaller 'BRYGGAN'; Playwright KUNDFLODE=1 iphone: steg 1 traktfaltets placeholder = 't.ex. BRYGGAN' (mocka unpkg/OSM som test_steg4_rader_414). Kor test_trakt_exempel_533, test_frontend_sektioner, test_frontend_kontrakt, test_cacheversion_519, test_docs_storlek + de tester du andrat. 0 failed, inga nya skipped.
Bild: steg 1 iphone via riktigt flode till output/e2e_533/steg1_iphone.png. Oppna och beskriv.
Nyckelord: BRYGGAN.

## AEN — dokument
STATUS.md '## Session 533 (2026-11-14) — Exempeltrakt BRYGGAN' overst, 'Senast uppdaterad: 2026-11-14 (session 533)', under 20000 byte; test_docs_storlek.
Nyckelord: STATUS.

## AEO — avslut
Commit + push main. spegla_docs.py. Servern stoppad. granska.py --session 533 --bas <HEAD fran AEM, 40 tecken> sist; rapporten aven till output/korningar/533/rapport.md. Skriv ordet granska.
Nyckelord: granska.
