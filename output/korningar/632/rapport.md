# Session 632 - Steg 1 kopieringsskydd del B

Gren: main. Ingen deploy. VPS ej kontrollerad.

## AXV - kommunkrav-urval

Nyckel -> fil:rad (kartlaggning):

- `fasadritning_niva_per_rokkanal` -> static/js/eldstad.js:425, 2690
- `fasad_rokkanal_typer`           -> static/js/eldstad.js:431
- `fasad_text`                     -> static/js/eldstad.js:447-448

Ovriga static/js-filer (rivning.js, solceller.js, ui.js, wizard.js) laser inte `/api/actions/kommunkrav/{kod}`. Verifierat med Grep.

Vitlista i `startklart/skydd/urval.py` (ny fil, 17 rader): konstant `VITLISTA = ('fasadritning_niva_per_rokkanal', 'fasad_rokkanal_typer', 'fasad_text')` + funktion `filtrera(krav)`. `startklart/routes/actions.py:60-66`: 404 om kod borjar med `_` (tacker `_grund`), sedan `krav_for` + `fasadritning_niva_per_rokkanal`, sedan `filtrera()`. `officiellt_namn` tas bort (ej last av frontend; `utils/beteckning.py` laser direkt fran profilen).

Commit 6f8657d (bara AXV):

```
 startklart/routes/actions.py | 10 ++++------
 startklart/skydd/urval.py    | 17 +++++++++++++++++
 2 files changed, 21 insertions(+), 6 deletions(-)
```

Status: OK

## AXW - tak

Ny modul `startklart/skydd/tak.py` (70 rader). In-memory dict per process, per-pilotkod rad `{dag, gen, kommuner}`. `_idag()` anvander `zoneinfo.ZoneInfo('Europe/Stockholm')` och `satt_datumfunktion(fn)` finns for test. Trad-sakrat med `threading.Lock`. `rakna_generering(pid)` och `rakna_kommun(pid, kod)` oka och returnerar True vid overskridande. `svar_429(typ, pid)` loggar `[spar] tak typ=<typ> kod=<hash>` och returnerar `JSONResponse(429, {'fel': 'tak', 'meddelande': '<svensk text>'})`.

Konstanter i `startklart/config/__init__.py:117-118`: `TAK_GENERERINGAR_PER_DYGN=40`, `TAK_KOMMUNER_PER_DYGN=12` (via `os.environ.get`). Hookas in i kommunkrav (`routes/actions.py:62-65`) och generate-routes (`rivning_zip`, `slutbesked`, `solceller`, `eldstad`, `mejl/skicka`, `mejl/kund/skicka`) direkt efter `spar.logga`. `/api/eldstad/forvarm` och `/api/eldstad/fasad_forhandsvisning` har ingen hook.

Utan `pilotkod_id`: `rakna_*` returnerar False direkt, inget raknas. Allt fungerar som i dag.

Frontend-andring: `static/js/eldstad.js:2611-2613` (i `_eldGenFetchMedRetry`-flodet) och `static/js/eldstad.js:3288-3295` (i `_eldLaddaUppIObservera`): om `r.status === 429 && d.fel === 'tak'` sa visas `d.meddelande` i befintligt felomrade (`eld-err`/`eld-fasad-err`). Ingen ny layout.

Commit ffc360d (AXW):

```
 startklart/config/__init__.py   |  2 +
 startklart/routes/actions.py    | 10 ++++-
 startklart/routes/eldstad.py    |  4 ++
 startklart/routes/mejl.py       |  8 ++++
 startklart/routes/rivning.py    |  4 ++
 startklart/routes/slutbesked.py |  4 ++
 startklart/routes/solceller.py  |  4 ++
 startklart/skydd/tak.py         | 70 +++++++++++++++++++++++++++++++
 static/js/eldstad.js            | 10 ++++-
 tests/test_skydd_632.py         | 92 +++++++++++++++++++++++++++++++++++++++++
 10 files changed, 205 insertions(+), 3 deletions(-)
```

Status: OK

## AXX - prova

tests/test_skydd_632.py (ny, 7 tester):

```
tests/test_skydd_632.py .......                                          [100%]
========================= 7 passed, 1 warning in 5.29s =========================
```

Sparrtest + spec'ade filer:

```
tests/test_skydd_631.py .......                                          [  6%]
tests/test_kommunprofil_571.py ....                                      [ 10%]
tests/test_grundprofil_620.py ......                                     [ 16%]
tests/test_kommunprofil_2321_615.py ....................                 [ 35%]
tests/test_kommunprofil_2580_596.py .................                    [ 51%]
tests/test_kommunprofil_2380_595.py ......s........s                     [ 66%]
tests/test_kundguide_j2.py ...................................           [100%]
================== 103 passed, 2 skipped, 1 warning in 11.64s ==================
```

Lokal server startad med `bash scripts/k.sh bash scripts/server.sh start KUNDFLODE=1` (NEON VAKEN 0.3, SERVER OK). Playwright-kontrakt:

```
tests/test_frontend_kontrakt.py ..........                               [100%]
============================== 10 passed in 1.74s ==============================
```

Server stoppad efter test. HELA SVITEN KORS INTE.

Status: OK

## AXY - avslut

Tva commits + push:

```
   ce13f2d..ffc360d  main -> main
```

Rapport skriven till `output/korningar/632/rapport.md`.

Status: OK

## HEAD

```
HEAD lokalt : ffc360d8841c36900e0e42eceabd9aa8ebb3fd33
origin/main : ffc360d8841c36900e0e42eceabd9aa8ebb3fd33
branch      : main
VPS         : ej kontrollerad
```

## Forslag

- Darkmode-liknande tak for ovriga oppna GET-routes (`/api/actions/kommunkrav` racker inte; `/api/pilot/forhandsvisa` och liknande kan vara nasta steg).
- Logga tak-triggning i Loki-attribut (typ, kod_hash) sa att vi kan rita grafer over nar/hur ofta koder slar i taket.
- AXW-mejl-raknaren tacker bade `/api/mejl/skicka` och `/api/mejl/kund/skicka` som samma "generering". Overvag att dela upp till en separat typ om vi vill ha olika tak for mejlutskick vs handling-generering.

SAMLAT
