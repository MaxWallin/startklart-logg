# Session 367 — Raden 'Yttervägg inom 1 m: ...' mats som pilen (kortaste avstand fran eldstadens rektangel). Dagtid pa main. Ingen deploy.

Bakgrund: 365 visade pil '0,0 m'/'0,0 m' men raden 'bakom 5 cm; vänster 28 cm' (eldstaden draggad till horn), och pil '0,6 m' mot raden 'bakom 66 cm'. 366 (output/spec/366_kartlaggning_resultat.md, punkt 2) visade orsaken: pilen mats fran narmaste punkt pa rektangeln (ofta ett horn, tva_narmasta_m / eldTvaNarmastaVaggar), raden fran sidans mittpunkt rakt ut (tre_avstand_m / eldFyraAvstand / eldStralavstand / _eldByggKandText). Max 2026-11-02 (alt 1): pilarna och raden mats fran eldstadens kant, samma matt. Claude 2026-11-03 (inom granserna, rattning): raden ska anvanda PILENS matning, eftersom det kortaste avstandet ar det som galler mot tillverkarens skyddsavstand. Avrundning: pilen som i dag hela dm NEDAT ('0,6 m'), raden hela cm NEDAT ('66 cm'); 0,665 m -> '0,6 m' och '66 cm'. Inget annat beteende andras. Materialfragan behalls.

Las om den har filen efter varje kontextsammanfattning. Rapportera under FY, FZ, GA, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md, output/spec/366_kartlaggning_resultat.md (punkt 2), output/korningar/363/rapport.md och output/korningar/365/rapport.md forst. All korning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i Python, enkla citattecken, unicode-escapes for a/a/o. Hogst 60 rader per Write/Edit. kundguide_layout.py och data/byggr/*.json andras inte. Tillatna testandringar (bara nya forvantade varden for samma matning, samma avsikt i ovrigt; inga borttagna kontroller, inga nya skip): tests/test_placering_zoner_319.py, tests/test_pilar_kant_363.py, tests/test_steg3_355.py, tests/test_innervagg_etikett_361.py, tests/test_planritning_pilar_355.py. Grep forst i tests/ efter tre_avstand_m, stralavstand_m, eldFyraAvstand, eldStralavstand, _eldByggKandText, 'Yttervägg inom 1 m' (aven unicode-escape) och visa traffarna; kraver en annan testfil andring: STOPP och lista. Kor test_frontend_kontrakt.py. Hela sviten kors INTE. Ingen deploy, inga mejl, inga kommandon mot startklart.ai, mot Neon bara SELECT. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Dod aldrig processer utanfor Playwrights egen Chromium. Egna hjalpskript under output/e2e_367/. Status OK bara nar det provats, exakt 'Status: OK'. Commit och push utan fraga pa main. Avsluta utan fragor.

## FY — samma matning
git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md.
1. Per sida (bakom/framfor/vanster/hoger) i raden: avstand = kortaste avstandet fran eldstadens rektangel (med rotation) till det vaggsegment av innerlinjen som sidan vetter mot (samma segment som stralen fran sidan traffar i dag), beraknat med samma funktion som pilen (_rect_till_segment i Python, _eldRektTillSegment i JS). Raden visar sidor med <= 1,00 m som i dag, cm nedat.
2. Samma regel i JS (skarm) och Python (PDF-raden och server). Ovriga regler som anvander raden/sidans avstand (ingen innervaggsfraga vid yttervägg <= 1 m, dolda hall i innervaggsfragan, omrade A) anvander samma nya matning; visa var de raknas.
3. Invid vagg: pil '0,0 m' och raden '0 cm'. Inga negativa varden.
Skriv SAMMA.
Nyckelord: SAMMA.

## FZ — tester och bilder
Nya tester tests/test_rad_som_pil_367.py (server + Playwright 390x844 och 1280x900, lokal server): 365:s draggade horn-placering i 0160 LAHÄLL 12:9 -> pilar '0,0 m' och raden med '0 cm' for samma vaggar; eldstad 0,665 m fran vastra vaggen -> pil '0,6 m' och raden '66 cm'; roterad eldstad (Vrid 90) -> pil och rad samma vagg samma avstand (cm/dm nedat); UI = PDF-raden for samma placering. Berorda tester med lokal server, -q -rs: test_rad_som_pil_367.py, de fem tillatna, test_ingen_fraga_vid_yttervagg_332.py, test_ingen_fraga_vid_yttervagg_ui_332.py, test_innervagg_356.py, test_innervagg_server_356.py, test_mobilzoom_331.py, test_iphone_steg3_329.py, test_frontend_kontrakt.py, test_docs_storlek.py. Mal 0 failed, 0 nya skip. PDF-bilder ENDAST via POST /api/generate/eldstad (zip -> 2_Planritning.pdf -> PyMuPDF). Bilder output/e2e_367/: steg3_horn_iphone.png, steg3_vast_dator.png, plan_horn.png; oppna med Read och beskriv allt, aven det som ser fel ut.
Skriv BILDER.
Nyckelord: BILDER.

## GA — avslut
STATUS.md: '## Session 367 (2026-11-03) — Raden mäts som pilen' overst, 'Senast uppdaterad: 2026-11-03 (session 367)', under 20000 byte. Commit 'fix(session367): raden mats som pilen' + push main. spegla_docs.py. Servern stoppad. granska.py --session 367 --bas <HEAD vid start, alla 40 tecken> sist; rapporten aven till output/korningar/367/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
