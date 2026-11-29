# Session 377 — Max 2026-11-03: bokstaven A bort i steg 3 och i planritningens PDF; texterna sager 'det markerade området'. Dagtid pa main. Ingen deploy.

Max 2026-11-03 punkt 3 (teständringar Godkanns; 'Ja, även PDF'): bokstaven 'A' i det markerade omradet tas bort pa skarmen (overlay .eld-zbl, badge zq-badge 'A') och i planritningens PDF (ax.text 'A', _bokstav_a_pos). Fragan blir 'Finns det en innervägg inom det markerade området?' (undertexten 'Inom 1 m från eldstaden.' behalls). Alla andra kundtexter som sager 'område A' byts till 'det markerade området' (grep). Omradets farg/streckning oforandrad. Bygger pa 376 (main). Se 375_kartlaggning_resultat.md punkt 3.

Las om den har filen efter varje kontextsammanfattning. Rapportera under HG, HH, HI, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md och output/spec/375_kartlaggning_resultat.md forst. All korning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i Python, enkla citattecken, unicode-escapes for a/a/o. Hogst 60 rader per Write/Edit. kundguide_layout.py och data/byggr/*.json andras inte. Montorsflodet (KUNDFLODE=0) oforandrat. Kor test_frontend_kontrakt.py. Hela sviten kors INTE. Ingen deploy, inga mejl, inga kommandon mot startklart.ai, mot Neon bara SELECT. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Dod aldrig processer utanfor Playwrights egen Chromium. Status OK bara nar det provats, exakt 'Status: OK'. Commit och push utan fraga pa main. Avsluta utan fragor. Bilder: oppna med Read och beskriv allt, aven det som ser fel ut; PDF-bilder ENDAST via POST /api/generate/eldstad (zip -> PyMuPDF). Tillatna testandringar (bara for att forvanta att A saknas och den nya texten; inga borttagna kontroller utover dem som galler A, inga nya skip): tests/test_pdf_layout_370.py, tests/test_stavning_steg3_333.py, tests/test_innervagg_356.py, tests/test_placering_zoner_ui_319.py, tests/test_iphone_steg3_329.py, tests/test_rattning_320.py, tests/test_etiketter_overlapp_362.py, tests/test_steg3_dator_overlay_368.py, tests/test_mobilzoom_331.py, tests/test_innervagg_server_356.py. Grep forst i tests/ efter eld-zbl, zq-badge, 'område A', 'omr\\u00e5de A', _bokstav_a_pos och visa traffarna; kraver en annan testfil andring: STOPP och lista. Egna hjalpskript under output/e2e_377/.

## HG — skarm och PDF utan A
git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. JS: ta bort A-overlayn och badgen, ny fragetext; CSS: ta bort .eld-zbl-regler som inte anvands. PDF (planritning_inomhus.py): ta bort A och _bokstav_a_pos; rumsnamnets och etiketternas placering (370/372) ska fortfarande halla allt inom huset utan overlapp.
Nyckelord: UTAN_A.

## HH — tester och bilder
Nya tester tests/test_ingen_a_377.py: ingen synlig text 'A' i #eld-overlay och ingen .zq-badge med 'A' i steg 3 (Playwright 1440x900 och 390x844, KUNDFLODE=1), fragetexten exakt 'Finns det en innervägg inom det markerade området?', ingen kundtext med 'område A' i static/; planritningens PDF (0160 mitt, horn, Framför+Vänster) har inget textspan 'A' och test_pdf_layout_370:s ovriga krav galler. Berorda tester, -q -rs, lokal server: test_ingen_a_377.py, de tio tillatna, test_justeringar_376.py, test_pil_innervagg_369.py, test_rad_som_pil_367.py, test_frontend_kontrakt.py, test_docs_storlek.py. Mal 0 failed, inga fler skip an fore. Bilder output/e2e_377/: steg3_dator.png, steg3_iphone_ja.png, plan_mitt.png, plan_horn.png, plan_fv.png.
Nyckelord: BILDER.

## HI — avslut
STATUS.md: '## Session 377 (2026-11-03) — Ingen bokstav A: det markerade området' overst, 'Senast uppdaterad: 2026-11-03 (session 377)', under 20000 byte. Commit 'feat(session377): ingen bokstav A' + push main. spegla_docs.py. Servern stoppad. granska.py --session 377 --bas <HEAD vid start, alla 40 tecken> sist; rapporten aven till output/korningar/377/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
