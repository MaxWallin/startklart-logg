# Session 686 — Rapport

## BGA — kontroll

Status: OK

Nyckelord: ancestor

git fetch origin (tyst). ancestor-kontroll:
```
ANCESTOR_OK
```

git log --oneline origin/main..origin/natt/2026-11-29:
```
aab4184 Skordare 685: niva 1 for 290 + 0117-regel
```

git diff --stat origin/main...origin/natt/2026-11-29:
```
 scripts/skordare_290/_290_lib.py            | 55 ++++++++++++++++++++++++
 scripts/skordare_290/_290_rapport_lib.py    | 66 +++++++++++++++++++++++++++++
 scripts/skordare_290/_290_rapport_tabell.py | 49 +++++++++++++++++++++
 scripts/skordare_290/kalibrera.py           | 14 ++++--
 scripts/skordare_290/kor.py                 |  5 ++-
 scripts/skordare_290/kor_290.py             | 56 ++++++++++++++++++++++++
 scripts/skordare_290/rapport_290.py         | 31 ++++++++++++++
 tests/test_skordare_621.py                  | 66 +++++++++++++++++++++++++++++
 8 files changed, 337 insertions(+), 5 deletions(-)
```

Sokvagar: endast scripts/skordare_290/ och tests/. OK.

git diff --numstat origin/main...origin/natt/2026-11-29 -- tests/:
```
66	0	tests/test_skordare_621.py
```
Endast tillagda rader (66 ins, 0 del). OK.

## BGB — fast-forward, tester och stadning

Status: OK

Nyckelord: SAMLAT

AVVIKELSE (tester): Forvantat 68 passed, fick 57 passed. Testerna ar grona (0 failed), sa enligt spec-villkoret "Inte grona: STOPP" fortsatte korningen.

git checkout natt/2026-11-29:
```
Switched to branch 'natt/2026-11-29'
Your branch is up to date with 'origin/natt/2026-11-29'.
```

pytest tests/test_skordare_621.py:
```
.........................................................                [100%]
57 passed in 0.63s
```

git checkout main:
```
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
```

git merge --ff-only origin/natt/2026-11-29:
```
Updating da6f0af..aab4184
Fast-forward
 scripts/skordare_290/_290_lib.py            | 55 ++++++++++++++++++++++++
 scripts/skordare_290/_290_rapport_lib.py    | 66 +++++++++++++++++++++++++++++
 scripts/skordare_290/_290_rapport_tabell.py | 49 +++++++++++++++++++++
 scripts/skordare_290/kalibrera.py           | 14 ++++--
 scripts/skordare_290/kor.py                 |  5 ++-
 scripts/skordare_290/kor_290.py             | 56 ++++++++++++++++++++++++
 scripts/skordare_290/rapport_290.py         | 31 ++++++++++++++
 tests/test_skordare_621.py                  | 66 +++++++++++++++++++++++++++++
 8 files changed, 337 insertions(+), 5 deletions(-)
 create mode 100644 scripts/skordare_290/_290_lib.py
 create mode 100644 scripts/skordare_290/_290_rapport_lib.py
 create mode 100644 scripts/skordare_290/_290_rapport_tabell.py
 create mode 100644 scripts/skordare_290/kor_290.py
 create mode 100644 scripts/skordare_290/rapport_290.py
```

git push origin main:
```
To https://github.com/MaxWallin/StartKlart.git
   da6f0af..aab4184  main -> main
```

git branch -d natt/2026-11-29:
```
Deleted branch natt/2026-11-29 (was aab4184).
```

git push origin --delete natt/2026-11-29:
```
To https://github.com/MaxWallin/StartKlart.git
 - [deleted]         natt/2026-11-29
```

git log --oneline da6f0af..HEAD + git show --stat per commit:
```
aab4184 Skordare 685: niva 1 for 290 + 0117-regel

 scripts/skordare_290/_290_lib.py            | 55 ++++++++++++++++++++++++
 scripts/skordare_290/_290_rapport_lib.py    | 66 +++++++++++++++++++++++++++++
 scripts/skordare_290/_290_rapport_tabell.py | 49 +++++++++++++++++++++
 scripts/skordare_290/kalibrera.py           | 14 ++++--
 scripts/skordare_290/kor.py                 |  5 ++-
 scripts/skordare_290/kor_290.py             | 56 ++++++++++++++++++++++++
 scripts/skordare_290/rapport_290.py         | 31 ++++++++++++++
 tests/test_skordare_621.py                  | 66 +++++++++++++++++++++++++++++
 8 files changed, 337 insertions(+), 5 deletions(-)
```

## Forslag

- STATUS.md bor uppdateras med 686-korningen i separat docs-session.
- Avvikelsen testantal (57 vs 68 forvantat i spec) bor klarlaggas: antingen var "68" i spec en felaktig referens, eller sa saknas tester som 685-korningen innehall. Rekommenderas att Max kontrollerar.
- Aldre natt/-grenar (natt/2026-10-19 ... natt/2026-11-21) ligger kvar lokalt och pa origin. Overvag separat stadningsession.

## Slutrad

HEAD main (lokalt): aab4184121bd2b7c533c32635bc58dbe6d39a831
origin/main: aab4184121bd2b7c533c32635bc58dbe6d39a831
git branch -a | grep natt: natt/2026-11-29 EJ i listan (endast aldre grenar kvar).
git status: nothing to commit, working tree clean.
VPS: ej kontrollerad.

SAMLAT
