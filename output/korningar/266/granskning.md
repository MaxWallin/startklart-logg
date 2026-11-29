# Granskning session 266

Bas: 59b43d9
Logg: /Users/max/StartKlart/logs/k.log

## GIT
HEAD: b9a34e39c482feca6fbccc88003bc97ceac26b3f

Commits sedan 59b43d9:
```
b9a34e3 feat(session266): rivningens situationsplan som PDF (samma layout som eldstadens) + PNG filtreras ur eldstads response-files
```

Diff --stat 59b43d9..HEAD:
```
 STATUS.md                                  | 24 ++++++++++++------------
 docs/status_arkiv.md                       | 12 ++++++++++++
 startklart/routes/eldstad.py               |  8 +++++++-
 startklart/routes/rivning.py               | 23 ++++++++++++++++-------
 startklart/zip_handlingar.py               |  4 ++--
 tests/test_guide_rivning_fasadfoton_248.py |  2 +-
 tests/test_guide_rivning_rattning_246.py   |  2 +-
 tests/test_kundguide_rivning_244.py        |  2 +-
 tests/test_materialinventering_235.py      |  8 ++++----
 tests/test_rivning_fasad_foto.py           | 10 ++++++++--
 tests/test_rivning_nedladdning_229.py      |  4 ++--
 tests/test_rivning_zip_229.py              |  8 ++++----
 12 files changed, 70 insertions(+), 37 deletions(-)
```

## NYA OCH BORTTAGNA FILER
```
(inga)
```

## FALLNA KOMMANDON
- 2026-10-24T18:40:31Z  exit=1
  cmd: python3 scripts/verifiera_gra_268.py
  sista: ModuleNotFoundError: No module named 'startklart'
- 2026-10-24T18:40:35Z  exit=1
  cmd: python3 -c import sys\; sys.path.insert\(0\, \'.\'\)\; exec\(open\(\'scripts/verifiera_gra_268.py\'\).read\(\)\)
  sista: NameError: name '__file__' is not defined. Did you mean: '__name__'?
- 2026-10-24T18:40:40Z  exit=1
  cmd: env PYTHONPATH=/Users/max/StartKlart python3 scripts/verifiera_gra_268.py
  sista: PIL.UnidentifiedImageError: cannot identify image file '/Users/max/StartKlart/output/korningar/268/situationsplan_0162_rivning.png'

Totalt per kommando (korningar/fallna):
- 1 korningar, 1 fallna: python3 scripts/verifiera_gra_268.py
- 1 korningar, 1 fallna: python3 -c import sys\; sys.path.insert\(0\, \'.\'\)\; exec\(open\(\'scripts/verifiera_gra_268.py\'\).read\(\)\)
- 1 korningar, 1 fallna: env PYTHONPATH=/Users/max/StartKlart python3 scripts/verifiera_gra_268.py

## PRODUKTIONSKOMMANDON
(inga)

## PYTEST
- 2026-10-24T18:40:09Z  113 passed, 1 warning in 14.68s
- 2026-10-24T18:43:45Z  446 passed, 63 skipped, 2120 deselected, 12 warnings in 45.70s
- 2026-10-24T19:19:09Z  2624 passed, 5 skipped, 59 warnings in 1779.70s (0:29:39)
- 2026-10-24T19:22:31Z  5 passed in 0.09s

## SKIPPADE
- 2026-10-24T18:40:09Z  0 skipped
- 2026-10-24T18:43:45Z  63 skipped
- 2026-10-24T19:19:09Z  5 skipped (hel svit)
- 2026-10-24T19:22:31Z  0 skipped
FLER AN 1 SKIPPAD

## TESTER SOM ERSATTER NAGOT
- tests/test_materialinventering_235.py: monkeypatch=2
- tests/test_rivning_fasad_foto.py: MagicMock=2, patch(=11
- tests/test_rivning_nedladdning_229.py: monkeypatch=6

## KORMAPPAR
(inga)
