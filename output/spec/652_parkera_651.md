# Session 652 — Parkera de okommitterade andringarna fran 651 (Skydd C2a) som patch och aterstall arbetskatalogen (main ska vara ren infor natten). Ingen commit pa main.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BBT, BBU, exakt de och inga andra.

## Bakgrund
651 (Skydd C2a) STOPPade korrekt (10 befintliga tester kraver regeln i JS; Max fragas). Andringarna ligger okommitterade i /Users/max/StartKlart: M startklart/routes/eldstad.py, M static/index.html, M static/js/eldstad.js, ?? startklart/rules/konstruktionshandling.py, ?? tests/fixtures/konstruktionshandling_651.json, ?? tests/test_konstruktionshandling_651.py. HEAD = origin/main = aefb0ac.

## BBT — spara
1. git status --porcelain och git rev-parse HEAD: redovisa. Annat an exakt de sex filerna ovan (plus output/): STOPP, inget andras.
2. mkdir output/parkerat_651. git diff > output/parkerat_651/651.patch. cp de tre otrackade filerna dit (konstruktionshandling.py, konstruktionshandling_651.json, test_konstruktionshandling_651.py). Redovisa wc -c och git diff --stat.
3. Verifiera att patchen gar att lagga pa igen: git stash ar FORBJUDET; anvand i stallet git apply --check --reverse output/parkerat_651/651.patch (ska lyckas).
Nyckelord: patch.

## BBU — aterstall
1. git checkout -- startklart/routes/eldstad.py static/index.html static/js/eldstad.js. Ta bort startklart/rules/konstruktionshandling.py, tests/fixtures/konstruktionshandling_651.json och tests/test_konstruktionshandling_651.py (kopiorna finns i output/parkerat_651/).
2. git apply --check output/parkerat_651/651.patch (ska lyckas mot ren aefb0ac). git status ren (utom output/). Inget committas pa main.
Nyckelord: SAMLAT.
