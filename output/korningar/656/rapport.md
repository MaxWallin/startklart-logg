# Session 656 - Ihopslagning natt/2026-11-27 (653 + 655) pa main

## BCG - kontroll

Status: OK

Spec: 1726 bytes (korrekt).

output/ko/655/: KLAR finns (och PAGAR). Ingen STOPP-situation.

git fetch origin: tyst (OK).

Ancestor-kontroll:
```
ANCESTOR_OK
```

Commits pa grenen:
```
3b1769e Ko 655: vakten ser sessioner med bokstavssuffix
0162bb8 Skordare 653: komplettering ur sidan och sok_kommun
```

Diff-stat:
```
 scripts/ko/vakt.py                    |   2 +-
 scripts/skordare_290/kor.py           |  16 +++-
 scripts/skordare_290/sok.py           |  31 +++++++-
 scripts/skordare_290/sok_kommun.py    | 135 ++++++++++++++++++++++++++++++++++
 scripts/skordare_290/sok_ostersund.py | 115 ++---------------------------
 tests/test_skordare_621.py            |  44 +++++++++++
 tests/test_vakt_sessionsnamn_655.py   |  49 ++++++++++++
 7 files changed, 276 insertions(+), 116 deletions(-)
```
Alla sokvagar inom scripts/skordare_290/, scripts/ko/vakt.py, tests/. OK.

Diff vakt.py (exakt en andrad rad, regex utokad):
```
-        if not os.path.isdir(mapp) or not re.fullmatch(r'\d+', n):
+        if not os.path.isdir(mapp) or not re.fullmatch(r'\d+[b-z]?', n):
```

Nyckelord: ancestor

## BCH - fast-forward, tester och stadning

Status: OK

Testfiler korda (lista fore kornig):
- tests/test_skordare_621.py
- tests/test_vakt_sessionsnamn_655.py
- tests/test_bevakare_449.py
- tests/test_bevakare_avbruten.py
- tests/test_bevakare_kvot_245.py
- tests/test_ko_bevakare.py
- tests/test_ko_deploy_godkand.py
- tests/test_ko_las_dod.py
- tests/test_ko_specmall_310.py
- tests/test_ko_utloggning.py
- tests/test_ko_utloggning_toolresult.py
- tests/test_ko_vakt.py
- tests/test_mejl_vakt_555.py
- tests/test_neon_vakt_191.py

Pytest-slutrad:
```
131 passed, 1 warning in 42.45s
```

Fast-forward merge:
```
Switched to branch 'main'
Updating aefb0ac..3b1769e
Fast-forward
```

Push:
```
To https://github.com/MaxWallin/StartKlart.git
   aefb0ac..3b1769e  main -> main
```

Branch-radering:
```
Deleted branch natt/2026-11-27 (was 3b1769e).
To https://github.com/MaxWallin/StartKlart.git
 - [deleted]         natt/2026-11-27
```

git status:
```
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

Mergade commits (per commit, show --stat):

0162bb8:
```
0162bb8 Skordare 653: komplettering ur sidan och sok_kommun

 scripts/skordare_290/kor.py           |  16 +++-
 scripts/skordare_290/sok.py           |  31 +++++++-
 scripts/skordare_290/sok_kommun.py    | 135 ++++++++++++++++++++++++++++++++++
 scripts/skordare_290/sok_ostersund.py | 115 ++---------------------------
 tests/test_skordare_621.py            |  44 +++++++++++
 5 files changed, 226 insertions(+), 115 deletions(-)
```

3b1769e:
```
3b1769e Ko 655: vakten ser sessioner med bokstavssuffix

 scripts/ko/vakt.py                  |  2 +-
 tests/test_vakt_sessionsnamn_655.py | 49 +++++++++++++++++++++++++++++++++++++
 2 files changed, 50 insertions(+), 1 deletion(-)
```

Nyckelord: SAMLAT

## Slut

HEAD lokalt (main): 3b1769e758290369208ea18478e2345750a1f787
origin/main:        3b1769e758290369208ea18478e2345750a1f787
git branch -a | grep natt (sokt: 2026-11-27): ingen traff (branch borttagen); ovriga aldre natt-grenar finns kvar (orort).
git status: ren (se BCH).
VPS: ej kontrollerad (per spec).

SAMLAT

## Forslag

- Aldre natt-grenar (natt/2026-10-19 ... natt/2026-11-21) ligger kvar lokalt och pa origin. Overvag en gallring (utanfor denna session).
- Inga andra forslag; deployen vantar pa separat spec.
