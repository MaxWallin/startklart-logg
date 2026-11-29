# Session 331 — Steg 3 pa mobil: automatisk zoom runt eldstaden efter placering, knapp 'Visa hela huset'. Dagtid pa main. Ingen deploy.

Max 2026-10-30 13:40 i chatten: 'Godkanns' pa: steg 3 pa mobil zoomar automatiskt in pa ca 4 x 4 m runt eldstaden nar den placerats, med knapp 'Visa hela huset'; dra/vrid fungerar som forut; datorn oforandrad. Skal: pa iPhone (390 px) blir 1 m ca 15 px, sa A/B/C (329) inte far plats i sina skuggade omraden (output/e2e_329/liten_skala_10x14.png: A hamnar utanfor huset). Detta ersatter 'utan zoom' fran prototypen 2026-10-29 for mobil.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BK, BL, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md, docs/ref/frontend.md och output/korningar/319/, 320/ och 329/rapport.md forst. All korning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i JS/CSS/HTML med unicode-escapes, enkla citattecken. Hogst 60 rader per Write/Edit. Inget befintligt test andras, tas bort eller skippas; kravs det: STOPP efter BK, lista testet och raden. HELA SVITEN KORS INTE. Anvand aldrig ScheduleWakeup eller Monitor; avsluta ALDRIG turen medan nagot kor. Dod aldrig processer utanfor Playwrights egen Chromium. Backend, planritningens PDF, montorsflodet och rivningsflodet orörda. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Status OK bara nar det provats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fraga pa main. Avsluta utan fragor.

## BK — andring
git switch main, git pull --ff-only, HEAD = origin/main (visa). Krav output/ko/330/KLAR (annars STOPP, bara BL). Baslinje enligt CLAUDE.md. Visa hur eldScale, eldOffX/eldOffY, eldToCanvas och canvas-klick/drag (319) hanger ihop.
1. Zoomlage i static/js/eldstad.js: nar fonstret ar smalare an 768 px (matchMedia) och KUNDFLODE=1 och anvandaren placerar eldstaden (klick eller slapp efter drag) satts vyn till en 4,0 x 4,0 m ruta centrerad pa eldstaden (klampad mot byggnadens bounds + 1 m marginal), dvs eldScale och eldOffX/eldOffY raknas om. All ritning (byggnad, inre linje, eldstad, omraden A/B/C, kanda vaggar, matt) och klick/drag-omrakning anvander samma transform som idag, sa inget annat behover andras. Zoomen ar ett lage (t.ex. eldZoom = true) som bara slas pa av anvandarens placering — inte nar tester satter eldPlacement/eldScale direkt via evaluate — sa befintliga tester inte paverkas.
2. Knapp 'Visa hela huset' (btn-ghost, under/ovanfor canvasen, bara synlig i zoomlage) aterstaller hela-huset-vyn; ny placering i hela-huset-vyn zoomar in igen. Dra i zoomlaget flyttar eldstaden som forut; om den dras utanfor den zoomade rutan foljer rutan med (centrera om vid slapp). Vrid och fragorna A/B/C oforandrade.
3. Skalstock och 'N'-pil (finns idag) ska stamma i zoomlaget; matten pa skarmen (t.ex. hela husets 10,6 m / 13,7 m) doljs eller ritas bara nar de ryms.
4. Med zoom ska bokstaverna A/B/C hamna INUTI sina skuggade omraden (329:s regel galler fortfarande) — kontrollera i bilderna.
5. Dator (>= 768 px): exakt som idag.
Nya tester i tests/test_mobilzoom_331.py (Playwright, lokal server): (a) 390x844: klick pa canvasen i en 10 x 14 m-byggnad (stubbat som i test_iphone_steg3_329.py) -> eldZoom true, 1 m >= 50 px, knappen 'Visa hela huset' synlig; varje .eld-zbl:s mittpunkt ligger i sitt omrades polygon och overlappar inte .eld-eldbl; (b) klick pa 'Visa hela huset' -> hela byggnaden syns (alla horn inom canvasen), knappen dold; (c) 1280x800: samma klick -> ingen zoom, ingen knapp; (d) drag i zoomlaget flyttar eldPlacement (meter) i ratt riktning.
Bilder: 390x844-skarmbilder till output/e2e_331/ for: liten skala 10x14 nara vagg (zoomat), samma efter 'Visa hela huset', 12x9 mitt i rummet (zoomat), horn (zoomat). Oppna dem med Read och beskriv: A/B/C i sina skuggade omraden, flamman, att omradena syns tydligt.
Berorda tester: test_mobilzoom_331.py, test_iphone_steg3_329.py, test_rattning_320.py, test_placering_zoner_ui_319.py, test_dolj_vaggruta_324.py, test_frontend_kontrakt.py, test_frontend_eldstad_behavior.py, test_docs_storlek.py -q -rs. Mal 0 failed, 0 skipped. Skriv BASLINJE.
Nyckelord: BASLINJE.

## BL — avslut
STATUS.md: '## Session 331 (2026-10-30) — Mobilzoom i steg 3' overst, 'Senast uppdaterad: 2026-10-30 (session 331)', under 20000 byte (flytta aldsta sessionen till docs/status_arkiv.md vid behov). Commit 'feat(session331): mobilzoom runt eldstaden i steg 3' + push main. spegla_docs.py. Servern stoppad. granska.py --session 331 --bas <HEAD vid start> sist; rapporten aven till output/korningar/331/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
