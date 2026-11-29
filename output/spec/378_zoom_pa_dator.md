# Session 378 — Max 2026-11-03: steg 3 pa dator far samma inzoomning som pa iPhone. Dagtid pa main. Ingen deploy.

Max 2026-11-03 punkt 4 (teständringar Godkanns): 'gör samma inzoomning på dator som på iphone. det är för smått på datorn.' I dag ar mobilzoomen (331) villkorad med _eldMobil() (static/js/eldstad.js ca 538-575, klickhanterare ca 657-663). Pa dator (KUNDFLODE=1) ska: placering av eldstaden, klick pa eldstaden eller det markerade omradet zooma in som pa iPhone, och 'Zooma ut' visa hela huset. Zoomnivan ska ge minst samma skala (px per meter) som iPhone-zoomen; overlayn (368) ska stamma i zoomat lage. Behov av storre canvas pa dator: prova forst utan att andra ELD_CV_W/H; ar resultatet fortfarande for smatt (eldstaden < 40 px bred pa 1440x900) far .floorplan-wrap max-width och canvasens visade storlek okas (inte den interna upplosningen) — redovisa matt fore/efter. Montorsflodet (KUNDFLODE=0) oforandrat. Bygger pa 377 (main). Se 375_kartlaggning_resultat.md punkt 4.

Las om den har filen efter varje kontextsammanfattning. Rapportera under HJ, HK, HL, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md och output/spec/375_kartlaggning_resultat.md forst. All korning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i Python, enkla citattecken, unicode-escapes for a/a/o. Hogst 60 rader per Write/Edit. kundguide_layout.py och data/byggr/*.json andras inte. Montorsflodet (KUNDFLODE=0) oforandrat. Kor test_frontend_kontrakt.py. Hela sviten kors INTE. Ingen deploy, inga mejl, inga kommandon mot startklart.ai, mot Neon bara SELECT. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Dod aldrig processer utanfor Playwrights egen Chromium. Status OK bara nar det provats, exakt 'Status: OK'. Commit och push utan fraga pa main. Avsluta utan fragor. Bilder: oppna med Read och beskriv allt, aven det som ser fel ut; PDF-bilder ENDAST via POST /api/generate/eldstad (zip -> PyMuPDF). Tillatna testandringar (bara for att forvanta zoom aven pa dator; inga borttagna kontroller, inga nya skip): tests/test_mobilzoom_331.py, tests/test_steg3_355.py, tests/test_steg3_dator_overlay_368.py. Grep forst i tests/ efter _eldMobil, eldZoom, eld-zoom-ut, 'Zooma ut' och visa traffarna; kraver en annan testfil andring: STOPP och lista. Egna hjalpskript under output/e2e_378/.

## HJ — zoom pa dator
git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Bygg enligt ovan. Visa px per meter och eldstadens bredd i px pa 1440x900, 1280x900 och 390x844, utzoomat och inzoomat.
Nyckelord: ZOOM.

## HK — tester och bilder
Nya tester tests/test_zoom_dator_378.py (Playwright, lokal server, KUNDFLODE=1): 1440x900 och 1280x900 — placering zoomar in, knappen 'Zooma ut' syns och visar hela huset, klick pa eldstaden zoomar in igen; flamman pa eldstaden (<= 2 px) och pil-etiketter inom canvas i zoomat lage; 390x844 som i dag. Berorda tester, -q -rs: test_zoom_dator_378.py, de tre tillatna, test_ingen_a_377.py, test_justeringar_376.py, test_etiketter_overlapp_362.py, test_iphone_steg3_329.py, test_pil_innervagg_369.py, test_rad_som_pil_367.py, test_innervagg_356.py, test_frontend_kontrakt.py, test_docs_storlek.py. Mal 0 failed, inga fler skip an fore. Bilder output/e2e_378/: dator_1440_utzoomat.png, dator_1440_inzoomat.png, dator_1440_inzoomat_innervagg.png (Ja + Framför + Vänster), iphone_inzoomat.png.
Nyckelord: BILDER.

## HL — avslut
STATUS.md: '## Session 378 (2026-11-03) — Inzoomning på dator' overst, 'Senast uppdaterad: 2026-11-03 (session 378)', under 20000 byte. Commit 'feat(session378): zoom pa dator' + push main. spegla_docs.py. Servern stoppad. granska.py --session 378 --bas <HEAD vid start, alla 40 tecken> sist; rapporten aven till output/korningar/378/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
