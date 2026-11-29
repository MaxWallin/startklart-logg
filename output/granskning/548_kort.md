# Kort granskning session 548

## COMMITS
9423e96 docs: uppdatera CLAUDE.md och STATUS.md
09d6e49 548: matpunkt = verklig bredd + kundmejlets amne med fastighet

## FALLNA KOMMANDON
(inga)

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_not_under_nock_496.py (HEAD)
  - gammal: assert meta['skorsten_over_nock_m'] == -0.54, meta
  - gammal: assert 'Skorstenen under nock 0,54 m (se not 1)' in txt, txt
  + ny: assert meta['skorsten_over_nock_m'] == -0.60, meta
- Edit tests/test_not_under_nock_496.py (HEAD)
  - gammal: assert meta['skorsten_over_nock_m'] == -0.24, meta
  - gammal: assert 'Skorstenen under nock 0,24 m (se not 1)' in txt, txt
  + ny: assert meta['skorsten_over_nock_m'] == -0.28, meta
- Write tests/test_amne_548.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AHB — matpunkt
Status: OK.
## AHC — amne med fastighet
Status: OK.
## AHD — avslut
Status: OK.

## FORSLAG
1. **Ta bort dod kod** `_SKORSTEN_FOTAVTRYCK_TAK_M = 0.50` i `startklart/generators/fasadritning.py:25` + defaultfallet `_takbelaggning_hojd`:317-318 kraver att `tests/test_nvi3000_407.py::_exempel` (`tests/test_nvi3000_407.py:121`) ocksa far `skorsten_bredd_m=d.get('skorsten_bredd', 0.25)` i anropet (3 tester paverkas). Nasta session kan utok tillatna testandringar med `test_nvi3000_407.py` for att slutfora Alt A-cleanup.
2. **Pre-existing bug i `startklart/config/__init__.py:26`**: `_SRC = dirname(abspath(__file__))` ligger i paket-subdir `startklart/config/`, sa `OUTPUT_DIR = _SRC/../output` = `startklart/output/`, inte repo-rotens `output/`. `startklart/mejl/utskick.py:83-85` skriver daremot mock-mejl till `startklart/../../output/mock_mejl` = repo-rotens `output/mock_mejl/`. Skrivningarna sprids pa tva mappar (upptackte under AHC nar `_run_dir_for` letade pa fel plats). Ratta `OUTPUT_DIR = os.path.join(_SRC, '..', '..', 'output')` och se till att scripts/spegla/granska/gallra lasar ratt plats.
