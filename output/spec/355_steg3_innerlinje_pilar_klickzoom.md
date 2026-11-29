# Session 355 — Max justeringar 2026-11-01, del C: punkt 6 (eldstaden stannar vid innerlinjen), 7 (avstandspilar till tva vaggar i stallet for 'Avstand till vagg'), 10 (klick pa eldstaden/omradet zoomar in). Dagtid pa main. Ingen deploy.

Max 2026-11-01. Kartlaggning: output/spec/352_kartlaggning_resultat.md avsnitten Punkt 6, 7, 10 och Session C (las hela). Bygger pa 353 + 354 (main). Punkt 8 (ett omrade + innervaggsfraga) gors INTE har (session 356) — A/B/C-omradena och fragorna lamnas som de ar.

Las om den har filen efter varje kontextsammanfattning. Rapportera under EG, EH, EI, EJ, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md och 352_kartlaggning_resultat.md forst. All korning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i Python, enkla citattecken, unicode-escapes; nya kundtexter med å/ä/ö och testa stavningen. Hogst 60 rader per Write/Edit. kundguide_layout.py och data/byggr/*.json andras inte. Rivningsflodet oforandrat. Tillatna testandringar (bara dessa, samma avsikt eller det nya beteendet Max bestamt; inga borttagna kontroller utan ersattning, inga nya skip): tests/test_inre_linje_ui_339.py, tests/test_mobilzoom_331.py, tests/test_placering_zoner_319.py, tests/test_placering_zoner_ui_319.py, tests/test_iphone_steg3_329.py, tests/test_steg3_nara_yttervagg.py. Kraver annan testfil andring: STOPP och lista (grep efter id/text/funktionsnamn i tests/ forst, t.ex. fp-dist, _bygg_textrad, _rita_kand_vagg, 'Avst'). Kor test_frontend_kontrakt.py (eldstad.js andras). Hela sviten kors INTE. Ingen deploy, inga mejl, inga kommandon mot startklart.ai, mot Neon bara SELECT. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Dod aldrig processer utanfor Playwrights egen Chromium. Egna hjalpskript under output/e2e_355/. Status OK bara nar det provats, exakt 'Status: OK'. Commit och push utan fraga pa main. Avsluta utan fragor.

## EG — punkt 6 och 10
git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md.
Punkt 6: i steg 3 kan eldstaden varken klickas eller dras utanfor den streckade innerlinjen (ytterväggens insida, eldInnerCoords): under draget klampas positionen till narmaste punkt innanfor innerlinjen (eldSnapTillInre) sa att eldstaden stannar dar och glider langs linjen. Samma for klick. Serverns klamp (placering_zoner.klampa_till_inre) oforandrad.
Punkt 10: pa mobil (_eldMobil) nar eldstaden ar placerad och vyn inte ar inzoomad: ett klick (inte drag) var som helst pa eldstaden eller inom det markerade omradet runt den zoomar in kring eldstaden (_eldZoomVid) utan att flytta den. Klick utanfor omradet placerar som i dag. Pa dator oforandrat.
Rattning fran 354 (steg 1): kortet 'Vald byggnad' i eldstadsflodet visar rivningens symboler (kranikon till vanster, rod varningsikon till hoger, rosa/rod ruta) — i eldstadsflodet ska kortet vara neutralt (samma blå/gra stil som ovriga infokort, husikon eller ingen ikon, ingen varningsikon); rivningens kort oforandrat. Kontrollera ocksa att kartans hjalptext stammer med hur byggnaderna faktiskt ritas i eldstadsflodet (farg). Bilden output/e2e_355/steg1_kort_iphone.png.
Skriv INNERLINJE.
Nyckelord: INNERLINJE.

## EH — punkt 7
Steg 3 (skarm): texten 'Avstånd till vägg: ...' i #eld-cv-hint tas bort (elementet behalls for placeringsinstruktionen). I stallet ritas ALLTID tva mattpilar fran eldstaden till de tva narmaste vaggarna (innerlinjen = ytterväggens insida, samma matning som i dag), tva olika vaggsegment, med etikett i hela decimeter, format '0,5 m' (decimalkomma, mellanslag fore m; avrunda NEDAT till hel decimeter sa att avstandet aldrig overskattas; invid vagg = '0,0 m'). Pilar och etiketter far inte overlappa eldstadens symbol eller varandra (testa med bounding boxes), och ska synas aven inzoomat pa iPhone.
Planritningens PDF (startklart/generators/planritning_inomhus.py): textraden (_bygg_textrad) tas bort; samma tva pilar med samma etiketter som pa skarmen (samma vaggar, samma varden — server och UI ska ge samma tva varden, testa). _rita_kand_vagg-etiketter i cm byts till samma format. Text i planritningen far inte overlappa (get_window_extent-test).
Skriv PILAR.
Nyckelord: PILAR.

## EI — tester och bilder
Nya tester tests/test_steg3_355.py (Playwright, 1280x900 och 390x844, lokal server) och tests/test_planritning_pilar_355.py (server/PDF): drag mot ytterväggen stannar innanfor innerlinjen (eldPlacement i eldInnerCoords efter drag 5 m ut i varje riktning); klick utanfor innerlinjen men innanfor ytterväggen placerar pa innerlinjen; mobil: placerad eldstad + klick pa eldstaden -> eldZoom true, eldPlacement oforandrad; klick i omradet -> samma; dator: ingen zoom; inget 'Avstånd till vägg' i #eld-cv-hint; tva pilar med etiketter som matchar /^\d+,\d m$/; varde 0,47 m -> '0,4 m'; invid vagg -> '0,0 m'; PDF-text (PyMuPDF) innehaller samma tva etiketter och inte 'Avstånd till vägg'; UI och server samma tva varden for 0160 LAHÄLL 12:9 och 0117 MARGRETELUND 13:4.
Berorda tester med lokal server, -q -rs: test_steg3_355.py, test_planritning_pilar_355.py, de sex tillatna, test_frontend_kontrakt.py, test_inre_linje_server_339.py, test_planritning_rum_ui_316.py, test_karta_steg1_354.py, test_ingen_fraga_vid_yttervagg_ui_332.py, test_stavning_steg3_333.py, test_docs_storlek.py. Mal 0 failed; skipped bara redan kanda (visa -rs), nya skip = AVVIKELSE.
Bilder till output/e2e_355/ (riktig Leaflet om Chrome nar unpkg.com — prova en gang, annars mock och skriv det): steg1_kort_iphone.png, steg3_pilar_dator.png, steg3_pilar_iphone.png, steg3_invid_vagg_iphone.png (dragen hela vagen ut: stannar vid linjen, '0,0 m'), steg3_zoom_klick_iphone.png, planritning_pdf_sida1.png (rendera PDF:en fran routen, inte direktskript). Oppna med Read och beskriv; kontrollera sjalv att inget overlappar.
Skriv BILDER.
Nyckelord: BILDER.

## EJ — avslut
STATUS.md: '## Session 355 (2026-11-01) — Steg 3: stopp vid innerlinjen, avståndspilar, klick zoomar in' overst, 'Senast uppdaterad: 2026-11-01 (session 355)', under 20000 byte (rotera aldsta till docs/status_arkiv.md vid behov). Commit 'feat(session355): steg 3 innerlinje pilar klickzoom' + push main. spegla_docs.py. Servern stoppad. granska.py --session 355 --bas <HEAD vid start, alla 40 tecken> sist; rapporten aven till output/korningar/355/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
