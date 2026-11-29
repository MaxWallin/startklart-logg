# Session 372 — Rattning av 370: rumsnamn och pil-etiketter helt inom huset, utan tolerans. Dagtid pa main. Ingen deploy.

Bakgrund: 370 (main 6e8235c) ar inte godkand. Claude lasta bilderna sjalv: output/e2e_370/plan_horn.png — 'VARDAGSRUM' ritas tvars over ytterväggen, delvis UTANFOR huset, och etiketten '0,0 m' till vanster ligger pa/utanfor ytterväggen; output/e2e_370/plan_notch.png — 'VARDAGSRUM' ligger over ytterväggen upptill. tests/test_pdf_layout_370.py slapper igenom detta (tolerans 0,05 m, overlapp < 0,01 m2; 370:s forslag 1 och 3). plan_mitt.png och plan_mitt_fv.png ar bra och far inte forsamras. Dessutom (370 forslag 2): horn_v — vald innervagg 'vänster' pekar ut ur huset, innerväggen ritas inte och pilen '< 1 m' gar till ingenting.

Krav (bara layout i startklart/generators/planritning_inomhus.py; inga matt, regler eller texter andras):
a) Rumsnamnet: hela textrutan (get_window_extent omraknad till meter, verklig renderad bbox) ligger innanfor ytterväggens insida med minst 0,3 m marginal och overlappar inte eldstaden, cirkeln, omrade A, A, pilar eller etiketter. Hittas ingen plats: mindre teckenstorlek i steg (ner till 60 %); hittas fortfarande ingen: placera rumsnamnet i inre polygonens storsta fria del (t.ex. polylabel/representativ punkt av inre polygon minus hinder). Aldrig over en vagg.
b) Pil-etiketterna: hela rutan inom ytterväggens insida, ingen overlapp (0 m2, ingen tolerans) med eldstad, cirkel, A, rumsnamn eller annan etikett. '0,0 m'-etiketten far ligga intill eldstaden pa husets insida.
c) Vald innervagg vars sida pekar ut ur huset (ingen giltig linje innanfor): rita ingen pil '< 1 m' till ingenting; rita i stallet en kort innervaggslinje lang den inre linjen narmast den sidan om det gar, annars utelamna pilen men behall raden 'Innervägg inom 1 m ...' oforandrad. Redovisa vilket.

Las om den har filen efter varje kontextsammanfattning. Rapportera under GP, GQ, GR, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md, output/korningar/370/rapport.md och oppna output/e2e_370/plan_horn.png och plan_notch.png med Read forst. All korning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i Python, enkla citattecken, unicode-escapes. Hogst 60 rader per Write/Edit. Tillatna testandringar: tests/test_pdf_layout_370.py (bara SKARPARE: ta bort toleranserna 0,05 m och 0,01 m2, krav 0,3 m marginal for rumsnamn; inga borttagna kontroller, inga nya skip), tests/test_pil_innervagg_369.py (bara fallet c). Kraver en annan testfil andring: STOPP och lista. Hela sviten kors INTE. Ingen deploy, inga mejl, inga kommandon mot startklart.ai, mot Neon bara SELECT. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Dod aldrig processer utanfor Playwrights egen Chromium. Egna hjalpskript under output/e2e_372/. Status OK bara nar det provats, exakt 'Status: OK'. Commit och push utan fraga pa main. Avsluta utan fragor.

## GP — layout
git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Bygg a-c. Visa for horn, notch, horn_v, mitt och mitt_fv rumsnamnets och etiketternas bbox i meter och minsta avstand till ytterväggens insida, fore och efter.
Skriv LAYOUT.
Nyckelord: LAYOUT.

## GQ — tester och bilder
Berorda tester, -q -rs, lokal server: test_pdf_layout_370.py (skarpt), test_pil_innervagg_369.py, test_planritning_rum_316.py, test_innervagg_etikett_361.py, test_innervagg_server_356.py, test_planritning_pilar_355.py, test_pilar_kant_363.py, test_rad_som_pil_367.py, test_flamma_planritning_336.py, test_frontend_kontrakt.py, test_docs_storlek.py. Mal 0 failed, inga fler skip an fore. PDF-bilder ENDAST via POST /api/generate/eldstad (zip -> 2_Planritning.pdf -> PyMuPDF 200 dpi): output/e2e_372/plan_mitt.png, plan_horn.png, plan_notch.png, plan_mitt_fv.png, plan_horn_v.png, samt 0117 MARGRETELUND 13:4 plan_0117_mitt.png. Oppna ALLA med Read och beskriv allt, aven det som ser fel ut; sag uttryckligen for varje bild om nagon text ligger over en vagg eller utanfor huset.
Skriv BILDER.
Nyckelord: BILDER.

## GR — avslut
STATUS.md: '## Session 372 (2026-11-03) — Rättning av 370: rumsnamn och etiketter inom huset' overst, 'Senast uppdaterad: 2026-11-03 (session 372)', under 20000 byte. Commit 'fix(session372): rumsnamn och etiketter inom huset' + push main. spegla_docs.py. Servern stoppad. granska.py --session 372 --bas <HEAD vid start, alla 40 tecken> sist; rapporten aven till output/korningar/372/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
