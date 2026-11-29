# Session 398 — Testrattning efter STOPP i deploy 397: fyra tester lasar data/beteende som andrats av Max godkanda beslut. Dagtid pa main. Ingen deploy, ingen produktkod andras.

Deploy 397 stoppade ratt i sviten (4 failed, 3138 passed, 9 skipped; output/korningar/397/rapport.md):
1. tests/test_faktaruta_rokror_387.py::test_c_contura_i51_uppgift_saknas_och_falt_synligt
2. tests/test_rokror_stos150_282.py::test_4_i51_utan_registervarde_visar_tomt_falt_och_uppgift_saknas
3. tests/test_rokror_forifyllning_211.py::test_i51_utan_registervarde_visar_tomt_falt_och_uppgift_saknas
   Orsak 1-3: testerna anvander Contura i51 som 'modell utan rokrorsdiameter', men i51 fick 150 mm i session 392 (Max fraga 10). Forvantan ('uppgift saknas' + synligt falt for en modell UTAN varde) ar oforandrad — bara valet av modell ar fel.
4. tests/test_startsida_198.py::test_exakt_fem_blurrade_rutor_ingen_riva — forvantar 5 'Kommer snart'-kort; Max 2026-11-04 17:10 tog bort 'Bygga nytt' (teständringar for de fyra andringarna Godkanns). Ny forvantan: exakt 4 (Bygga till eller ändra, Installationer, Vatten & Avlopp, Mark & Tomt) och ingen 'Bygga nytt'.

Las om den har filen efter varje kontextsammanfattning. Rapportera under KB, KC, KD, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md och output/korningar/397/rapport.md forst. All korning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Hogst 60 rader per Write/Edit. Andra BARA de fyra testfunktionerna ovan (och hjalpfunktioner i samma filer som bara de anvander), med Edit-verktyget; inga andra tester andras, tas bort eller skippas; ingen produktkod andras. Mot Neon bara SELECT. Ingen deploy, inga mejl, inget mot startklart.ai eller servern. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background; avsluta aldrig turen medan nagot kor. Status OK bara nar det provats, exakt 'Status: OK'. Commit och push utan fraga pa main. Avsluta utan fragor.

## KB — baslinje och grep
git switch main, git pull --ff-only, HEAD = origin/main (visa alla 40 tecken). Baslinje enligt CLAUDE.md. grep i tests/ efter ALLA andra stallen som anvander i51 som modell utan varde, 'saknar_rokror', 'Bygga nytt', 'bygga_nytt', antal blurrade/Kommer snart-kort och 'Hall' — redovisa; finns fler som faller av samma orsak: lista dem (rattas INTE har, AVVIKELSE). Skriv BASLINJE.
Nyckelord: BASLINJE.

## KC — rattning
Test 1-3: valj modellen utan rokrorsdiameter DYNAMISKT (forsta verifierade Contura-modellen dar modell-API:t ger rokror_diameter_mm None, via samma lokala server), sa att framtida datainlasningar inte bryter testet; finns ingen sadan modell: mocka modell-API:t (page.route fulfill) med en modell utan varde. Forvantan oforandrad. Test 4: exakt 4 blurrade kort, namnen ovan, ingen 'Bygga nytt' och ingen 'Riva'. Kor de tre/fyra filerna i sin helhet + test_fyra_andringar_396.py + test_docs_storlek med lokal server (bash scripts/k.sh bash scripts/server.sh start|stop). Redovisa gammal och ny forvantan for varje andrat test. Nyckelord: i51.

## KD — avslut
STATUS.md '## Session 398 (2026-11-04) — Testrättning efter deploy 397' overst, 'Senast uppdaterad: 2026-11-04 (session 398)', under 20000 byte; test_docs_storlek passerar. Commit + push main. spegla_docs.py. Servern stoppad. granska.py --session 398 --bas <HEAD fran KB, alla 40 tecken> sist; rapporten aven till output/korningar/398/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
