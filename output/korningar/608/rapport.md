# Session 608 - Sviten gron efter 594-603

Spec `output/spec/608_svit_efter_594_603.md` (2868 B). Gren main. HEAD vid start lokalt = origin/main = `812438e`. Ingen deploy.

## ATI - Klassa de 13

Renderade undertexter via `_undertext` (rivningsguide) direkt ur modulen:

```
0117 anmalan: ['Rivningsanmalan', 'Osterakers kommun', 'Margretelund 13:4']
0117 lov:     ['Rivningslov', 'Osterakers kommun', 'Margretelund 13:4']
0162 lov Menja 6: ['Rivningslov', 'Danderyds kommun', 'Menja 6']
```
(citerade med ascii-fallback for rapporten; verkligt innehall har a/a/o).

Baslinjediff `tests/fixtures/kommunprofil_baslinje_571.json` vs `_dumpa()`:

```
@@ -4718,2 +4718,3 @@
         ],
+        "plan_skala": 100,
         "skorsten_kommuntext": "..."
---total diff lines: 6
```
Enda andringen: `per_kod.2580.krav_eldstad.plan_skala = 100` (fran 602b Lulea 1:100).

Kontext fran kallkod:
```
startklart/routes/eldstad.py:1181  'Ritningen f\u00f6ljer branschstandarden NVI 3000 och '
startklart/routes/eldstad.py:1474  'Ritningen f\u00f6ljer branschstandarden NVI 3000 och '
```
Normaliserad citat_norm:
```
"'ritningen f\u00f6ljer branschstandarden nvi 3000 och '"
```

Klassning:

| test | A/B | skal | atgard |
|---|---|---|---|
| test_pilotkommuner_180 (4) | A | 595/596 utvidgade piloten till 10 kommuner (Lulea+Ostersund) | uppdatera `_TEXT`+`_PILOT_NAMN` till 10 |
| test_etjanst:253 | A | 422-text speglar 10-kommunerslista | uppdatera forvantad `detail` till 10 |
| test_guide_rivning_rattning_246 (4) | A per spec (ingen `kommuns kommun`); passar efter 250-koden | se 250 |
| test_rivning_sista_sidan_250:80 | B | ingen dubblering i rendering; 595b bytte nominativ mot possessiv i rivningens undertext; test i spec-undantagen (ej tillaten att andra) | ratta koden: `_undertext` i `kundguide_rivning` aterstaller `kommunnamn + ' kommun'` |
| test_entreprenor_bara_namn_591:55 | A | 594-603 hojde `?v=20261122b` -> `?v=20261122e` i HTML | uppdatera forvantad strang |
| test_kommunprofil_571::baslinjen | A | bara `plan_skala=100` for 2580 (602b) | regenerera fixturen via `scripts/kommunprofil_baslinje_571.py` |
| test_regelgaranti_434:102 | A | Max beslut 2026-11-18: skorstenshojd enligt NVI 3000; de tva NVI-forekomsterna i `routes/eldstad.py` ar sanna | Edit `kanda_forekomster.json` - SPARRAD av hooken utan "Regelandring godkand" i spec; STOPP for den delen |

Ingen ny regression klassad B utanfor 595b/594-603 - de 13 fallna harrors direkt till session 594-603.

Status: OK.

## ATJ - Ratta och prova

Andringarna:

```
 startklart/generators/kundguide_rivning.py    | 6 ++----
 tests/fixtures/kommunprofil_baslinje_571.json | 1 +
 tests/test_entreprenor_bara_namn_591.py       | 4 ++--
 tests/test_etjanst.py                         | 2 +-
 tests/test_pilotkommuner_180.py               | 4 ++--
 5 files changed, 8 insertions(+), 9 deletions(-)
```

Hook-spar for regelandring (forsokt Edit pa `data/regler/_sparrar/kanda_forekomster.json`):

```
PreToolUse:Edit hook error: SPARR: regelfil far inte andras utan "Regelandring godkand: <id>" i prompten: data/regler/_sparrar/kanda_forekomster.json
```
Per spec: STOPP for den delen, ga inte runt. Inget forsok att kringga.

Lokal fokus-korning (13 tester + relaterade filer + frontend_kontrakt + kommunprofil_571 + regelgaranti_434):

