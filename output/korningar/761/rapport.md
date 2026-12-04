## BNY
Nyckelord: diff

```
$ git status
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean

$ git rev-parse HEAD
629450730fccb939ef5391b8ea9aa52fb0407a3d

$ git rev-parse origin/main
629450730fccb939ef5391b8ea9aa52fb0407a3d

$ git log --format='%H' 78e2d5f..origin/natt/2026-12-03
16993a4771183a56e939d71db04cb3cb1ac0755b

$ git diff --stat 78e2d5f 16993a4
 .gitignore                            |  1 +
 scripts/skordare_290/omprova_pass2.py |  4 +++
 tests/test_omprova_pass2_757.py       | 55 +++++++++++++++++++++++++++++++++++
 3 files changed, 60 insertions(+)
```

Status: OK

## BNZ
Nyckelord: cherry-pick

```
$ git cherry-pick 16993a4
[main 88ba5cb] 757 natt: logs/server.pid i gitignore + omprova_pass2 sedda-mangd
 3 files changed, 60 insertions(+)
 create mode 100644 tests/test_omprova_pass2_757.py

$ git log --oneline -3
88ba5cb 757 natt: logs/server.pid i gitignore + omprova_pass2 sedda-mangd
6294507 docs: uppdatera CLAUDE.md och STATUS.md
78e2d5f Ko 753: 0114 Upplands Vasby ej valbar tills ritmotor sektion/gavel (17 pilotkommuner)
```

Status: OK (ingen konflikt)

## BOA
Nyckelord: passed

```
FAS A RESULTAT: passed=71 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=71 failed=0 errors=0 skipped=0
```

Status: OK (failed=0 errors=0)

## BOB
Nyckelord: origin

```
$ git push origin main
To https://github.com/MaxWallin/StartKlart.git
   6294507..88ba5cb  main -> main

$ git push origin --delete natt/2026-12-03
To https://github.com/MaxWallin/StartKlart.git
 - [deleted]         natt/2026-12-03

HEAD: 88ba5cb626400605dab829ef87281018590b878e
origin/main: 88ba5cb626400605dab829ef87281018590b878e
```

Status: OK

## HEAD
- Lokalt: 88ba5cb
- origin/main: 88ba5cb
- VPS: 78e2d5f (prod kor 78e2d5f enligt CLAUDE.md; ingen deploy i denna session)

## Forslag
- Nasta deploy kan ta in 88ba5cb (innehaller logs/server.pid i .gitignore + omprova_pass2 sedda-mangd). Ej bradskande - ingen produktkod paverkad.
- STATUS.md kan uppdateras i nasta docs-commit med att natt/2026-12-03 nu ar ihopslagen och fjarrgrenen borttagen.
