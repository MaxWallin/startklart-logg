# Granskning session 369

Bas: a31a54f0c59b490d066c65b04abc522a0a38a7c3
Logg: /Users/max/StartKlart/logs/k.log

## GIT
HEAD: 16af57ad5ca6107d700e07b5d7ee8a1940f8d820

Commits sedan a31a54f0c59b490d066c65b04abc522a0a38a7c3:
```
16af57a feat(session369): pil till vald innervagg
```

Diff --stat a31a54f0c59b490d066c65b04abc522a0a38a7c3..HEAD:
```
 STATUS.md                                    |  18 +-
 docs/status_arkiv.md                         |   7 +
 startklart/generators/planritning_inomhus.py |  45 +++--
 startklart/rules/placering_zoner.py          | 111 ++++++++++++
 static/js/eldstad.js                         | 130 +++++++++++---
 tests/test_pil_innervagg_369.py              | 252 +++++++++++++++++++++++++++
 6 files changed, 509 insertions(+), 54 deletions(-)
```

## NYA OCH BORTTAGNA FILER
```
A	tests/test_pil_innervagg_369.py
```

## FALLNA KOMMANDON
- 2026-11-03T09:43:22Z  exit=2
  cmd: python3 scripts/baslinje.py a31a54f0c59b490d066c65b04abc522a0a38a7c3
  sista: baslinje.py: error: unrecognized arguments: a31a54f0c59b490d066c65b04abc522a0a38a7c3
- 2026-11-03T10:15:20Z  exit=1
  cmd: lsof -i :8000
  sista: 

Totalt per kommando (korningar/fallna):
- 1 korningar, 1 fallna: python3 scripts/baslinje.py a31a54f0c59b490d066c65b04abc522a0a38a7c3
- 1 korningar, 1 fallna: lsof -i :8000

## PRODUKTIONSKOMMANDON
(inga)

## PYTEST
- 2026-11-03T09:50:14Z  25 passed, 7 skipped, 5 warnings in 2.24s
- 2026-11-03T09:54:20Z  16 passed, 5 warnings in 104.34s (0:01:44)
- 2026-11-03T09:56:12Z  109 passed, 6 warnings in 739.29s (0:12:19)
- 2026-11-03T10:14:56Z  5 passed in 0.11s

## SKIPPADE
- 2026-11-03T09:50:14Z  7 skipped
- 2026-11-03T09:54:20Z  0 skipped
- 2026-11-03T09:56:12Z  0 skipped
- 2026-11-03T10:14:56Z  0 skipped
INGEN HEL SVIT

## TESTER SOM ERSATTER NAGOT
- tests/test_pil_innervagg_369.py: .fulfill(=1

## KORMAPPAR

### output/e2e_369

#### output/e2e_369
```
      126625  plan_framfor.png
      125712  plan_framfor_vanster.png
        7590  skarmar.py
       90131  steg3_framfor_iphone.png
      115023  steg3_framfor_vanster_dator.png
```
