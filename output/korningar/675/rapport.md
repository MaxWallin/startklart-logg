# Session 675 — Avslutsrapport

## BES — kontroll  Status: OK

Nyckelord: ancestor

### 1. git fetch origin + ancestor-kontroll
```
$ git fetch origin
$ git merge-base --is-ancestor origin/main origin/natt/2026-11-28 && echo "ANCESTOR OK"
ANCESTOR OK
```

### 2. log och diff --stat
```
$ git log --oneline origin/main..origin/natt/2026-11-28
4f4bf8c Skordare 673: PDF-filnamn som bilageindikation

$ git diff --stat origin/main...origin/natt/2026-11-28
 scripts/skordare_290/kor.py        | 16 ++++++-
 scripts/skordare_290/sok.py        | 88 ++++++++++++++++++++++++++++++++++++++
 scripts/skordare_290/sok_kommun.py | 56 ++++++++++++++++++------
 tests/test_skordare_621.py         | 49 +++++++++++++++++++++
 4 files changed, 195 insertions(+), 14 deletions(-)
```
Alla paths inom scripts/skordare_290/ och tests/.

### 3. tests/ bara tillagda rader (0 borttagna)
```
$ git diff --numstat origin/main...origin/natt/2026-11-28 -- tests/
49	0	tests/test_skordare_621.py
```

## BET — fast-forward, tester och stadning  Status: OK (med AVVIKELSE i testantal)

Nyckelord: SAMLAT

### 1. checkout natt/2026-11-28 + pytest test_skordare_621.py
```
$ git checkout natt/2026-11-28
Switched to branch 'natt/2026-11-28'
Your branch is up to date with 'origin/natt/2026-11-28'.

$ python3 -m pytest -q tests/test_skordare_621.py
.....................................................                    [100%]
53 passed in 0.41s
```
AVVIKELSE: Forvantat 64 passed (per spec), fick 53 passed. Alla grona, STOPP-kriteriet (inte grona) ej utlost. Fortsatte enligt regel.

### 2. git checkout main + git merge --ff-only
```
$ git checkout main
Switched to branch 'main'
Your branch is up to date with 'origin/main'.

$ git merge --ff-only origin/natt/2026-11-28
Updating 80f71c6..4f4bf8c
Fast-forward
 scripts/skordare_290/kor.py        | 16 ++++++-
 scripts/skordare_290/sok.py        | 88 ++++++++++++++++++++++++++++++++++++++
 scripts/skordare_290/sok_kommun.py | 56 ++++++++++++++++++------
 tests/test_skordare_621.py         | 49 +++++++++++++++++++++
 4 files changed, 195 insertions(+), 14 deletions(-)
```

### 3. push main + radera grenen
```
$ git push origin main
To https://github.com/MaxWallin/StartKlart.git
   80f71c6..4f4bf8c  main -> main

$ git branch -d natt/2026-11-28
Deleted branch natt/2026-11-28 (was 4f4bf8c).

$ git push origin --delete natt/2026-11-28
To https://github.com/MaxWallin/StartKlart.git
 - [deleted]         natt/2026-11-28

$ git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

### 4. git log --oneline 80f71c6..HEAD + git show --stat per commit
```
$ git log --oneline 80f71c6..HEAD
4f4bf8c Skordare 673: PDF-filnamn som bilageindikation

$ git show --stat --format='%h %s' 4f4bf8c
4f4bf8c Skordare 673: PDF-filnamn som bilageindikation

 scripts/skordare_290/kor.py        | 16 ++++++-
 scripts/skordare_290/sok.py        | 88 ++++++++++++++++++++++++++++++++++++++
 scripts/skordare_290/sok_kommun.py | 56 ++++++++++++++++++------
 tests/test_skordare_621.py         | 49 +++++++++++++++++++++
 4 files changed, 195 insertions(+), 14 deletions(-)
```

## Forslag
- Undersok varfor spec forvantade 64 passed men tests/test_skordare_621.py levererar 53 i miljon. Ingen regression i grona tester, men diskrepansen bor forstas (ev. conditional collection eller spec-skrivet felaktigt).

## Sist

HEAD lokalt (main): 4f4bf8c084c2a584edfecb4b5db99320cdad1e4e
origin/main:        4f4bf8c084c2a584edfecb4b5db99320cdad1e4e
VPS: ej kontrollerad.

```
$ git branch -a | grep natt
  natt/2026-10-19
  natt/2026-10-19b
  natt/2026-10-19c
  natt/2026-10-20
  natt/2026-10-22
  natt/2026-11-04
  natt/2026-11-18
  natt/2026-11-19
  natt/2026-11-20
  natt/2026-11-21
  remotes/origin/natt/2026-10-19
  remotes/origin/natt/2026-10-19b
  remotes/origin/natt/2026-10-19c
  remotes/origin/natt/2026-10-20
  remotes/origin/natt/2026-10-22
  remotes/origin/natt/2026-11-04
  remotes/origin/natt/2026-11-18
  remotes/origin/natt/2026-11-19
  remotes/origin/natt/2026-11-20
  remotes/origin/natt/2026-11-21
```
natt/2026-11-28 ej i listan — borttagen lokalt och pa origin.

```
$ git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

SAMLAT