```
tests/test_pilotkommuner_180.py ss....                                   [  6%]
tests/test_guide_rivning_rattning_246.py .....................................[ 46%]
tests/test_etjanst.py .............                                      [ 61%]
tests/test_rivning_sista_sidan_250.py ......                             [ 67%]
tests/test_entreprenor_bara_namn_591.py ....s                            [ 73%]
tests/test_kommunprofil_571.py ....                                      [ 77%]
tests/test_regelgaranti_434.py F
FAILED tests/test_regelgaranti_434.py::test_sparr1_inga_okanda_regelforekomster
============= 1 failed, 67 passed, 3 skipped, 1 warning in 11.02s ==============
```

Kontroll att angransande rivning/595b-tester inte regredierat:

```
tests/test_frontend_kontrakt.py ..........                               [ 10%]
tests/test_officiellt_namn_595b.py .....                                 [ 15%]
tests/test_kundguide_rivning_244.py ...............................     [ 48%]
tests/test_guide_rivning_fasadfoton_248.py ....................          [ 70%]
tests/test_firma_bock_459.py .................                           [ 88%]
tests/test_kalltext_451.py ...........                                   [100%]
======================= 94 passed, 5 warnings in 16.75s ========================
```

**SVIT RESULTAT** (`bash scripts/svit.sh 608`, EN gang; `/tmp/svit_608.log`):

```
FAS A RESULTAT: passed=4146 failed=1 errors=0 skipped=10
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4222 failed=1 errors=0 skipped=10
SVIT STOPP: skipped=10 failed=1 errors=0
```

Fallet test: `tests/test_regelgaranti_434.py::test_sparr1_inga_okanda_regelforekomster` (de tva nya NVI-forekomsterna i `startklart/routes/eldstad.py:1181,1474` har ingen matchande post i `_kanda_forekomster.json`; posten kunde inte laggas till i denna session pga sparrhooken).

Forvantat vs faktiskt: Forvantat failed=0; fick failed=1. AVVIKELSE (regelgaranti), motiverad av spec ("Sparras andringen av hooken: STOPP for den delen, ga inte runt").

Status: AVVIKELSE (failed=1; alla andra fallna fran 604 nu grona).

## ATK - Avslut

Commit + push:

```
[main 47e10f5] Svit gron efter 594-603 (608)
 5 files changed, 8 insertions(+), 9 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   812438e..47e10f5  main -> main
```

Granska:

```
SKREV /Users/max/StartKlart/output/granskning/608.md
```

Status: OK.

## Forslag

- Nasta session (med Max-godkand `Regelandring godkand: _kanda_forekomster`): lagg till de tva NVI-raderna i `data/regler/_sparrar/kanda_forekomster.json` for `startklart/routes/eldstad.py:1181,1474`; da blir sviten helt gron.
- Spec 608 klassade `test_rivning_sista_sidan_250:80` som "DUBBLERAD -> troligen B" men rendering visar ingen dubblering - skillnaden ar 595b:s skifte fran nominativ ('Danderyd kommun') till possessiv ('Danderyds kommun'). Lost genom att rulla tillbaka bara den enda raden i `kundguide_rivning._undertext`; eldstadens kundguide + fasadritningens namnruta behaller 595b:s officiella (possessiva) form. Skillnaden ar nu medveten: eldstadsguide + fasad = officiell form; rivningsguide = kort form. Om Max vill ha enhetlig possessiv overallt kravs test_rivning_sista_sidan_250 i tillatna-listan i en framtida spec.
- Spec hade for 246 "A" (uppdatera test till possessiv), men efter 250-koden ar bada tester grona utan test-andring eftersom KOMMUNNAMN[kod] + ' kommun' matchar. Dubbel andring hade splittrat loggiken i tva vagar; valt en consistens-vag.

## HEAD

- HEAD lokalt (main): `47e10f5` (`47e10f516fb1d4cbd70abdd7798dae6b86906a1f`).
- origin/main: `47e10f5` efter push (`812438e..47e10f5  main -> main`).
- git branch --show-current: `main`.
- `git status`:

```
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```
- VPS: EJ KONTROLLERAD.

SAMLAT: STOPP
