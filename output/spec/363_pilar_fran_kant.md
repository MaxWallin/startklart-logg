# Session 363 — Avstandspilarna mats fran eldstadens kant (Max 2026-11-02, alt 1), samma bas som raden 'Yttervägg inom 1 m: bakom X cm'. Dagtid pa main. Ingen deploy.

Max 2026-11-02: 'Pilarna mats ocksa fran eldstadens kant' — tillverkarnas skyddsavstand anges fran eldstadens kant, och pilen ska visa samma matt som raden 'bakom 66 cm'. I dag (355) mats pilarna fran eldstadens mitt (eldTvaNarmastaVaggar i eldstad.js, tva_narmasta_m/pil_text_m i startklart/rules/placering_zoner.py); 361 forklarade skillnaden (0,66 m + halva djupet = 0,9 m). Bygger pa 362 (main).

Las om den har filen efter varje kontextsammanfattning. Rapportera under FL, FM, FN, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md, output/korningar/361/rapport.md, output/korningar/362/rapport.md och output/spec/355_steg3_innerlinje_pilar_klickzoom.md forst. All korning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i Python, enkla citattecken, unicode-escapes. Hogst 60 rader per Write/Edit. kundguide_layout.py och data/byggr/*.json andras inte. Tillatna testandringar (bara for att forvanta kant-matning i stallet for mitt-matning, samma avsikt i ovrigt; inga borttagna kontroller, inga nya skip): tests/test_planritning_pilar_355.py, tests/test_steg3_355.py, tests/test_innervagg_etikett_361.py, tests/test_inre_linje_ui_339.py, tests/test_inre_linje_server_339.py. Grep forst i tests/ efter tva_narmasta_m, pil_text_m, eldTvaNarmastaVaggar, eldPilText, '0,0 m' och visa traffarna; kraver en annan testfil andring: STOPP och lista. Kor test_frontend_kontrakt.py. Hela sviten kors INTE. Ingen deploy, inga mejl, inga kommandon mot startklart.ai, mot Neon bara SELECT. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Dod aldrig processer utanfor Playwrights egen Chromium. Egna hjalpskript under output/e2e_363/. Status OK bara nar det provats, exakt 'Status: OK'. Commit och push utan fraga pa main. Avsluta utan fragor.

## FL — kant-matning
git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md.
1. Pilarnas avstand = kortaste avstandet fran eldstadens rektangel (med rotation, samma matt som i dag ritas) till ytterväggens insida, per vaggsegment; de tva narmaste segmenten som i dag. Pilen ritas fran narmaste punkt pa eldstadens kant vinkelratt mot vaggen. Etikett som i dag: hela decimeter nedat, '0,5 m'; invid = '0,0 m'. Samma funktion/regel i JS (skarm) och Python (PDF) — samma tva varden for samma placering.
2. Raden 'Yttervägg inom 1 m: <sida> X cm' och pilen mot samma vagg ska ge samma avstand (cm mot dm nedat). Anvand samma berakning om de i dag skiljer sig (visa vilken funktion raden anvander).
3. Placeringen klampas sa att eldstadens rektangel (inte bara mitten) hålls innanfor innerlinjen, i UI (drag/klick) och i serverns klampa_till_inre — eldstaden stannar med kanten mot den streckade linjen (Max punkt 6). Invid vagg -> '0,0 m' och ingen negativ siffra.
4. Ovriga regler som bygger pa avstand (ingen innervaggsfraga vid yttervägg <= 1 m, dolda hall i innervaggsfragan, omrade A) ska anvanda samma kant-matt; visa var de raknas och att de stammer.
Skriv KANT.
Nyckelord: KANT.

## FM — tester och bilder
Nya tester tests/test_pilar_kant_363.py (server + Playwright 390x844 och 1280x900, lokal server): eldstad 0,66 m fran vastra vaggen (kant) -> pil '0,6 m' och raden '66 cm'; eldstad mitt i 0160 LAHÄLL 12:9 -> UI och PDF samma tva varden; roterad eldstad (Vrid 90) -> varden andras enligt kanten; drag mot vaggen -> kanten stannar vid linjen, '0,0 m', inga negativa; 0117 MARGRETELUND 13:4 UI = PDF. Berorda tester med lokal server, -q -rs: test_pilar_kant_363.py, de fem tillatna, test_innervagg_356.py, test_innervagg_server_356.py, test_ingen_fraga_vid_yttervagg_332.py, test_ingen_fraga_vid_yttervagg_ui_332.py, test_mobilzoom_331.py, test_iphone_steg3_329.py, test_frontend_kontrakt.py, test_docs_storlek.py. Mal 0 failed, 0 nya skip. PDF-bilder ENDAST via POST /api/generate/eldstad (zip -> 2_Planritning.pdf -> PyMuPDF), aldrig direktskript. Bilder output/e2e_363/: steg3_vast_iphone.png, steg3_mitt_dator.png, plan_vast.png, plan_mitt.png; oppna med Read och beskriv allt, aven det som ser fel ut.
Skriv BILDER.
Nyckelord: BILDER.

## FN — avslut
STATUS.md: '## Session 363 (2026-11-02) — Avståndspilarna mäts från eldstadens kant' overst, 'Senast uppdaterad: 2026-11-02 (session 363)', under 20000 byte. Commit 'feat(session363): pilar fran eldstadens kant' + push main. spegla_docs.py. Servern stoppad. granska.py --session 363 --bas <HEAD vid start, alla 40 tecken> sist; rapporten aven till output/korningar/363/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
