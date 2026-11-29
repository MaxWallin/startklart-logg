# Session 370 — Planritningens PDF: rumsnamn, klippt innervagg, pil-etiketter och bokstaven A pa ratt plats. Dagtid pa main. Ingen deploy.

Bakgrund: 366 (output/spec/366_kartlaggning_resultat.md punkt 4) och bilderna output/e2e_365/presentation/pres_planritning.png, output/e2e_367/plan_horn.png och output/e2e_369/plan_framfor_vanster.png. Bara layout i PDF:en; inga matt, regler eller texter andras. 367 (rad = pil), 368 (overlay dator) och 369 (pil till innervagg, '< 1 m') ligger pa main (16af57a).

Fel som ska bort (startklart/generators/planritning_inomhus.py):
a) Rumsnamnet (_rumslabel_pos) kan ritas over/tatt intill ytterväggen vid notch. Krav: textens hela ruta (get_window_extent) minst 0,5 m innanfor ytterväggens insida, inte over omrade A, eldstaden, pilar eller etiketter; fallback till inre polygonens representativa punkt.
b) En vald innervagg som klipps helt (_rita_innervagg, seg.is_empty) syns inte. Krav: en vald innervagg ritas alltid, kortare och/eller narmare eldstaden sa den hamnar innanfor ytterväggens insida, och pilen fran 369 slutar pa den.
c) Pil-etiketter (_rita_pil_vagg): ligger over eldstaden/pilens start vid korta pilar (offset 0,18 m), och vid '0,0 m' hamnar etiketten langt fran eldstaden, en gang utanfor ytterväggen (367 plan_horn). Krav: etiketten ligger inom huset (inre polygonen), nara sin pil/vagg, inte over eldstaden, brandavstandscirkeln, en annan etikett, A eller rumsnamnet.
d) Bokstaven A (_bokstav_a_pos) ritades utanfor huset och omrade A strackte sig ut i vaggbandet nar eldstaden stod i ett horn (367 plan_horn). Krav: A inom inre polygonen och inom omrade A; omrade A klipps mot ytterväggens insida.

Las om den har filen efter varje kontextsammanfattning. Rapportera under GH, GI, GJ, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md, output/spec/366_kartlaggning_resultat.md (punkt 4) och output/korningar/369/rapport.md forst, och oppna de tre bilderna ovan med Read. All korning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i Python, enkla citattecken, unicode-escapes. Hogst 60 rader per Write/Edit. Bara planritning_inomhus.py (och vid behov placering_zoner.py for geometrihjalp) andras; ingen JS. kundguide_layout.py och data/byggr/*.json andras inte. Tillatna testandringar (bara nya positioner, samma avsikt; inga borttagna kontroller, inga nya skip): tests/test_planritning_rum_316.py, tests/test_innervagg_etikett_361.py, tests/test_innervagg_server_356.py, tests/test_planritning_pilar_355.py, tests/test_pilar_kant_363.py, tests/test_pil_innervagg_369.py. Grep forst i tests/ efter _rumslabel_pos, _rita_innervagg, _rita_pil_vagg, _bokstav_a_pos, _rita_omrade_runt_eldstad och visa traffarna; kraver en annan testfil andring: STOPP och lista. Hela sviten kors INTE. Ingen deploy, inga mejl, inga kommandon mot startklart.ai, mot Neon bara SELECT. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Dod aldrig processer utanfor Playwrights egen Chromium. Egna hjalpskript under output/e2e_370/. Status OK bara nar det provats, exakt 'Status: OK'. Commit och push utan fraga pa main. Avsluta utan fragor.

## GH — layout
git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Bygg a-d. Visa for varje fall koordinater fore/efter.
Skriv LAYOUT.
Nyckelord: LAYOUT.

## GI — tester och bilder
Nya tester tests/test_pdf_layout_370.py (server, matplotlib get_window_extent och shapely): for 0160 LAHÄLL 12:9 (verklig polygon ur testdata) med eldstaden (1) mitt i rummet, (2) i horn som 367 plan_horn, (3) 0,66 m fran vastra vaggen vid notch som 365, (4) mitt + Ja Framfor+Vanster, (5) horn + Ja Vanster: rumsnamnets ruta >= 0,5 m innanfor och utan overlapp; varje vald innervagg ritad (langd > 0) innanfor; varje pil-etikett inom inre polygonen och utan overlapp med eldstad/cirkel/annan etikett/A/rumsnamn; A inom inre polygonen och omrade A; omrade A inom inre polygonen. Aven 0117 MARGRETELUND 13:4 fall (1). Berorda tester, -q -rs: test_pdf_layout_370.py, de sex tillatna, test_flamma_planritning_336.py, test_rad_som_pil_367.py, test_frontend_kontrakt.py, test_docs_storlek.py. Mal 0 failed, 0 nya skip. PDF-bilder ENDAST via POST /api/generate/eldstad (zip -> 2_Planritning.pdf -> PyMuPDF 200 dpi), lokal server. Bilder output/e2e_370/: plan_mitt.png, plan_horn.png, plan_notch.png, plan_mitt_fv.png, plan_horn_v.png; oppna med Read och beskriv allt, aven det som ser fel ut.
Skriv BILDER.
Nyckelord: BILDER.

## GJ — avslut
STATUS.md: '## Session 370 (2026-11-03) — Planritningens PDF: etiketter, innervägg och rumsnamn' overst, 'Senast uppdaterad: 2026-11-03 (session 370)', under 20000 byte. Commit 'fix(session370): planritningens layout' + push main. spegla_docs.py. Servern stoppad. granska.py --session 370 --bas <HEAD vid start, alla 40 tecken> sist; rapporten aven till output/korningar/370/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
