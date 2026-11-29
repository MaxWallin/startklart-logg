# Kort granskning session 609

## COMMITS
074f5ce Rivningsguide: officiellt kommunnamn (609)

## FALLNA KOMMANDON
- 2026-11-23T08:49:59Z exit=2 grep -n KOMMUNNAMN /Users/max/StartKlart/startklart/config.py
- 2026-11-23T08:51:33Z exit=128 git show 462:docs/pipeline.log
- 2026-11-23T08:52:20Z exit=127 python -m pytest tests/test_rivning_sista_sidan_250.py tests/test_guide_rivning_rattning_246.py tests/test_kundguide_riv

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_rivning_sista_sidan_250.py (HEAD)
  - gammal: assert rader[1] == 'Danderyd kommun'
  + ny: assert rader[1] == 'Danderyds kommun'
- Edit tests/test_guide_rivning_rattning_246.py (HEAD)
  - gammal: assert (namn + ' kommun') in text, (
  + ny: assert officiellt in text, (

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ATL - Regelgarantin (kanda_forekomster)
Status: STOPP (hooken spärrade Edit mot `data/regler/_sparrar/kanda_forekomster.json` — prompten säger `Regelandring godkand: 609-nvi3000-fasadtext` men hooken `scripts/hooks/sparra_kommando.py` härleder regel-id ur filnamn och kräver `_kanda_forekomster` enligt tidigare commit 47d4623).
## ATM - Rivningsguidens kommunnamn (officiellt_namn)
Status: OK
## ATN - Avslut (SAMLAT)
Status: OK (commit och push gick, men commitens omfång är kortare än specens titel eftersom ATL spärrades).

## FORSLAG
- ATL kräver att prompten innehåller `Regelandring godkand: _kanda_forekomster`. Specen för 609 angav `609-nvi3000-fasadtext` som id, vilket inte matchar hookens id-härledning för `_sparrar/<namn>.json` (returnerar `_<namn>`). Komplettera prompten i en ny körning med `Regelandring godkand: _kanda_forekomster` så att NVI 3000-fasadtexten (`startklart/routes/eldstad.py:1181` och `:1474`) kan läggas till i `data/regler/_sparrar/kanda_forekomster.json` och `tests/test_regelgaranti_434.py` köras grön.
- Alternativt: justera `_id_av_regelfil` så att specens id-format godkänns, men det är en regelhook-ändring och ligger utanför 609.
SAMLAT: STOPP (ATL kvar att göra; ATM och commit/push levererade)
