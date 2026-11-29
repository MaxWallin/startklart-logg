# Rapport session 605 - Natt 2026-11-23

Natt-session. Gren natt/2026-11-23. Bara scripts/granska.py och scripts/granska_kort.py. Ingen deploy.

## ASZ - Gren
Status: OK

```
On branch main
nothing to commit, working tree clean
```

```
Already on 'main'
Already up to date.
49e740e
```

```
Switched to a new branch 'natt/2026-11-23'
To https://github.com/MaxWallin/StartKlart.git
 * [new branch]      natt/2026-11-23 -> natt/2026-11-23
```

```
natt/2026-11-23
```

## ATA - Natt-gren i granskningen
Status: OK

Beroenden (tester som namner granska):
```
tests/test_granska.py
tests/test_granska_194.py
tests/test_granska_kort.py
tests/test_granska_kort_191.py
tests/test_granska_kort_192.py
tests/test_sparrhook_603.py
tests/test_ko_bevakare.py
tests/test_hook_sakerhet_413.py
tests/test_bevakare_kvot_245.py
tests/test_ko_las_dod.py
tests/test_ko_utloggning.py
tests/test_loggskydd.py
scripts/ko/bevakare.py (anropar med --bas/--head-fore/--head-efter)
```

Baslinje fore andring (603 backad till output/korningar/605/backup/):
```
SKREV /Users/max/StartKlart/output/granskning/603.md
SKREV /Users/max/StartKlart/output/granskning/603_kort.md
```

py_compile bada: OK. Ren ASCII bekraftad.

Regression efter andring (diff mot fore_603* ska vara tom):
```
DIFF TOMT
```

Backup aterstallt:
```
CMP TOMT
```

Pytest (granska-tester + beroende tester):
```
38 passed in 14.22s
104 passed in 21.47s
```

git diff --stat (bara de tva skripten):
```
 scripts/granska.py      | 63 +++++++++++++++++++++++++++++++++++--------------
 scripts/granska_kort.py | 35 +++++++++++++++++++++++++++
 2 files changed, 80 insertions(+), 18 deletions(-)
```

Commit + push:
```
[natt/2026-11-23 eeee0bf] Natt: granskning visar natt-grenens commits (605)
   49e740e..eeee0bf  natt/2026-11-23 -> natt/2026-11-23
```

## ATB - Avslut och prov
Status: OK

pytest test_docs_storlek:
```
5 passed in 0.12s
```

git checkout main + status:
```
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
49e740e
```

Prov pa main med natt-grenens skript (ROT = repo-roten):

Ur 605.md:
```
Gren: origin/natt/2026-11-23 (ur rapport.md, session 605-logik)
HEAD: eeee0bf597f08dac9944ee6bc35bd34d4d99d7e0
```

Ur 605_kort.md:
```
## COMMITS
Gren: origin/natt/2026-11-23 (ur rapport.md)
eeee0bf Natt: granskning visar natt-grenens commits (605)
```

HEAD natt/2026-11-23:        eeee0bf597f08dac9944ee6bc35bd34d4d99d7e0
origin/natt/2026-11-23:      eeee0bf597f08dac9944ee6bc35bd34d4d99d7e0
origin/main:                 49e740e7d136dde4de3c255fdac935fd3b34fa1c
git branch --show-current:   main
git status --short scripts/: (tomt)

SAMLAT: OK

## Forslag
- Later bevakaren fortsatt anropa granska.py och granska_kort.py pa main; _natt_gren plockar upp natt-grenen ur rapport.md automatiskt.
- Overvag att skriva en kort anteckning i docs/ref om att regex 'natt/\\d{4}-\\d{2}-\\d{2}' maste finnas i rapport.md for att granskning ska folja natt-grenens commits.
