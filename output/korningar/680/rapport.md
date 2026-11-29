# Session 680 - Skydd: minifiering av static/js i Docker-bygget (esbuild)

## BFF - Dockerfile och lokal minifiering

Status: OK

Nyckelord: esbuild

Dockerfilen skrevs om till tva steg (jsmin -> python:3.12-slim) enligt specen. Lokal minifiering med npx esbuild@0.24.2 kordes direkt mot static/js (ingen docker-run behovdes).

Bytes fore/efter per fil, 13/13 filer:
```
admin_dop.js    48011 ->    34457
api.js             27 ->       25
attefall.js      6938 ->     5641
byggval.js       4150 ->     3088
eldstad.js     184162 ->   127423
kommuner.js     11307 ->     9752
map.js          14313 ->    10360
pilot.js         2868 ->     1812
pilotkoder.js    4357 ->     3060
rivning.js      24201 ->    17454
solceller.js    18623 ->    13035
ui.js           14148 ->    10784
wizard.js        8248 ->     5526
```

Filantal: 13 kalla, 13 minifierade.

Toppnivafunktionsnamn verifierade i varje minifierad fil (ingen saknas):
```
DONE
```

node --check mot varje minifierad fil, OK:
```
NODECHECK_DONE
```

## BFG - svit med minifierade filer

Status: STOPP (orsak: failed=78 vida over kanda instabila 362/475/463/355/532)

Nyckelord: minifierad

Backup gjord till output/korningar/680/js_orig, minifierade filer kopierade over static/js, cacheversion satt till v=20261128a (12 traffar).

Sviten kord EXAKT EN GANG, slutrader:
```
FAS A RESULTAT: passed=4412 failed=68 errors=0 skipped=10
FAS B1 RESULTAT: passed=64 failed=10 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=66 failed=10 errors=0 skipped=0
SVIT RESULTAT: passed=4478 failed=78 errors=0 skipped=10
SVIT STOPP: skipped=10 failed=78 errors=0
```

Orsak till misslyckandena: 78 tester inspekterar JS-kallkod med strangsokningar (t.ex. "id:'eldstad'" med enkla citattecken, "var RV_STIL", "function _rvHamtaOrtofoto", "h.name !== 'Kundguide'", "fd.append('eldstad_typ'" m.fl.). esbuild --minify normaliserar strangcitattecken (enkla -> dubbla), slar ihop flera var-deklarationer till en, och tar bort radbrytningar. Detta bryter mot vad testerna forvantar sig. Dessa tester ligger ej pa raden Tillatna testandringar (tests/test_dockerfile_python_306.py, tests/test_minifiering_680.py) och kan darfor inte justeras i denna session.

Forvantat failed==0 eller enbart i 362/475/463/355/532. Fick failed=78 utan traffar i listan.

Aterstallning av kallfilerna gjord direkt efterat. git diff --stat -- static/js:
```
(tom)
```

## BFH - tester och commit

Status: EJ KORD (orsak: BFG STOPP, svitens misslyckande forhindrar commit)

Nyckelord: SAMLAT

Dockerfile och static/index.html (cacheversion) atergar till origin-tillstandet via git checkout -- (ingen commit, inga nya testfiler skapade).

Parkerat i output/parkerat_680/:
- Dockerfile (det tva-stegs-bygget som testades)
- index.html (med v=20261128a)
- working_diff.patch (hela git diff vid stopp-tillfallet)

Loggar i output/korningar/680/: svit_full.log, fasA.log, fasB1.log, fasB2.log och js_orig/*.js.

## Forslag

1. Testbasen har 78 enhetstester som verifierar JS-beteende via raa strangsokningar i static/js/*.js (id:'...', var-namn, funktionskropp mellan '\n}\n'). For att minifiering ska fungera maste dessa tester antingen (a) kora mot en separat obearbetad kallkatalog (t.ex. src/js) som bundlas till static/js vid bygge, eller (b) skrivas om att assertera observerbart beteende (funktionsexport, tolkning med esprima/node --check, Playwright) i stallet for kallkodsstrangar. Alternativ (a) ar minst invasivt: lagga src/js (obearbetad) + static/js (byggd eller kopia), och peka om testerna till src/js. Detta kraver en egen spec.
2. esbuild utan --bundle och utan --format bevarar visserligen toppnivasymboler, men normaliserar citattecken och slar ihop var-statements - vilket spechen antog inte skedde. Specen bor forst uppdateras att antingen (i) exkludera kallstrang-tester ur sviten (t.ex. via @pytest.mark.kallkod + --ignore), eller (ii) adressera testbasen enligt punkt 1 innan minifiering kan ingridas i produktionsflodet.
3. Alternativt kan esbuild --minify-syntax hoppas over (bara --minify-whitespace), vilket bevarar quotes och var-statements men ger mindre vinst. Behover testas pa nytt.

## Slut

HEAD main: de20950
origin/main: de20950
git status:
```
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```
git diff --stat de20950..HEAD -- static/js:
```
(tom)
```

VPS ej kontrollerad.

SAMLAT
