# Session 361 — Rattningar efter produktionskontrollen 360 (bilder output/e2e_prod_360/extra/): etiketter och overlapp i steg 3 och planritningens PDF. Dagtid pa main. Ingen deploy.

Fynd i produktion 31a1a7b (Claude las bilderna 2026-11-02):
(a) steg3_ja_iphone.png (0160 LAHÄLL 12:9, Ja + Framför + Vänster): etiketterna 'Innervägg' ritas tva ganger uppe till vanster i canvasen (x nara 0, utanfor byggnaden), inte vid de lila linjerna; linjerna syns knappt i oinzoomad vy.
(b) planritning_0160.png: raden 'Innervägg inom 1 m från eldstaden: framför, vänster (brännbar).' ligger under legendrutan (Ytterväggens insida / Brandavstånd 500 mm) — '(brännbar)' doljs.
(c) planritning_0160.png: bokstaven 'A' ligger an i rumsnamnet 'VARDAGSRUM'.
(d) Steg 3 visar 'Yttervägg inom 1 m: bakom 66 cm' medan PDF:en har pilen '0,9 m' mot samma vagg och skarmen pilen '2,0 m' + en kort pil utan synlig etikett — kontrollera att skarm och PDF visar samma tva varden for samma placering, och att '66 cm'-raden och pilen avser samma matning (eldstadens kant mot ytterväggens insida). Ar de olika matningar: redovisa vilka, rätta inte matningsregeln (Max beslut), bara visningen om den ar fel.

Las om den har filen efter varje kontextsammanfattning. Rapportera under FF, FG, FH, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md, output/korningar/360/rapport.md och output/spec/356_ett_omrade_innervagg.md forst. All korning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i Python, enkla citattecken, unicode-escapes. Hogst 60 rader per Write/Edit. kundguide_layout.py och data/byggr/*.json andras inte. Inga testandringar (inga befintliga tester far andras eller skippas); kraver en rattning att ett befintligt test andras: hoppa over just den rattningen, lista testet och ga vidare. Nya tester ska laggas till. Kor test_frontend_kontrakt.py om eldstad.js andras. Hela sviten kors INTE. Ingen deploy, inga mejl, inga kommandon mot startklart.ai, mot Neon bara SELECT. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Dod aldrig processer utanfor Playwrights egen Chromium. Egna hjalpskript under output/e2e_361/. Status OK bara nar det provats, exakt 'Status: OK'. Commit och push utan fraga pa main. Avsluta utan fragor.

## FF — rattningar
git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Aterskapa forst (a)-(d) lokalt med 0160 LAHÄLL 12:9 och samma placering som 360 (eldstaden nara vastra ytterväggen, 'bakom 66 cm'), Ja + Framför + Vänster + brannbar Ja, och visa bilderna fore.
(a) Etiketten 'Innervägg' ritas vid sin linje (mitt pa linjen, forskjuten utat fran eldstaden), aldrig utanfor byggnaden eller canvasen; linjerna tydliga aven oinzoomat (samma tjocklek som i PDF:en i proportion).
(b) Raden om innervagg och legendrutan far inte overlappa (flytta legenden eller raden, t.ex. raden under ritningen).
(c) Bokstaven 'A' och rumsnamnet far inte overlappa (rumsnamnet placeras dar inget annat ligger).
(d) Som ovan.
Skriv RATTAT.
Nyckelord: RATTAT.

## FG — tester och bilder
Nya tester tests/test_innervagg_etikett_361.py: canvas — varje 'Innervägg'-etikett ligger inom 40 px fran sin linjes mittpunkt och inom byggnadens bounding box (390x844 och 1280x900); PDF — bounding boxes (PyMuPDF get_text('dict')) for innervaggsraden, legendens texter, 'A' och rumsnamnet overlappar inte, for tva placeringar (0160 nara vastra vaggen och mitt i rummet) och for 0117 MARGRETELUND 13:4; (d) skarm och PDF samma tva pilvarden. Berorda tester med lokal server, -q -rs: test_innervagg_etikett_361.py, test_innervagg_356.py, test_innervagg_server_356.py, test_planritning_pilar_355.py, test_steg3_355.py, test_iphone_steg3_329.py, test_mobilzoom_331.py, test_frontend_kontrakt.py, test_docs_storlek.py. Mal 0 failed, 0 nya skip. Bilder efter till output/e2e_361/ (steg3_ja_iphone.png, planritning_0160.png, planritning_0160_mitt.png), oppna med Read och beskriv; kontrollera sjalv att inget overlappar.
Skriv BILDER.
Nyckelord: BILDER.

## FH — avslut
STATUS.md: '## Session 361 (2026-11-02) — Etiketter och överlapp i steg 3 och planritningen' overst, 'Senast uppdaterad: 2026-11-02 (session 361)', under 20000 byte. Commit 'fix(session361): innervaggsetiketter och overlapp' + push main. spegla_docs.py. Servern stoppad. granska.py --session 361 --bas <HEAD vid start, alla 40 tecken> sist; rapporten aven till output/korningar/361/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
