# Session 376 — Max 2026-11-03: stegmataren visar fem steg (Fasadritning), sektionen Fastighet bort ur steg 2, gränspunkterna bort ur situationsplanen. Dagtid pa main. Ingen deploy.

Max 2026-11-03 (teständringar for detta Godkanns): punkt 1 — eldstadens stegmatare/processoversikt visar i dag fyra steg (Fastighet, Uppgifter, Planritning, Handlingar); Fasad saknas. Punkt 2 — sektionen 'Fastighet' i steg 2 Uppgifter tas bort (375: bara en tom/visnings-<p id='eld-fastighet-summary'>, inget falt skickas, inget i handlingar/mejl/guide). Punkt 5 — de roda trianglarna i situationsplanen (Lantmateriets granspunkter, startklart/generators/situationsplan.py ca rad 185-189 'r^') tas bort i alla floden (eldstad och rivning).

Las om den har filen efter varje kontextsammanfattning. Rapportera under HC, HD, HE, HF, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md och output/spec/375_kartlaggning_resultat.md forst. All korning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i Python, enkla citattecken, unicode-escapes for a/a/o. Hogst 60 rader per Write/Edit. kundguide_layout.py och data/byggr/*.json andras inte. Montorsflodet (KUNDFLODE=0) oforandrat. Kor test_frontend_kontrakt.py. Hela sviten kors INTE. Ingen deploy, inga mejl, inga kommandon mot startklart.ai, mot Neon bara SELECT. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Dod aldrig processer utanfor Playwrights egen Chromium. Status OK bara nar det provats, exakt 'Status: OK'. Commit och push utan fraga pa main. Avsluta utan fragor. Bilder: oppna med Read och beskriv allt, aven det som ser fel ut; PDF-bilder ENDAST via POST /api/generate/eldstad (zip -> PyMuPDF). Tillatna testandringar (bara for de tre punkterna, samma avsikt i ovrigt; inga borttagna kontroller utover de som galler det borttagna, inga nya skip): tests/test_nummerfalt_347.py, tests/test_stegmatare_rokkanal.py, tests/test_fasad_forhandsvisning.py, scripts/snapshot_161.py. Grep forst i tests/ efter eld-fastighet-summary, eld-step4-wrap, eldlinef, eldd4, elddf, granspunkt och visa traffarna; kraver en annan testfil andring: STOPP och lista. Egna hjalpskript under output/e2e_376/.

## HC — stegmataren fem steg (punkt 1)
git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Med KUNDFLODE=1: stegmataren visar alltid fem steg Fastighet, Uppgifter, Planritning, Fasad, Handlingar (samma ord som i dag for Fasad), numrerade 1-5, pa alla steg och fran start. Fasadpanelen (eldp4f) oppnas som i dag nar eldFasadStegAktivt() ar sann; ar den falsk hoppar flodet over panelen men pricken 4 syns (markeras klar/hoppad). KUNDFLODE=0 oforandrat (fyra steg).
Nyckelord: FEMSTEG.

## HD — sektionen Fastighet bort (punkt 2)
Ta bort wiz-card 'Fastighet' i steg 2 (static/index.html ca 544-548) och JS-blocket som fyller eld-fastighet-summary (static/js/eldstad.js ca 352-360). Visa att FormData till /api/generate/eldstad ar identisk fore/efter (samma nycklar) for 0160 LAHÄLL 12:9.
Nyckelord: FASTIGHET.

## HE — granspunkter bort (punkt 5)
Ta bort ritningen av granspunkter i situationsplan.py (och hamtningen om den bara anvands dar; visa). Teckenforklaringen oforandrad. Galler eldstad och rivning.
Nyckelord: GRANSPUNKT.

## HF — tester, bilder, avslut
Nya tester tests/test_justeringar_376.py: (a) KUNDFLODE=1 stegmataren har fem synliga steg med texterna ovan i steg 1, 2, 3 och Handlingar (Playwright 1280x900 och 390x844); (b) KUNDFLODE=0 fyra steg; (c) steg 2 saknar sektionen Fastighet och eld-fastighet-summary; (d) situationsplanens PDF for 0160 och for en rivning har inga roda triangelmarkorer (PyMuPDF get_drawings: inga sma roda fyllda trianglar) men fastighetsgransen finns. Berorda tester, -q -rs, lokal server: test_justeringar_376.py, de tillatna, test_frontend_kontrakt.py, test_rivning_byggval_situationsplan_277.py, test_gra_karta_263.py, test_kartram.py, test_docs_storlek.py. Mal 0 failed, 0 nya skip. Bilder output/e2e_376/: steg1_dator.png, steg2_iphone.png, steg4_fasad_dator.png, situationsplan_0160.png, situationsplan_rivning.png. STATUS.md: '## Session 376 (2026-11-03) — Fem steg, steg 2 utan Fastighet, inga gränspunkter' overst, 'Senast uppdaterad: 2026-11-03 (session 376)', under 20000 byte. Commit 'feat(session376): fem steg, steg 2 utan fastighet, inga granspunkter' + push main. spegla_docs.py. Servern stoppad. granska.py --session 376 --bas <HEAD vid start, alla 40 tecken> sist; rapporten aven till output/korningar/376/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
