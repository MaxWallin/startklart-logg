# Session 369 — Avstandspilen gar till vald innervagg i stallet for att korsa den (Max 2026-11-03 Godkanns). Dagtid pa main. Ingen deploy.

Bakgrund: Max 2026-11-03 punkt 2 Godkanns: 'nar innervagg framfor/bakom/vanster/hoger ar vald gar avstandspilen ända till ytterväggen och korsar innerväggens linje — pil till innerväggen ('< 1 m') i stallet'. 366 (output/spec/366_kartlaggning_resultat.md punkt 1): JS eldTvaNarmastaVaggar/_eldRektTillSegment och Python tva_narmasta_m mater bara mot innerlinjen (ytterväggens insida); innerväggen ritas separat (_eldRitaInnervaggarUrSvar, _rita_innervagg) vid sidan + ELD_GRANS_M. 367 (main deca4ee) gjorde raden 'Yttervägg inom 1 m' = pilens matning; 368 (a31a54f) ratt overlay pa dator. Materialfragan behalls.

Regel (samma i JS skarm och Python PDF):
- Alltid tva pilar (Max 2026-11-01). Forst en pil per vald innervaggssida (framfor/bakom/vanster/hoger, i den ordningen), ritad fran eldstadens kant pa den sidan vinkelratt till innerväggens ritade linje, etikett '< 1 m' (kunden har bara uppgett att väggen finns inom 1 m; inget pahittat matt).
- Ar farre an tva innervaggar valda fylls pa med pilar till narmaste yttervägg som i dag, men en yttervaggspil som skulle korsa en vald innervaggs linje hoppas over (ta nasta narmaste).
- Raden 'Yttervägg inom 1 m: ...' andras inte. Innerväggsraden i PDF:en andras inte.

Las om den har filen efter varje kontextsammanfattning. Rapportera under GE, GF, GG, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md, output/spec/366_kartlaggning_resultat.md (punkt 1), output/korningar/367/rapport.md och output/korningar/368/rapport.md forst. All korning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i Python, enkla citattecken, unicode-escapes. Hogst 60 rader per Write/Edit. kundguide_layout.py och data/byggr/*.json andras inte. Tillatna testandringar (bara for att forvanta pil till vald innervagg, samma avsikt i ovrigt; inga borttagna kontroller, inga nya skip): tests/test_pilar_kant_363.py, tests/test_innervagg_etikett_361.py, tests/test_steg3_355.py, tests/test_planritning_pilar_355.py, tests/test_rad_som_pil_367.py. Grep forst i tests/ efter tva_narmasta_m, eldTvaNarmastaVaggar, _rita_pil_vagg, _rita_innervagg, innervagg_sidor och visa traffarna; kraver en annan testfil andring: STOPP och lista. Kor test_frontend_kontrakt.py. Hela sviten kors INTE. Ingen deploy, inga mejl, inga kommandon mot startklart.ai, mot Neon bara SELECT. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Dod aldrig processer utanfor Playwrights egen Chromium. Egna hjalpskript under output/e2e_369/. Status OK bara nar det provats, exakt 'Status: OK'. Commit och push utan fraga pa main. Avsluta utan fragor.

## GE — pil till innervagg
git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md.
1. Gor innerväggens linje till en funktion med kand position (samma i JS och Python) som bade ritningen och pilen anvander.
2. Bygg regeln ovan i JS (steg 3, inkl. mobilzoom) och Python (planritningens PDF via /api/generate/eldstad). Etiketten '< 1 m' med samma stil som ovriga pil-etiketter; overlapptester (362) ska fortfarande ga igenom.
3. Utan vald innervagg (Nej eller ingen fraga) ar allt som efter 367.
Skriv INNERVAGG.
Nyckelord: INNERVAGG.

## GF — tester och bilder
Nya tester tests/test_pil_innervagg_369.py (server + Playwright 390x844 och 1440x900, lokal server): 0160 LAHÄLL 12:9 eldstad mitt i rummet + Ja + Framför -> en pil '< 1 m' till innerväggen framfor + en yttervaggspil som inte korsar den; Ja + Framför + Vänster -> tva pilar '< 1 m'; Nej -> som 367; UI = PDF (samma antal pilar, samma etiketter, samma riktningar). Berorda tester med lokal server, -q -rs: test_pil_innervagg_369.py, de fem tillatna, test_innervagg_356.py, test_innervagg_server_356.py, test_etiketter_overlapp_362.py, test_steg3_dator_overlay_368.py, test_mobilzoom_331.py, test_iphone_steg3_329.py, test_frontend_kontrakt.py, test_docs_storlek.py. Mal 0 failed, 0 nya skip. PDF-bilder ENDAST via POST /api/generate/eldstad (zip -> 2_Planritning.pdf -> PyMuPDF). Bilder output/e2e_369/: steg3_framfor_iphone.png, steg3_framfor_vanster_dator.png, plan_framfor.png, plan_framfor_vanster.png; oppna med Read och beskriv allt, aven det som ser fel ut.
Skriv BILDER.
Nyckelord: BILDER.

## GG — avslut
STATUS.md: '## Session 369 (2026-11-03) — Pilen går till vald innervägg' overst, 'Senast uppdaterad: 2026-11-03 (session 369)', under 20000 byte. Commit 'feat(session369): pil till vald innervagg' + push main. spegla_docs.py. Servern stoppad. granska.py --session 369 --bas <HEAD vid start, alla 40 tecken> sist; rapporten aven till output/korningar/369/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
