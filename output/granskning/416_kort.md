# Kort granskning session 416

## COMMITS
8f41aaf 416: rattning efter 414 - nockhojden visas med siffra i fasadsteget

## FALLNA KOMMANDON
- 2026-11-06T06:39:00Z exit=1 ls output/e2e_414/ output/e2e_412/ output/e2e_416/
- 2026-11-06T06:43:17Z exit=2 bash -c cd output/wt_416 \&\& python3 output/e2e_412/bild_fasadsteg.py
- 2026-11-06T06:51:22Z exit=1 python3 -m pytest tests/test_rattning_416.py -x -v
- 2026-11-06T06:52:37Z exit=1 python3 -m pytest tests/test_rattning_416.py::test_nockhojd_rad_visar_siffra_sadeltak_lahall -x -v
- 2026-11-06T06:54:09Z exit=1 python3 -c $'\nfrom playwright.sync_api import sync_playwright\nwith sync_playwright() as pw:\n    br = pw.chromium.laun
- 2026-11-06T06:55:08Z exit=1 python3 -m pytest tests/test_rattning_416.py::test_nockhojd_rad_visar_siffra_sadeltak_lahall -x -v
- 2026-11-06T06:55:59Z exit=1 python3 -m pytest tests/test_rattning_416.py::test_nockhojd_rad_visar_siffra_sadeltak_lahall -x
- 2026-11-06T06:58:17Z exit=1 python3 -m pytest tests/test_rattning_416.py::test_nockhojd_rad_visar_siffra_sadeltak_lahall -x
- 2026-11-06T06:59:09Z exit=1 python3 -m pytest tests/test_rattning_416.py::test_nockhojd_rad_visar_siffra_sadeltak_lahall -x
- 2026-11-06T07:01:01Z exit=1 python3 -m pytest tests/test_rattning_416.py::test_nockhojd_rad_visar_siffra_sadeltak_lahall -x
- 2026-11-06T07:03:10Z exit=1 python3 -m pytest tests/test_rattning_416.py::test_nockhojd_rad_visar_siffra_sadeltak_lahall -x
- 2026-11-06T07:03:31Z exit=1 python3 -m pytest tests/test_rattning_416.py::test_nockhojd_rad_visar_siffra_sadeltak_lahall -x
- 2026-11-06T07:03:58Z exit=1 python3 -m pytest tests/test_rattning_416.py::test_nockhojd_rad_visar_siffra_sadeltak_lahall -x
- 2026-11-06T07:04:22Z exit=1 python3 -m pytest tests/test_rattning_416.py::test_nockhojd_rad_visar_siffra_sadeltak_lahall -x
- 2026-11-06T07:10:43Z exit=1 python3 -m pytest tests/test_rattning_416.py -v
- 2026-11-06T07:11:33Z exit=1 python3 -m pytest tests/test_rattning_416.py::test_nockhojd_andras_nar_taklutning_justeras -x
- 2026-11-06T07:19:51Z exit=1 python3 output/e2e_416/bild_ritningar.py

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_rattning_416.py (ny)
- Edit tests/test_rattning_416.py (ny)
  + ny: assert diag.get('ok'), diag
- Edit tests/test_rattning_416.py (ny)
  - gammal: assert diag.get('ok'), diag
  + ny: assert diag.get('ok'), repr(diag)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## MU — baslinje och orsak
Status: OK
## MV — rättning och tester
Status: OK
## MW — bilder och avslut
Status: OK

## FORSLAG
1. **Andra 414:s `bild_steg4.py` + `bild_ritningar.py` till riktig flöde.** `output/e2e_414/bild_steg4.py` bypassar wizard och `bild_ritningar.py` anropar `_bygg_fasad_dict` med `kommunnamn='Täby kommun'` i stället för routen-värdet `'Täby'`. Nytta: återkörning av 414:s dokumentation ger verkliga bilder. Risk: ingen — skripten är engångs-artefakter.
2. **Varningsrad när `kommunnamn_fullt` får input som redan slutar på `kommun`.** `startklart/utils/beteckning.py:42` returnerar då `'X kommun kommun'`. Nytta: en skrivprov eller `assert` i generators/fasadritning.py fångar framtida direktanrop. Risk: en loggrad extra i ritningsgenerering.
3. **Lägg till testen att `/api/eldstad/fasad_forhandsvisning` + response-handler sätter `eld-nockhojd-m.value`.** Bevisar att bildskript som bypassar wizard aldrig kommer åt den uppdaterade raden utan att själva sätta input. Nytta: förhindrar 414-liknande regressions. Risk: ingen.
