# Session 324 — Gamla vaggvarningsrutan (#eld-nara-vagg) visas inte i kundflodet (KUNDFLODE=1). Dagtid pa main. Ingen deploy.

Max 2026-10-30 07:45 i chatten: 'Godkanns' pa att stanga av den gamla gula vaggvarningsrutan i steg 3 i kundflodet nu nar steg 3 (319) visar avstand till kanda ytterväggar och fragar om innervagg i omrade A/B/C. Detta ersatter Max beslut 2026-10-16 (rutan) for KUNDFLODE=1. Montorsflodet (KUNDFLODE=0) visar redan ingen ruta och ar oforandrat.

Las om den har filen efter varje kontextsammanfattning. Rapportera under AQ, AR, exakt de och inga andra.

## Tillatna testandringar (Max Godkanns 2026-10-30)
Bara: tests/test_steg3_nara_yttervagg.py::test_nara_vagg_visar_ruta (forvantan blir att rutan ar dold i KUNDFLODE=1 nara vagg; byt namn pa testet till test_nara_vagg_ingen_ruta_kundflode) och tests/test_planritning_rum_ui_316.py::test_vaggvarning_matt_fran_inre_linjen (bara om den faller; ny forvantan att rutan ar dold). Inget annat test i nagon fil.

## Regler
Las CLAUDE.md, STATUS.md, docs/ref/frontend.md och output/korningar/319/rapport.md forst. All korning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i Python/JS med unicode-escapes for a/a/o, enkla citattecken, inga kommentarer i try/except. Hogst 60 rader per Write/Edit. HELA SVITEN KORS INTE: bara berorda testfiler + test_docs_storlek, med lokal server, 0 failed och 0 skipped. Anvand aldrig ScheduleWakeup eller Monitor; avsluta ALDRIG turen medan nagot kor. Dod aldrig processer utanfor Playwrights egen Chromium. Stang aldrig av TLS-verifiering. kundguide_layout.py, data/byggr/*.json, rivningsflodet och montorsflodet orörda. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Status OK bara nar det provats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fraga pa main. Avsluta utan fragor.

## AQ — andring
git switch main, git pull --ff-only, HEAD = origin/main (visa, ska vara 096f3ca eller senare). Baslinje enligt CLAUDE.md. Visa med rg var _eldUppdateraNaraVagg och eld-nara-vagg finns. I static/js/eldstad.js: i KUNDFLODE=1 far #eld-nara-vagg alltid klassen hidden (ingen gul ruta), oavsett avstand. Ingen annan logik i steg 3 andras (zoner A/B/C, matt till ytterväggar, Nasta-knappen). Ta inte bort elementet ur index.html. Andra testerna enligt Tillatna testandringar. Nytt test i tests/test_dolj_vaggruta_324.py (Playwright, lokal server): KUNDFLODE=1 med eldstaden 0,3 m fran yttervagg -> rutan dold OCH A/B/C-panelen fran 319 synlig; KUNDFLODE=0 -> rutan dold (som forut). Berorda tester: test_dolj_vaggruta_324.py, test_steg3_nara_yttervagg.py, test_planritning_rum_ui_316.py, test_placering_zoner_ui_319.py, test_rattning_320.py, test_stavning_322.py, test_docs_storlek.py -q -rs. Mal 0 failed, 0 skipped. Visa git diff --stat och git diff for testfilerna. Skriv BASLINJE.
Nyckelord: BASLINJE.

## AR — avslut
STATUS.md: '## Session 324 (2026-10-30) — Gamla vaggrutan bort i kundflodet' overst, 'Senast uppdaterad: 2026-10-30 (session 324)', under 20000 byte (flytta aldsta sessionen till docs/status_arkiv.md vid behov). Commit 'fix(session324): gamla vaggrutan dold i kundflodet' + push main. spegla_docs.py. Servern stoppad. granska.py --session 324 --bas <HEAD vid start> sist; rapporten aven till output/korningar/324/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
