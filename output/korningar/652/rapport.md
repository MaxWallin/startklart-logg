# Session 652 — Rapport

## BBT — spara
Status: OK

git status --porcelain + git rev-parse HEAD (exakt de sex filerna, HEAD = aefb0ac):
```
 M startklart/routes/eldstad.py
 M static/index.html
 M static/js/eldstad.js
?? startklart/rules/konstruktionshandling.py
?? tests/fixtures/konstruktionshandling_651.json
?? tests/test_konstruktionshandling_651.py
---HEAD---
aefb0acf820cfeed578d92babd81b017196c02bb
```

Patch + kopior sparade, wc -c och git diff --stat:
```
    6179 /Users/max/StartKlart/output/parkerat_651/651.patch
    1173 /Users/max/StartKlart/output/parkerat_651/konstruktionshandling.py
    7093 /Users/max/StartKlart/output/parkerat_651/konstruktionshandling_651.json
    2867 /Users/max/StartKlart/output/parkerat_651/test_konstruktionshandling_651.py
   17312 total
---DIFFSTAT---
 startklart/routes/eldstad.py | 13 +++++++++++++
 static/index.html            | 24 ++++++++++++------------
 static/js/eldstad.js         | 34 ++++++++++++++++++++--------------
 3 files changed, 45 insertions(+), 26 deletions(-)
```

git apply --check --reverse (ska lyckas):
```
REVERSE_CHECK_OK
```

Nyckelord: patch.

## BBU — aterstall
Status: OK

git checkout -- (tre spårade) + rm (tre otrackade):
```
DONE
```

git apply --check mot ren aefb0ac + git status --porcelain (ska vara ren utom output/, som är i .gitignore):
```
FORWARD_CHECK_OK
---STATUS---
```

Nyckelord: SAMLAT.

## Forslag
Inga. Patchen ligger i output/parkerat_651/651.patch (6179 bytes) med de tre otrackade filerna som kopior. Återapplicering: `git apply output/parkerat_651/651.patch` och `cp` tillbaka de tre otrackade filerna.

## Slut
HEAD main: aefb0acf820cfeed578d92babd81b017196c02bb
origin/main: aefb0acf820cfeed578d92babd81b017196c02bb
git status:
```
```
VPS ej kontrollerad.

SAMLAT
