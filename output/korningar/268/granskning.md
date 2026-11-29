# Granskning session 268

Bas: 7990ea4
Logg: /Users/max/StartKlart/logs/arkiv/k_20261024T130535Z.log, /Users/max/StartKlart/logs/k.log

## GIT
HEAD: 28cbfa49b57f5ad108ae5cf71851c0d95599d1ff

Commits sedan 7990ea4:
```
28cbfa4 merge: gra/2026-10-24 (session 263 + 268) in main
e2ab8aa feat(session268): ljusgra bakgrund F3F4F6 i situationsplanens kartyta
a987408 feat(session263): KARTBAKGRUND='gra' hoppar flygbild i eldstad och rivning
```

Diff --stat 7990ea4..HEAD:
```
 STATUS.md                                |  40 ++++-----
 docs/status_arkiv.md                     |  24 +++++
 scripts/situationsplaner_263.py          |  73 ++++++++++++++++
 scripts/skarmbilder_263.py               | 109 +++++++++++++++++++++++
 scripts/verifiera_gra_268.py             | 145 ++++++++++++++++++++++++++++++
 startklart/config.py                     |   3 +
 startklart/generators/situationsplan.py  |   3 +
 startklart/routes/eldstad.py             |  11 ++-
 startklart/routes/fastighet.py           |   2 +
 startklart/routes/rivning.py             |   6 +-
 static/css/main.css                      |   1 +
 static/index.html                        |   2 +-
 static/js/map.js                         |  39 +++++++--
 tests/test_gra_karta_263.py              | 146 +++++++++++++++++++++++++++++++
 tests/test_karta_byggnader_255.py        |  30 +++++--
 tests/test_karta_gra_bakgrund_268.py     |  55 ++++++++++++
 tests/test_rivning_karta_236.py          |  12 ++-
 tests/test_rivning_karta_238.py          |   6 ++
 tests/test_rivning_karttext_260.py       |  13 ++-
 tests/test_rivning_pilot_laddning_257.py |   3 +
 20 files changed, 678 insertions(+), 45 deletions(-)
```

## NYA OCH BORTTAGNA FILER
```
A	scripts/situationsplaner_263.py
A	scripts/skarmbilder_263.py
A	scripts/verifiera_gra_268.py
A	tests/test_gra_karta_263.py
A	tests/test_karta_gra_bakgrund_268.py
```

## FALLNA KOMMANDON
- 2026-10-24T13:09:34Z  exit=1
  cmd: python3 -m pytest tests/test_karta_gra_bakgrund_268.py -v
  sista: ========================= 1 failed, 2 passed in 1.07s ==========================
- 2026-10-24T13:09:55Z  exit=1
  cmd: ls data/fastighet/
  sista: ls: data/fastighet/: No such file or directory
- 2026-10-24T13:09:56Z  exit=1
  cmd: ls data/byggnad/
  sista: ls: data/byggnad/: No such file or directory
- 2026-10-24T13:10:56Z  exit=1
  cmd: python3 scripts/verifiera_gra_268.py
  sista: ModuleNotFoundError: No module named 'startklart'
- 2026-10-24T13:11:00Z  exit=1
  cmd: bash -c PYTHONPATH=. python3 scripts/verifiera_gra_268.py
  sista: {"detail":"Not Found"}
- 2026-10-24T13:11:13Z  exit=1
  cmd: bash -c PYTHONPATH=. python3 scripts/verifiera_gra_268.py
  sista: {"detail":[{"type":"missing","loc":["body","block"],"msg":"Field required","input":null}]}
- 2026-10-24T13:11:44Z  exit=1
  cmd: bash -c PYTHONPATH=. python3 scripts/verifiera_gra_268.py
  sista: {"detail":"Fastighet ej hittad"}
- 2026-10-24T13:12:21Z  exit=1
  cmd: bash -c PYTHONPATH=. python3 scripts/verifiera_gra_268.py
  sista: {"detail":[{"type":"missing","loc":["body","kommun_kod"],"msg":"Field required","input":null},{"type":"missing","loc":["body","trakt"],"msg":"Field required","input":null},{"type":"missing","loc":["body","block"],"msg":"Field required","input":null},{"type":"missing","loc":["body","enhet"],"msg":"Field required","input":null},{"type":"missing","loc":["body","byggnad_lat"],"msg":"Field required","i
- 2026-10-24T13:13:39Z  exit=1
  cmd: git merge --no-ff gra/2026-10-24 -m merge: gra/2026-10-24 \(session 263 + 268\) in main
  sista: Automatic merge failed; fix conflicts and then commit the result.
- 2026-10-24T13:15:11Z  exit=1
  cmd: python3 -c $'\nimport sys\nwith open(\'STATUS.md\', \'r\', encoding=\'utf-8\') as fh:\n    lines = fh.readlines()\nstart = None\nfor i, l in enumerate(lines):\n    if l.startswith(\'## \\u23f3 Session 262\'):\n        start = i\n        break\nend = None\nfor i in range(start, len(lines)):\n    if l
  sista: TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'

Totalt per kommando (korningar/fallna):
- 5 korningar, 4 fallna: bash -c PYTHONPATH=. python3 scripts/verifiera_gra_268.py
- 2 korningar, 1 fallna: python3 -m pytest tests/test_karta_gra_bakgrund_268.py -v
- 1 korningar, 1 fallna: ls data/fastighet/
- 1 korningar, 1 fallna: ls data/byggnad/
- 1 korningar, 1 fallna: python3 scripts/verifiera_gra_268.py
- 1 korningar, 1 fallna: git merge --no-ff gra/2026-10-24 -m merge: gra/2026-10-24 \(session 263 + 268\) in main
- 1 korningar, 1 fallna: python3 -c $'\nimport sys\nwith open(\'STATUS.md\', \'r\', encoding=\'utf-8\') as fh:\n    lines = fh.readlines()\nstart = None\nfor i, l in enumerate(lines):\n    if l.startswith(\'## \\u23f3 Session 262\'):\n        start = i\n        break\nend = None\nfor i in range(start, len(lines)):\n    if l

## PRODUKTIONSKOMMANDON
(inga)

## PYTEST
- 2026-10-24T13:13:05Z  12 passed, 1 warning in 1.85s
- 2026-10-24T13:15:32Z  5 passed in 0.09s
- 2026-10-24T13:21:52Z  13 passed, 8 skipped in 0.41s
- 2026-10-24T13:55:59Z  2624 passed, 5 skipped, 59 warnings in 1782.48s (0:29:42)
- 2026-10-24T14:00:49Z  8 passed in 0.91s

## SKIPPADE
- 2026-10-24T13:13:05Z  0 skipped
- 2026-10-24T13:15:32Z  0 skipped
- 2026-10-24T13:21:52Z  8 skipped
- 2026-10-24T13:55:59Z  5 skipped (hel svit)
- 2026-10-24T14:00:49Z  0 skipped
FLER AN 1 SKIPPAD

## TESTER SOM ERSATTER NAGOT
- scripts/verifiera_gra_268.py: patch(=4
- tests/test_gra_karta_263.py: monkeypatch=26
- tests/test_karta_byggnader_255.py: .fulfill(=2
- tests/test_rivning_karta_236.py: .fulfill(=2
- tests/test_rivning_karta_238.py: .fulfill(=2
- tests/test_rivning_karttext_260.py: .fulfill(=2
- tests/test_rivning_pilot_laddning_257.py: .fulfill(=2

## KORMAPPAR
(inga)
