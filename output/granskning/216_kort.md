# Kort granskning session 216

## COMMITS
665c1dc docs: uppdatera CLAUDE.md och STATUS.md
73ff245 feat(session216-KA): regressionsskript fem kommuner mot lokal server

## FALLNA KOMMANDON
- 2026-10-20T07:47:56Z exit=1 ls output/regression/
- 2026-10-20T07:58:18Z exit=1 python3 -m pytest tests/ -q
- 2026-10-20T08:30:47Z exit=1 lsof -iTCP:8000 -sTCP:LISTEN -P -n

## SVITEN
- 2026-10-20T07:58:18Z  1 skipped (hel svit)

## TESTANDRINGAR
- Write tests/test_regression_kommuner_216.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## JZ — baslinje och gren
Status: OK. Nyckelord: BASLINJE. `output/ko/215/KLAR` finns. HEAD lokalt = `origin/main` = `d417e0d`. Ny gren skapad och pushad; `git branch --show-current` → `natt/2026-10-20`.
## KA — regressionsskript
Status: OK. Nyckelord: regression. Nytt `scripts/regression_kommuner.py` (239 rader, ren ASCII-Python, enkla citattecken, inga try/except-kommentarer; <= 60 rader per Write/Edit). Kor `scripts/e2e_prod.py` mot `http://127.0.0.1:8000` (bas-sparren vagrar annan bas) for 0160/0188/0115/0117/0162, rokkanal befintlig, sadeltak, vagghojd 2,6 taklutning 27 skorsten over nock 1,0; tva floden med `bash scripts/k.sh bash scripts/server.sh stop|start KUNDFLODE=X` mellan. Utdata `output/regression/<datum>/<flode>/<kod>/{guide_text.txt, resultatsida_text.txt, zip.txt}`. Normalisering: YYYY-MM-DD-DATUM, DD.MM.YYYY-DATUM, HH:MM:SS-TID, ISO-tidstampel-TIDSTAMPEL, 32 hex-RUNID, UUID-UUID, 10-20 siffror-ORDERID. Jamforelse mot senaste tidigare katalog; forsta korningen → `diff.txt` far raden `FORSTA KORNINGEN, referens skapad`. Nytt `tests/test_regression_kommuner_216.py` (12 tester for normalisering och bas-sparr, ingen server):
## KB — korning
Status: OK. Nyckelord: KUNDFLODE. `python3 scripts/regression_kommuner.py` kord. Servern startades om mellan floden. Alla tio korningar OK. Kundflodet (KUNDFLODE=1): 6 handlingar i zip per kommun, guide 1 sida. Montorsflodet (KUNDFLODE=0): 5 handlingar i zip per kommun, guide 1 sida (ingen montorsfel syns i den har korningen). Diff: `FORSTA KORNINGEN, referens skapad`.
## KC — avslut
Status: OK. Nyckelord: granska. Hela sviten mot standardserver:

## FORSLAG
1. Lagg till `--modell` och `--rokror` i `scripts/regression_kommuner.py` sa att framtida regression kan tacka fler eldstadsmodeller utan att kraven engangsskript.
2. Normalisera bort referenser till konkreta fastighets-koordinater i `_normalisera` — de slar igenom i guide_text just nu och kan ge falska diffar nar Lantmateri-API:erna byts.
3. Automatisera nattlig regression via cron med nya referenser nar koden ar stabil ett dygn, sa att regression kopplas till en schemalagd korning istallet for manuellt urval av referenskatalog.
