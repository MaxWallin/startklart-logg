# Session 578 — Cacheversion 20261121a efter 574

## APG — andring

Nyckelord: 20261121a

git status / git log --oneline -3:
```
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
---
314703b Planritning: rubrik med vald skala (574b)
3d72146 Planritning: cirkel bort, Innervagg-etikett utanfor, alltid PDF (574)
62ad37a Tester: pilotlistor 8 kommuner (572b)
```

grep -rn '?v=2026' static/ (templates/ saknas):
```
static/index.html:9:<link rel='stylesheet' href='css/main.css?v=20261119a'>
static/index.html:1407:<script src='js/pilot.js?v=20261119a'></script>
static/index.html:1408:<script src='js/ui.js?v=20261119a'></script>
static/index.html:1409:<script src='js/api.js?v=20261119a'></script>
static/index.html:1410:<script src='js/map.js?v=20261119a'></script>
static/index.html:1411:<script src='js/kommuner.js?v=20261119a'></script>
static/index.html:1412:<script src='js/wizard.js?v=20261119a'></script>
static/index.html:1413:<script src='js/attefall.js?v=20261119a'></script>
static/index.html:1414:<script src='js/eldstad.js?v=20261119a'></script>
static/index.html:1415:<script src='js/byggval.js?v=20261119a'></script>
static/index.html:1416:<script src='js/rivning.js?v=20261119a'></script>
static/index.html:1417:<script src='js/solceller.js?v=20261119a'></script>
static/integritet.html:7:<link rel="stylesheet" href="css/main.css?v=20261004">
static/pilotkoder.html:7:<link rel='stylesheet' href='/css/main.css?v=20261026a'>
static/pilotkoder.html:55:<script src='/js/pilotkoder.js?v=20261026a'></script>
static/villkor.html:7:<link rel="stylesheet" href="css/main.css?v=20261004">
```

Andring: static/index.html, 12 forekomster av `?v=20261119a` -> `?v=20261121a`.
Inga andringar i integritet.html/pilotkoder.html/villkor.html (de har andra varden som test_cacheversion_519 inte kontrollerar, och spec sa byt bara 20261119a).

Verifiering efter edit:
```
# grep -c 20261121a static/index.html
12
# grep -c 20261119a static/index.html
0
```

Status: OK

## APH — tester, avslut

Nyckelord: SAMLAT

grep -l tester med '20261119a' eller 'cacheversion' under tests/:
```
/Users/max/StartKlart/tests//test_cacheversion_519.py
```

Endast `tests/test_cacheversion_519.py` tacker. Kort:
```
============================= test session starts ==============================
platform darwin -- Python 3.14.4, pytest-9.0.3, pluggy-1.6.0
collecting ... collected 2 items

tests/test_cacheversion_519.py::test_alla_v_har_samma_varde PASSED       [ 50%]
tests/test_cacheversion_519.py::test_v_nyare_an_senaste_js_css_commit PASSED [100%]

============================== 2 passed in 0.20s ===============================
```

Commit + push:
```
[main e25eb69] Cacheversion 20261121a efter 574 (578)
 1 file changed, 12 insertions(+), 12 deletions(-)

To https://github.com/MaxWallin/StartKlart.git
   314703b..e25eb69  main -> main
```

Status: OK

## Forslag

- Ingen. Specen begransar scope till 20261119a; ovriga sidor (integritet.html 20261004, pilotkoder.html 20261026a, villkor.html 20261004) ror inte eldstadsflodet och test_cacheversion_519 kontrollerar bara static/index.html.

## HEAD

- HEAD lokalt (main): `e25eb69feab904269478322e73532e0115b0d60d`
- origin/main EFTER push: `e25eb69feab904269478322e73532e0115b0d60d`
- VPS: ej kontrollerad (ingen deploy).

SAMLAT: OK
