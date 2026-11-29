# 628 - Sla ihop natt/2026-11-25 till main

## AXG - sla ihop

Status: OK

Nyckelord: merge

git fetch origin (tyst).

git status fore merge:
```
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

HEAD-kontroll (HEAD, origin/main, origin/natt/2026-11-25):
```
d9baa85e4fdc6b97628d22c2da53997a34a640c5
d9baa85e4fdc6b97628d22c2da53997a34a640c5
34fc6faa8f122932230e8f6f745c60167271d127
```

git merge-base --is-ancestor d9baa85 origin/natt/2026-11-25:
```
ANCESTOR_OK
```

git diff --stat d9baa85 34fc6fa:
```
 output/kartlaggning_621/kandidater.json |  10 ++
 output/kartlaggning_621/rapport.md      |  81 +++++++++++++++
 scripts/skordare_290/hamta.py           |  32 +++++-
 scripts/skordare_290/kommuner.py        |   2 +-
 scripts/skordare_290/kor.py             |  50 ++++++++--
 scripts/skordare_290/plattform.py       |   7 +-
 scripts/skordare_290/sok.py             | 170 +++++++++++++++++++++++++++-----
 tests/test_skordare_621.py              | 127 +++++++++++++++++++++++-
 8 files changed, 442 insertions(+), 37 deletions(-)
```
Alla filer ligger inom tillatna sokvagar (scripts/skordare_290/, tests/test_skordare_621.py, output/kartlaggning_621/).

git merge --ff-only 34fc6fa:
```
Updating d9baa85..34fc6fa
Fast-forward
 output/kartlaggning_621/kandidater.json |  10 ++
 output/kartlaggning_621/rapport.md      |  81 +++++++++++++++
 scripts/skordare_290/hamta.py           |  32 +++++-
 scripts/skordare_290/kommuner.py        |   2 +-
 scripts/skordare_290/kor.py             |  50 ++++++++--
 scripts/skordare_290/plattform.py       |   7 +-
 scripts/skordare_290/sok.py             | 170 +++++++++++++++++++++++++++-----
 tests/test_skordare_621.py              | 127 +++++++++++++++++++++++-
 8 files changed, 442 insertions(+), 37 deletions(-)
 create mode 100644 output/kartlaggning_621/kandidater.json
 create mode 100644 output/kartlaggning_621/rapport.md
```

git push origin main:
```
To https://github.com/MaxWallin/StartKlart.git
   d9baa85..34fc6fa  main -> main
```

## AXH - prova

Status: OK

Nyckelord: passed

pytest tests/test_skordare_621.py tests/test_grundprofil_620.py tests/test_docs_storlek.py -q:
```
........................................                                 [100%]
40 passed in 0.87s
```

HELA SVITEN KORS INTE (enligt spec).

## AXI - avslut

Status: OK

Nyckelord: SAMLAT

main == 34fc6fa och push lyckades, darfor raderas natt/2026-11-25.

git push origin --delete natt/2026-11-25:
```
To https://github.com/MaxWallin/StartKlart.git
 - [deleted]         natt/2026-11-25
```

git branch -d natt/2026-11-25:
```
Deleted branch natt/2026-11-25 (was 34fc6fa).
```

git checkout main:
```
Already on 'main'
Your branch is up to date with 'origin/main'.
```

git status efter:
```
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

## Forslag

Inga forslag. Mergen var ren fast-forward utan avvikelser.

## HEAD

HEAD main (lokalt): 34fc6faa8f122932230e8f6f745c60167271d127
origin/main: 34fc6faa8f122932230e8f6f745c60167271d127
git branch --show-current: main
VPS: ej kontrollerad.

SAMLAT
