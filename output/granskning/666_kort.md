# Kort granskning session 666

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-27T13:50:58Z exit=127 python -m pytest /Users/max/StartKlart/tests/test_fasad_text_666.py /Users/max/StartKlart/tests/test_js_regellogik.py -x

## SVITEN
- 2026-11-27T14:21:44Z  10 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Write tests/test_fasad_text_666.py (ny)
- Write tests/test_js_regellogik.py (ny)
- Edit tests/test_fasad_nvi3000_408.py (HEAD)
  - gammal: assert 'BFS 2024:7' in s
  - gammal: assert 'Under kravet (BFS 2024:7' in s
  + ny: assert 'bfs_skorsten_rad' in s
- Edit tests/test_befintlig_skorsten_424.py (HEAD)
  - gammal: assert 'Skorstenen uppfyller inte kravet' in norm
  - gammal: assert '(BFS 2024:7 4 kap. 16 \u00a7, minst' in norm
  + ny: assert varning and 'Skorstenen uppfyller inte kravet' in varning

## BORTTAGNA ELLER SKIPPADE
- bash: bash scripts/k.sh rm /Users/max/StartKlart/startklart/rules/fasad_text.py /Users/max/StartKlart/tests/fixtures/fasad_tex

## STATUS PER BETECKNING
## BDK - facit
Status: OK
## BDL - server och klient
Status: OK (men aterstalld, se BDN).
## BDM - tester
STOPP och redovisa (Max 2026-11-07)."
## BDN - bild och commit
Status: STOPP (parkad, ingen commit, ingen push).

## FORSLAG
(inga)
