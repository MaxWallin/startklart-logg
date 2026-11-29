# Granskning session 258

Bas: 4001fde
Logg: /Users/max/StartKlart/logs/arkiv/k_20261023T170717Z.log, /Users/max/StartKlart/logs/k.log

## GIT
HEAD: 0b026985d408a5c737b8670b8bfc34599686f007

Commits sedan 4001fde:
```
0b02698 feat(session258): rivningens pilotruta - BankID istallet for installator
```

Diff --stat 4001fde..HEAD:
```
 STATUS.md                           |  22 ++++----
 docs/status_arkiv.md                |  10 ++++
 static/js/eldstad.js                |  10 +++-
 tests/test_rivning_pilotruta_227.py |  10 +++-
 tests/test_rivning_pilottext_258.py | 110 ++++++++++++++++++++++++++++++++++++
 5 files changed, 146 insertions(+), 16 deletions(-)
```

## NYA OCH BORTTAGNA FILER
```
A	tests/test_rivning_pilottext_258.py
```

## FALLNA KOMMANDON
- 2026-10-23T17:11:16Z  exit=1
  cmd: ls /Users/max/StartKlart/tests/test_rivning_pilottext_258.py
  sista: ls: /Users/max/StartKlart/tests/test_rivning_pilottext_258.py: No such file or directory
- 2026-10-23T17:11:57Z  exit=1
  cmd: python3 /Users/max/StartKlart/output/korningar/258/skarmbilder.py
  sista:        - waiting 500ms

Totalt per kommando (korningar/fallna):
- 1 korningar, 1 fallna: ls /Users/max/StartKlart/tests/test_rivning_pilottext_258.py
- 2 korningar, 1 fallna: python3 /Users/max/StartKlart/output/korningar/258/skarmbilder.py

## PRODUKTIONSKOMMANDON
(inga)

## PYTEST
- 2026-10-23T17:47:53Z  1 failed, 2612 passed, 1 skipped, 59 warnings in 2035.84s (0:33:55)
- 2026-10-23T18:49:24Z  2613 passed, 1 skipped, 59 warnings in 3120.39s (0:52:00)

## SKIPPADE
- 2026-10-23T17:47:53Z  1 skipped (hel svit)
- 2026-10-23T18:49:24Z  1 skipped (hel svit)

## TESTER SOM ERSATTER NAGOT
- tests/test_rivning_pilotruta_227.py: .fulfill(=2
- tests/test_rivning_pilottext_258.py: .fulfill(=3

## KORMAPPAR
(inga)
