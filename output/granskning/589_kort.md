# Kort granskning session 589

## COMMITS
ec7fbd0 Fasadvarningen visar varfor (589)

## FALLNA KOMMANDON
- 2026-11-22T07:35:57Z exit=127 python -m pytest tests/test_fasadvarning_varfor_589.py -x -q
- 2026-11-22T07:36:20Z exit=1 python3 -m pytest tests/test_fasadvarning_varfor_589.py -x -q
- 2026-11-22T07:38:08Z exit=4 python3 -m pytest /Users/max/StartKlart/tests//test_ad_fasad_136.py /Users/max/StartKlart/tests//test_ag2_pilotrutan.py 
- 2026-11-22T07:48:15Z exit=127 wait %1
- 2026-11-22T08:20:08Z exit=1 bash -c while pgrep -f \"python3 -m pytest\" \>/dev/null 2\>\&1\; do sleep 30\; done\; echo FINISHED

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_fasadvarning_varfor_589.py (ny)
- Edit tests/test_fasadvarning_varfor_589.py (ny)
  + ny: assert text == ('Taket lutar 0 grader, d\u00e4rf\u00f6r g\u00e4ller '
- Edit tests/test_fasadvarning_varfor_589.py (ny)
  + ny: assert 'tan 38' in txt, txt

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AQK - Kartlagg
Status: OK
## AQL - motivering i backend
Status: OK
## AQM - Visa i webben
Status: OK
## AQN - Avslut
Status: OK

## FORSLAG
- STATUS.md bor noteras att 589 slutfort men ingen deploy enligt spec
(Max ser forst). Docs-commit pa separat radning.
- test_mejl_kund_541_playwright.py:4 och test_skorsten_nock_475.py bor
dokumentera att de kraver server startad med KUNDFLODE=1 (antingen
skip-conditionellt, eller fixture som startar/stoppar server).
---
HEAD lokalt : ec7fbd0 Fasadvarningen visar varfor (589)
HEAD origin : ec7fbd007091b8d506bf19699582e162558ec10e
Branch      : main
VPS         : ej kontrollerad
SAMLAT: OK
