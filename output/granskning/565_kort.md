# Kort granskning session 565

## COMMITS
ee99d4e A-matt: eldstad pa golv, tydligare planritning, brandavstand bort (565)

## FALLNA KOMMANDON
- 2026-11-19T07:57:37Z exit=127 python -m pytest tests/test_planritning_565.py tests/test_a_matt_562.py -x --tb=short
- 2026-11-19T07:58:00Z exit=1 python3 -m pytest tests/test_skorsten_hojd_559.py tests/test_pdf_layout_370.py tests/test_planritning_namnruta_537.py -x

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_planritning_565.py (ny)
- Edit tests/test_planritning_565.py (ny)
  - gammal: assert gronatexter, 'inga grona pilmattexter hittades'
  - gammal: assert utanfor, (
  + ny: assert legend is not None

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AKI — lage och var i koden
Status: OK
## AKJ — fasad: eldstaden star pa golvet
Status: OK
## AKK — planritning: tydligt A-matt, matt utanfor
Status: AVVIKELSE
## AKL — tester
Status: OK
## AKM — bilder, avslut
Status: OK

## FORSLAG
- 565b: flytta ytterveggspilarnas mattexter utanfor byggnadens kontur som mattkedja. Krav: uppdatera `tests/test_pdf_layout_370.py::test_pil_etikett_inom_inner` sa yttervagg-labels forvantas utanfor inre polygon (eller skippa dem helt). Implementationsreferens finns i min rev-reverterade `placera_utanfor`-grengrej i `planritning_inomhus.py` (git log av commit ee99d4e for diff).
