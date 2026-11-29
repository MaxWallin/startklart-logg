# Session 650 — Avslutsrapport

## BBT — spara
Status: OK

git status --porcelain + HEAD:
```
 M static/index.html
 M static/js/eldstad.js
 M static/js/map.js
?? tests/test_inget_register_648.py
?? tests/test_vald_byggnad_647.py
```
```
aefb0acf820cfeed578d92babd81b017196c02bb
```

Exakt de fem filer specifikationen anger. Inget annat i arbetskatalogen.

Patch + kopior skapade i output/parkerat_647_648/:
```
   15371 /Users/max/StartKlart/output/parkerat_647_648/647_648.patch
    2412 /Users/max/StartKlart/output/parkerat_647_648/test_vald_byggnad_647.py
    2054 /Users/max/StartKlart/output/parkerat_647_648/test_inget_register_648.py
   19837 total
```

git diff --stat:
```
 static/index.html    | 52 ++++++++++++++++++++++++++--------------------------
 static/js/eldstad.js | 33 ++++-----------------------------
 static/js/map.js     |  2 +-
 3 files changed, 31 insertions(+), 56 deletions(-)
```

git apply --check --reverse (kontroll att patchen kan laggas pa igen):
```
(tom utdata, exit 0 = lyckades)
```

Nyckelord: patch

## BBU — aterstall
Status: OK

git checkout -- static/index.html static/js/eldstad.js static/js/map.js:
```
(tom utdata)
```

rm tests/test_vald_byggnad_647.py tests/test_inget_register_648.py:
```
(tom utdata)
```

git apply --check mot ren aefb0ac:
```
(tom utdata, exit 0 = lyckades)
```

git status --porcelain (ren, output/ ar gitignorerad):
```
(tom utdata)
```

check-ignore bekraftar att output/parkerat_647_648/ ar ignorerad:
```
/Users/max/StartKlart/output/parkerat_647_648/647_648.patch
```

Inget committat pa main. Ingen deploy.

Nyckelord: SAMLAT

## Forslag
- Nar 647/648 ska tas upp igen: `git apply output/parkerat_647_648/647_648.patch` + `cp output/parkerat_647_648/test_*.py tests/`. Testerna sparrade ursprungligen pa borttagna texter — Max beslutar om texterna ska uppdateras eller testerna justeras innan ny korning.

## HEAD
- HEAD main lokalt: aefb0acf820cfeed578d92babd81b017196c02bb
- origin/main: aefb0acf820cfeed578d92babd81b017196c02bb
- git status: ren (output/ ignorerad)
- VPS: ej kontrollerad

SAMLAT
