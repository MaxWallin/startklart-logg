# Kort granskning session 556

## COMMITS
3257f33 Fasad: morkare tak med pannrader (556)

## FALLNA KOMMANDON
- 2026-11-17T19:37:02Z exit=1 python3 -m pytest tests/test_fasad_api134.py tests/test_fasad_bild_pdf.py tests/test_fasad_bredd_526.py tests/test_fasad
- 2026-11-17T19:37:42Z exit=1 python3 -m pytest tests/test_fasadritning_skorsten_langsida.py::test_sadeltak_langsida_utanfor_nock_fyllning_och_zorder 
- 2026-11-17T19:42:45Z exit=1 python3 -m pytest tests/test_tak_fyllning_556.py -x -q
- 2026-11-17T19:45:18Z exit=1 python3 -m pytest tests/test_tak_fyllning_556.py -q
- 2026-11-17T19:45:27Z exit=1 python3 -m pytest tests/test_tak_fyllning_556.py::test_sadeltak_gra_fyllning -q
- 2026-11-17T19:50:08Z exit=2 python3 scripts/granska.py

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_tak_fyllning_556.py (ny)
- Edit tests/test_tak_fyllning_556.py (ny)
  - gammal: assert len(horisontella) >= 2, (
  + ny: assert marklinje_y is not None, 'hittade ingen marklinje'
- Edit tests/test_tak_fyllning_556.py (ny)
  - gammal: assert rect.y0 >= takfot_pt - 1.5, (
  + ny: assert rect.y1 <= takfot_pt + 1.5, (
- Edit tests/test_tak_fyllning_556.py (ny)
  - gammal: assert marklinje_y is not None, 'hittade ingen marklinje'
  - gammal: assert kandidater, 'hittade ingen vagg vid marklinje ' + str(marklinje_y)
  + ny: assert mark is not None, 'hittade ingen marklinje'

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AIF — Takyta (nyckelord: _TAK_FARG)
Status: OK
## AIG — Test och bilder (nyckelord: get_drawings)
Status: OK
## AIH — Avslut (nyckelord: granska)
Status: OK

## FORSLAG
- Nasta samlade deploy kan ta med bade 555 (mejlvakten/testadresser) och
556 (morkare tak) i samma stall. Rekommenderar att snabbt oka
`_TAK_PANNA_STEG_M` till ~0,35 m vid skala 1:100 om nagon byggnad blir
stor — nu ligger linjerna alltid var 0,30 m, vilket pa stora tak kan
bli valdigt tatt vid utskrift i halv skala. Inte brottom.
- `_takfot_pt` i testfilen bygger pa marklinjens bredd for att skilja
byggnadens marklinje fran namnruta/skalstockens linjer. Om skalstocken
nagon gang blir bredare an marklinjen pa gavelbladet behover heuristiken
justeras. Just nu halls skalstocken till ~100 pt och marklinje gar pa
bredd+1 m ≈ 180+ pt, sa marginalen ar bra.
