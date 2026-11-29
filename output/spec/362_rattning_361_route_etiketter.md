# Session 362 — Foljd pa 361: planritningar granskade genom routen och etiketter som krockar pa iPhone. Dagtid pa main. Ingen deploy.

Claudes granskning av 361 (main 88af5cb):
(1) output/e2e_361/planritning_0160.png ar renderad med ett direktskript (axlar med metertal, titel '0160 -:-') och visar eldstaden, omrade A och innervaggarna UTANFOR byggnaden (vaster om ytterväggen) — rapporten namnde inte det. Bilder ska tas fran planritningen i zip:en som /api/generate/eldstad ger (lokal server, samma falt som e2e_prod.py), inte fran direktanrop (lardom 2026-10-24). Avgor om (1) ar ett fel i bilder.py (fel koordinatsystem) eller i planritning_inomhus.py.
(2) output/e2e_361/steg3_ja_iphone.png (oinzoomat, 390 px): etiketterna 'Innervägg' och 'vägg' ligger over varandra och over pil-etiketterna '0,5 m'; texten klipps.

Las om den har filen efter varje kontextsammanfattning. Rapportera under FI, FJ, FK, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md, output/korningar/361/rapport.md och output/spec/361_rattning_innervagg_etiketter.md forst. All korning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i Python, enkla citattecken, unicode-escapes. Hogst 60 rader per Write/Edit. Inga befintliga tester andras eller skippas (tests/test_innervagg_etikett_361.py far utokas, inte forsvagas); kraver en rattning andring av ett annat befintligt test: hoppa over den, lista testet. Kor test_frontend_kontrakt.py om eldstad.js andras. Hela sviten kors INTE. Ingen deploy, inga mejl, inga kommandon mot startklart.ai, mot Neon bara SELECT. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Dod aldrig processer utanfor Playwrights egen Chromium. Egna hjalpskript under output/e2e_362/. Status OK bara nar det provats, exakt 'Status: OK'. Commit och push utan fraga pa main. Avsluta utan fragor.

## FI — planritning genom routen
git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Lokal server. Generera via POST /api/generate/eldstad (som e2e_prod.py / output/e2e_356/api_test.py, med building_lat/lon fran fastighetssoket och placement inne i byggnaden) for 0160 LAHÄLL 12:9 med tva placeringar (nara vastra ytterväggen som i 360, och mitt i rummet), innervagg ja + framfor,vanster + brannbar ja, samt 0117 MARGRETELUND 13:4 mitt i rummet. Ta 2_Planritning.pdf ur zip:en, rendera med PyMuPDF till output/e2e_362/plan_*.png. Kontrollera och skriv ut: eldstaden, omrade A och innervaggarna ligger inom byggnaden; inga axlar; titel med fastighetsbeteckning; ingen overlapp mellan innervaggsraden, legenden, 'A', rumsnamnet och pil-etiketterna (bounding boxes via get_text('dict') + ritade objekt). Hittas ett fel i planritning_inomhus.py: ratta det. Ar felet bara i 361:s bilder.py: skriv det.
Skriv ROUTE.
Nyckelord: ROUTE.

## FJ — etiketter pa iPhone
Steg 3 oinzoomat pa 390x844: etiketter ('Innervägg', pil-etiketter, 'A') far inte overlappa varandra eller klippas. Forslag (valj det enklaste som haller): visa 'Innervägg'-etiketterna bara inzoomat (linjerna syns alltid), eller flytta/forkorta sa att de inte krockar. Inzoomat och pa dator ska alla etiketter synas. Nya tester i tests/test_innervagg_etikett_361.py eller ny fil: parvis ingen overlapp (getBoundingClientRect) mellan alla synliga etiketter i #eld-cv-overlay (eller motsvarande) for placeringen nara vastra vaggen och mitt i rummet, 390x844 oinzoomat och inzoomat samt 1280x900. Berorda tester med lokal server, -q -rs: test_innervagg_etikett_361.py, test_innervagg_356.py, test_innervagg_server_356.py, test_planritning_pilar_355.py, test_steg3_355.py, test_iphone_steg3_329.py, test_mobilzoom_331.py, test_frontend_kontrakt.py, test_docs_storlek.py (+ nya). Mal 0 failed, 0 nya skip. Bilder output/e2e_362/steg3_vast_iphone.png, steg3_vast_zoom_iphone.png, steg3_mitt_iphone.png; oppna alla bilder (aven plan_*.png) med Read och beskriv dem — inklusive allt som ser fel ut.
Skriv ETIKETTER.
Nyckelord: ETIKETTER.

## FK — avslut
STATUS.md: '## Session 362 (2026-11-02) — Planritning genom routen och etiketter på iPhone' overst, 'Senast uppdaterad: 2026-11-02 (session 362)', under 20000 byte. Commit 'fix(session362): planritning via route och etiketter' + push main. spegla_docs.py. Servern stoppad. granska.py --session 362 --bas <HEAD vid start, alla 40 tecken> sist; rapporten aven till output/korningar/362/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
