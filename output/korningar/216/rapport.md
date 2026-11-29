# AVSLUTSRAPPORT session 216 — Regression fem kommuner (gren natt/2026-10-20)

## JZ — baslinje och gren
Status: OK. Nyckelord: BASLINJE. `output/ko/215/KLAR` finns. HEAD lokalt = `origin/main` = `d417e0d`. Ny gren skapad och pushad; `git branch --show-current` → `natt/2026-10-20`.

```
d417e0d0008e1503b170a3aed100954b61ca29ca
d417e0d0008e1503b170a3aed100954b61ca29ca
Switched to a new branch 'natt/2026-10-20'
To https://github.com/MaxWallin/StartKlart.git
 * [new branch]      natt/2026-10-20 -> natt/2026-10-20
branch 'natt/2026-10-20' set up to track 'origin/natt/2026-10-20'.
natt/2026-10-20
```

## KA — regressionsskript
Status: OK. Nyckelord: regression. Nytt `scripts/regression_kommuner.py` (239 rader, ren ASCII-Python, enkla citattecken, inga try/except-kommentarer; <= 60 rader per Write/Edit). Kor `scripts/e2e_prod.py` mot `http://127.0.0.1:8000` (bas-sparren vagrar annan bas) for 0160/0188/0115/0117/0162, rokkanal befintlig, sadeltak, vagghojd 2,6 taklutning 27 skorsten over nock 1,0; tva floden med `bash scripts/k.sh bash scripts/server.sh stop|start KUNDFLODE=X` mellan. Utdata `output/regression/<datum>/<flode>/<kod>/{guide_text.txt, resultatsida_text.txt, zip.txt}`. Normalisering: YYYY-MM-DD-DATUM, DD.MM.YYYY-DATUM, HH:MM:SS-TID, ISO-tidstampel-TIDSTAMPEL, 32 hex-RUNID, UUID-UUID, 10-20 siffror-ORDERID. Jamforelse mot senaste tidigare katalog; forsta korningen → `diff.txt` far raden `FORSTA KORNINGEN, referens skapad`. Nytt `tests/test_regression_kommuner_216.py` (12 tester for normalisering och bas-sparr, ingen server):

```
............                                                             [100%]
12 passed in 0.10s
```

## KB — korning
Status: OK. Nyckelord: KUNDFLODE. `python3 scripts/regression_kommuner.py` kord. Servern startades om mellan floden. Alla tio korningar OK. Kundflodet (KUNDFLODE=1): 6 handlingar i zip per kommun, guide 1 sida. Montorsflodet (KUNDFLODE=0): 5 handlingar i zip per kommun, guide 1 sida (ingen montorsfel syns i den har korningen). Diff: `FORSTA KORNINGEN, referens skapad`.

```
kundflode 0160 OK handlingar=6 guide_sidor=1
kundflode 0188 OK handlingar=6 guide_sidor=1
kundflode 0115 OK handlingar=6 guide_sidor=1
kundflode 0117 OK handlingar=6 guide_sidor=1
kundflode 0162 OK handlingar=6 guide_sidor=1
montorsflode 0160 OK handlingar=5 guide_sidor=1
montorsflode 0188 OK handlingar=5 guide_sidor=1
montorsflode 0115 OK handlingar=5 guide_sidor=1
montorsflode 0117 OK handlingar=5 guide_sidor=1
montorsflode 0162 OK handlingar=5 guide_sidor=1
FORSTA KORNINGEN, referens skapad
```

## KC — avslut
Status: OK. Nyckelord: granska. Hela sviten mot standardserver:

```
1 failed, 2353 passed, 1 skipped, 54 warnings in 1764.58s (0:29:24)
```

Fallet `tests/test_frontend_m2_m3.py::test_m3_kryssruta_styr_knappen` kordes igen for sig:

```
.                                                                        [100%]
1 passed in 13.95s
```

AVVIKELSE: instabilt (Playwright-flaky, samma monster som 209/211/212/214).

`test_docs_storlek`:

```
.....                                                                    [100%]
5 passed in 0.08s
```

Commit per beteckning pa grenen (JZ branchskapande utan commit, KA ny script + test, KC STATUS.md + arkiv). STATUS.md: session 216 overst, Senast uppdaterad `2026-10-20 (session 216)`, session 213 flyttad till `docs/status_arkiv.md`. Push `origin/natt/2026-10-20`:

```
   d417e0d..665c1dc  natt/2026-10-20 -> natt/2026-10-20
```

`spegla_docs.py`:

```
Speglat 32 filer till /Users/max/StartKlart/output/docs
```

Servern stoppad, port 8000 fri:

```
stoppad
port 8000 fri
```

`scripts/granska.py --session 216 --bas d417e0d`:

```
SKREV /Users/max/StartKlart/output/granskning/216.md
```

Fallna kommandon (ur granskningen):

```
- 2026-10-20T07:47:56Z  exit=1
  cmd: ls output/regression/
  sista: ls: output/regression/: No such file or directory
- 2026-10-20T07:58:18Z  exit=1
  cmd: python3 -m pytest tests/ -q
  sista: 1 failed, 2353 passed, 1 skipped, 54 warnings in 1764.58s (0:29:24)
- 2026-10-20T08:30:47Z  exit=1
  cmd: lsof -iTCP:8000 -sTCP:LISTEN -P -n
  sista: 
```

Ingen commit och ingen push pa main. VPS: ej kontrollerad (inga serverkommandon).

## HEAD-rader (sist)
HEAD lokalt: `665c1dcd155ed2518b6fcaf4c821104a87b4ea7c` (gren `natt/2026-10-20`)
origin/main: `d417e0d0008e1503b170a3aed100954b61ca29ca` (oforandrad)
origin/natt/2026-10-20: `665c1dcd155ed2518b6fcaf4c821104a87b4ea7c`
VPS: ej kontrollerad (inga serverkommandon)

## Forslag
1. Lagg till `--modell` och `--rokror` i `scripts/regression_kommuner.py` sa att framtida regression kan tacka fler eldstadsmodeller utan att kraven engangsskript.
2. Normalisera bort referenser till konkreta fastighets-koordinater i `_normalisera` — de slar igenom i guide_text just nu och kan ge falska diffar nar Lantmateri-API:erna byts.
3. Automatisera nattlig regression via cron med nya referenser nar koden ar stabil ett dygn, sa att regression kopplas till en schemalagd korning istallet for manuellt urval av referenskatalog.
