# Session 643 — Ihopslagning natt/2026-11-26 (skordaren) pa main

## BBF — rebase

Status: OK

Fetch, log och diff (bara scripts/skordare_290/, tests/test_skordare_621.py):

```
$ git fetch origin
(ingen utdata)

$ git log --oneline origin/main..origin/natt/2026-11-26
3d55141 Skordare 640: h2/h3-sektion och Ostersund

$ git diff --stat origin/main...origin/natt/2026-11-26
 scripts/skordare_290/kor.py           |  14 +++-
 scripts/skordare_290/sok.py           |  61 ++++++++++++++++-
 scripts/skordare_290/sok_ostersund.py | 123 ++++++++++++++++++++++++++++++++++
 tests/test_skordare_621.py            |  43 ++++++++++++
 4 files changed, 235 insertions(+), 6 deletions(-)
```

Checkout + rebase:

```
$ git checkout natt/2026-11-26
Switched to branch 'natt/2026-11-26'
Your branch is up to date with 'origin/natt/2026-11-26'.

$ git rebase origin/main
Rebasing (1/1)
Successfully rebased and updated refs/heads/natt/2026-11-26.
```

Tester:

```
$ python3 -m pytest -q tests/test_skordare_621.py tests/test_grundprofil_620.py tests/test_docs_storlek.py
..........................................................               [100%]
58 passed in 0.63s
```

Nya hashar:

```
$ git log --oneline origin/main..HEAD
ee7b7d9 Skordare 640: h2/h3-sektion och Ostersund

$ git show --stat --format='%h %s' ee7b7d9
ee7b7d9 Skordare 640: h2/h3-sektion och Ostersund

 scripts/skordare_290/kor.py           |  14 +++-
 scripts/skordare_290/sok.py           |  61 ++++++++++++++++-
 scripts/skordare_290/sok_ostersund.py | 123 ++++++++++++++++++++++++++++++++++
 tests/test_skordare_621.py            |  43 ++++++++++++
 4 files changed, 235 insertions(+), 6 deletions(-)
```

Nyckelord: rebase.

## BBG — fast-forward och stadning

Status: OK

Fast-forward och push:

```
$ git checkout main
Switched to branch 'main'
Your branch is up to date with 'origin/main'.

$ git merge --ff-only natt/2026-11-26
Updating da2caef..ee7b7d9
Fast-forward
 scripts/skordare_290/kor.py           |  14 +++-
 scripts/skordare_290/sok.py           |  61 ++++++++++++++++-
 scripts/skordare_290/sok_ostersund.py | 123 ++++++++++++++++++++++++++++++++++
 tests/test_skordare_621.py            |  43 ++++++++++++
 4 files changed, 235 insertions(+), 6 deletions(-)
 create mode 100644 scripts/skordare_290/sok_ostersund.py

$ git push origin main
To https://github.com/MaxWallin/StartKlart.git
   da2caef..ee7b7d9  main -> main
```

Branchradering: forsta forsoket `git branch -d natt/2026-11-26` nekades for att den lokala referensen pekade pa pre-rebase-hashen 3d55141 som inte ar i origin/natt/2026-11-26 langre. Fixat genom att radera origin forst, sedan lokalt (fortfarande med `-d`, inte `-D`).

```
$ git branch -d natt/2026-11-26
warning: not deleting branch 'natt/2026-11-26' that is not yet merged to
         'refs/remotes/origin/natt/2026-11-26', even though it is merged to HEAD.
error: The branch 'natt/2026-11-26' is not fully merged.

$ git push origin --delete natt/2026-11-26
To https://github.com/MaxWallin/StartKlart.git
 - [deleted]         natt/2026-11-26

$ git branch -d natt/2026-11-26
Deleted branch natt/2026-11-26 (was ee7b7d9).
```

Commits sedan fb740a0 (till nasta deployspec):

```
$ git log --oneline fb740a0..HEAD
ee7b7d9 Skordare 640: h2/h3-sektion och Ostersund
da2caef 642b: rita eldstad + streckad rokkanal aven vid befintlig skorsten

$ git show --stat --format= ee7b7d9
 scripts/skordare_290/kor.py           |  14 +++-
 scripts/skordare_290/sok.py           |  61 ++++++++++++++++-
 scripts/skordare_290/sok_ostersund.py | 123 ++++++++++++++++++++++++++++++++++
 tests/test_skordare_621.py            |  43 ++++++++++++
 4 files changed, 235 insertions(+), 6 deletions(-)

$ git show --stat --format= da2caef
 startklart/generators/fasadritning.py     | 31 ++++++++-----
 tests/test_fasad_befintlig_eldstad_642.py | 73 +++++++++++++++++++++++++++++++
 2 files changed, 94 insertions(+), 10 deletions(-)
```

Nyckelord: SAMLAT.

## Forslag

- Flera aldre natt/*-grenar ligger kvar lokalt och pa origin (2026-10-19…2026-11-21). Inte denna sessions scope, men kan stadas i en separat omgang.
- Forsta forsoket med `git branch -d` innan remote-delete ar onodigt vid rebase. Nasta ihopslagningsspec kan ange ordningen "push --delete forst, sedan branch -d" for att slippa det.

## HEAD / branches / status

```
$ git rev-parse HEAD
ee7b7d90f87e2b762e0d92c33b7e3eaed96d5b2b

$ git rev-parse origin/main
ee7b7d90f87e2b762e0d92c33b7e3eaed96d5b2b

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

Ingen natt/2026-11-26 lokalt eller pa origin.

```
$ git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

VPS ej kontrollerad.

SAMLAT
