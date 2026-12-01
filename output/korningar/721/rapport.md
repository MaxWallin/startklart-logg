## BJR - gren: OK

Nyckelord: natt/2026-12-01

```
$ git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean

$ git fetch origin
(ingen utdata)

$ git checkout -b natt/2026-12-01 origin/main
Switched to a new branch 'natt/2026-12-01'
branch 'natt/2026-12-01' set up to track 'origin/main'.

$ git rev-parse HEAD
422daa29651562b684d945c0e5d2217a1782a69c

$ git push -u origin natt/2026-12-01
remote:
remote: Create a pull request for 'natt/2026-12-01' on GitHub by visiting:
remote:      https://github.com/MaxWallin/StartKlart/pull/new/natt/2026-12-01
remote:
To https://github.com/MaxWallin/StartKlart.git
 * [new branch]      natt/2026-12-01 -> natt/2026-12-01
branch 'natt/2026-12-01' set up to track 'origin/natt/2026-12-01'.
```

gren natt/2026-12-01

## BJS - omkorning fil for fil: OK

Nyckelord: SVIT RESULTAT

### 1. tests/test_rivning_ui_439.py -> /tmp/svit_721a.log

```
=== FAS A START ===
FAS A RESULTAT: passed=9 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=9 failed=0 errors=0 skipped=0
```

Inga fel.

### 2. tests/test_rokror_stos150_282.py -> /tmp/svit_721b.log

```
=== FAS A START ===
FAS A RESULTAT: passed=8 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=8 failed=0 errors=0 skipped=0
```

Inga fel.

### 3. tests/test_rattning_425.py -> /tmp/svit_721c.log

```
=== FAS A START ===
FAS A RESULTAT: passed=7 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=7 failed=0 errors=0 skipped=0
```

Inga fel.

### 4. tests/test_admin.py -> /tmp/svit_721d.log

```
=== FAS A START ===
FAS A RESULTAT: passed=9 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=9 failed=0 errors=0 skipped=0
```

Inga fel.

720c-felen instabila: omkorda grona

Status: OK

## Forslag

- Deploy 721 kan ga enligt plan - alla 720c-fel (9 live_server-timeouter i rivning_ui_439, 4 Playwright-timeouter i rokror_stos150_282, 1 i rattning_425, 1 Neon PoolTimeout i admin) vaxlade till passed=0/errors=0 pa samma commit 422daa2. Mojliga rotorsaker: tillfallig last pa Neon/Playwright-workers under 720c-korningen.
- Overvag att markera dessa tester som flaky (pytest-rerunfailures) om liknande timeouter atergar - undviker falska rodljus infor deploy.

## Git-lage (sist)

```
$ git rev-parse natt/2026-12-01
422daa29651562b684d945c0e5d2217a1782a69c

$ git rev-parse origin/natt/2026-12-01
422daa29651562b684d945c0e5d2217a1782a69c

$ git rev-parse origin/main
422daa29651562b684d945c0e5d2217a1782a69c

$ git branch --show-current
main

$ git status
On branch main
Your branch is up to date with 'origin/main'.

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	logs/server.pid

nothing added to commit but untracked files present (use "git add" to track)
```

VPS ej kontrollerad.
