# Granskning session 341

Bas: 09ff45e
Logg: /Users/max/StartKlart/logs/arkiv/k_20261030T212104Z.log, /Users/max/StartKlart/logs/arkiv/k_20261030T212927Z.log, /Users/max/StartKlart/logs/k.log

## GIT
HEAD: e80dcccec1e46525a1b560e3aea8dd0dc209ad19

Commits sedan 09ff45e:
```
e80dccc fix(session341): faltordning trakt enhet block
```

Diff --stat 09ff45e..HEAD:
```
 STATUS.md                     |  23 +++----
 docs/status_arkiv.md          |  12 ++++
 static/index.html             |  32 ++++-----
 tests/test_faltordning_341.py | 155 ++++++++++++++++++++++++++++++++++++++++++
 4 files changed, 192 insertions(+), 30 deletions(-)
```

## NYA OCH BORTTAGNA FILER
```
A	tests/test_faltordning_341.py
```

## FALLNA KOMMANDON
- 2026-10-30T21:27:27Z  exit=1
  cmd: env KARTBAKGRUND=flygbild python3 -m pytest tests/test_rivning_karta_238.py tests/test_rivning_karttext_260.py -q -rs
  sista: 4 failed, 4 passed in 72.40s (0:01:12)
- 2026-10-30T21:29:04Z  exit=1
  cmd: python3 scripts/baslinje.py
  sista: STOPP: arbetskatalogen ar inte ren

Totalt per kommando (korningar/fallna):
- 1 korningar, 1 fallna: env KARTBAKGRUND=flygbild python3 -m pytest tests/test_rivning_karta_238.py tests/test_rivning_karttext_260.py -q -rs
- 2 korningar, 1 fallna: python3 scripts/baslinje.py

## PRODUKTIONSKOMMANDON
(inga)

## PYTEST
- 2026-10-30T21:24:58Z  52 passed, 4 skipped, 1 warning in 105.16s (0:01:45)
- 2026-10-30T21:27:27Z  4 failed, 4 passed in 72.40s (0:01:12)
- 2026-10-30T21:29:41Z  52 passed, 4 skipped, 1 warning in 102.90s (0:01:42)
- 2026-10-30T21:33:34Z  5 passed in 0.10s

## SKIPPADE
- 2026-10-30T21:24:58Z  4 skipped
- 2026-10-30T21:27:27Z  0 skipped
- 2026-10-30T21:29:41Z  4 skipped
- 2026-10-30T21:33:34Z  0 skipped
INGEN HEL SVIT

## TESTER SOM ERSATTER NAGOT
- tests/test_faltordning_341.py: .fulfill(=2

## KORMAPPAR

### output/e2e_341

#### output/e2e_341
```
       58606  steg1_eldstad_1280x900.png
       45276  steg1_eldstad_390x844.png
       58976  steg1_rivning_1280x900.png
       46687  steg1_rivning_390x844.png
```
