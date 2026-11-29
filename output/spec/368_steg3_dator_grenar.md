# Session 368 — Steg 3 pa dator: flamma, etiketter och A pa ratt plats (canvas = overlay), samt radering av grenarna natt/2026-10-27..29. Dagtid pa main. Ingen deploy.

Bakgrund: 365 (pres_steg3_placering.png, 1440x900) visade flamman bredvid eldstaden och bokstaven A mitt i huset; iPhone ratt. 366 (output/spec/366_kartlaggning_resultat.md, punkt 3) fann orsaken: #eld-canvas far width bara under 768 px (static/css/main.css ca rad 247 och 399), pa dator ar canvasen 560 px men .floorplan-wrap/.eld-overlay bredare (632 px) -> procentpositioner i _eldOverlayAdd/_eldOverlayAddFlamma forskjuts. Max 2026-11-03 punkt 5 Godkanns: radera natt/2026-10-27, natt/2026-10-28, natt/2026-10-29 lokalt och pa origin (366: alla helt ihopslagna i main).

Las om den har filen efter varje kontextsammanfattning. Rapportera under GB, GC, GD, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md, output/spec/366_kartlaggning_resultat.md (punkt 3 och 5) och output/korningar/367/rapport.md forst. All korning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Hogst 60 rader per Write/Edit. Bara static/css/main.css och vid behov static/js/eldstad.js (overlay-mappningen) andras; ingen ny funktion, inget andrat flode, iPhone-vyn ska se ut som i dag. Tillatna testandringar: inga (nya tester far laggas till). Kraver en befintlig testfil andring: STOPP och lista. Kor test_frontend_kontrakt.py. Hela sviten kors INTE. Ingen deploy, inga mejl, inga kommandon mot startklart.ai, mot Neon bara SELECT. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Dod aldrig processer utanfor Playwrights egen Chromium. Egna hjalpskript under output/e2e_368/. Status OK bara nar det provats, exakt 'Status: OK'. Commit och push utan fraga pa main. Avsluta utan fragor.

## GB — canvas = overlay pa alla brytpunkter
git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md.
1. Gor sa att overlayns yta alltid ar exakt canvasens visade yta (t.ex. .floorplan-wrap max-width = canvasens bredd och centrerad, eller #eld-canvas width:100%; height:auto pa alla brytpunkter, eller overlay-mappning via cv.getBoundingClientRect()). Valj den minsta andringen och motivera.
2. Mat i Playwright mot lokal server, 0160 LAHÄLL 12:9, eldstaden placerad som i 365: cv_rect och ov_rect (bredd/hojd lika, +-1 px), flammans mitt och eldstadens rektangels mitt i skarmkoordinater (avvikelse <= 2 px), A-etiketten inom omradet, pil-etiketterna vid pilarnas mitt. Vid 1440x900 dsf 2, 1280x900, 1024x768, 800x600 och 390x844.
Skriv OVERLAY.
Nyckelord: OVERLAY.

## GC — tester, bilder och grenar
1. Nytt test tests/test_steg3_dator_overlay_368.py (Playwright, lokal server): matningarna i GB2 for 1440x900 och 1280x900 och 390x844. Berorda tester med lokal server, -q -rs: test_steg3_dator_overlay_368.py, test_etiketter_overlapp_362.py, test_iphone_steg3_329.py, test_mobilzoom_331.py, test_rattning_320.py, test_steg3_355.py, test_innervagg_etikett_361.py, test_frontend_kontrakt.py, test_docs_storlek.py, samt testfilen fran 367 (test_rad_som_pil_367.py). Mal 0 failed, 0 nya skip.
2. Bilder output/e2e_368/: steg3_dator_1440.png, steg3_dator_1280.png, steg3_iphone.png (eldstad placerad, omrade A, pilar; samt Ja + Framfor/Vanster), oppna med Read och beskriv allt, aven det som ser fel ut.
3. Grenar: for natt/2026-10-27, natt/2026-10-28, natt/2026-10-29: visa git log --oneline main..<gren> (ska vara tomt; annars STOPP for den grenen), sedan git branch -d <gren> och git push origin --delete <gren>. Visa git branch -a efterat.
Skriv BILDER.
Nyckelord: BILDER.

## GD — avslut
STATUS.md: '## Session 368 (2026-11-03) — Steg 3 på dator och radering av natt-grenar' overst, 'Senast uppdaterad: 2026-11-03 (session 368)', under 20000 byte. Commit 'fix(session368): steg 3 overlay pa dator' + push main. spegla_docs.py. Servern stoppad. granska.py --session 368 --bas <HEAD vid start, alla 40 tecken> sist; rapporten aven till output/korningar/368/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
