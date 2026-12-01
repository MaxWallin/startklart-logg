# Session 722 - Natt: skordarens andra pass, skarpare vinnarvillkor

gren natt/2026-12-01

## BJT - skarpare villkor

Status: OK

Nyckelord: pass2_godkand

Infort `pass2_godkand(html, url)` i `scripts/skordare_290/_pass2_lib.py` och bytt ut vinnarvillkoret pa alla fyra stallen i `scripts/skordare_290/andra_pass.py` (lage A kandidater, lage B navsida, lage B lankar_i_main-kandidater). Villkor: `ar_eldstadsspecifik(html)` OCH `innehall_ar_eldstad_anmalan(html)` OCH varken url eller sidtitel matchar `RADDNING_MON=raddningstj|r\u00e4ddningstj|brandskydd|/brand` (re.I). Fyra nya tester i `tests/test_skordare_621.py`:

```
tests/test_skordare_621.py ............................................. [ 67%]
......................                                                   [100%]

============================== 67 passed in 0.47s ==============================
```

Diff (import i _pass2_lib och andra_pass; vinnarvillkor):
```
 scripts/skordare_290/_pass2_lib.py    | 20 +++++++++-
 scripts/skordare_290/andra_pass.py    | 11 ++---
 scripts/skordare_290/omprova_pass2.py | 75 +++++++++++++++++++++++++++++++++++
 tests/test_skordare_621.py            | 37 +++++++++++++++++
 4 files changed, 136 insertions(+), 7 deletions(-)
```

## BJU - omprovning, samling, kalibrering och avslut

Status: AVVIKELSE

Nyckelord: SAMLAT

Nytt skript `scripts/skordare_290/omprova_pass2.py` kor via `hamta.hamta` (cache-hit for alla 6 koder) och flyttar falska till `andra/.avvisad/` + markor i `andra/.gjort/`. Utfall:

```
kod=0562 godkand=nej url=https://www.finspang.se/omsorgochtrygghet/beredskap-och-raddningstjanst/raddningstjanst/hem-och-fritid/eldning
  title=Eldning - Finspangs kommun
  huvud=Finspangs kommun Omsorg och trygghet Beredskap och raddningstjanst Raddningstjanst Hem och fritid Eldning Eldning Elda ar nagot vi manniskor gor ofta, bade ute och inne, men det ar viktigt att tanka p
kod=0885 godkand=nej url=https://www.borgholm.se/eldstader/
  title=Eldstader - Borgholms kommun
  huvud=Installera en ny eldstad Andringar som innebar ingrepp i befintlig murstock Byta branslelag (till exempel oljepanna till pelletspanna) Byta eller vasentligt andra skorsten Byta till en eldstad med an
kod=1277 godkand=ja url=https://www.astorp.se/bygga-bo-miljo-och-trafik/miljo-och-halsoskydd/vedeldning.html
  title=Vedeldning - Astorp
  huvud=Vedeldning Lyssna window.svDocReady(function() { ... })
kod=1287 godkand=ja url=https://www.trelleborg.se/bygga-bo-miljo/energi-och-varme/vedeldning/
  title=Vedeldning - Trelleborgs kommun
  huvud=Du ar har: Hem Bygga, bo och miljo Energi och varme Vedeldning Skriv ut Vedeldning Har kan du lasa om hur du bast eldar i din eldstad utan att stora dina grannar. Malet ar att minska negativ halsopave
kod=2023 godkand=ja url=https://www.malung-salen.se/bygga-bo-och-miljo/bygg-och-plan
  title=Bygg och plan | Malung-Salen
  huvud=Bygg och plan Bygglov, adresser, detaljplanering, oversiktsplanering, kartor, inmatning, anmalan om eldstad m.m. ...
kod=2560 godkand=nej url=https://www.alvsbyn.se/bygga-bo-och-miljo/bygga-andra-eller-riva/bygganmalan/eldstad/
  title=Eldstad | Alvsbyns kommun
  huvud=let googleTranslateApiLoaded = false; function initTranslate() { if (!googleTranslateApiLoaded) { var widget_script = document.createElement('script'); widget_script.src ='//translate.google.com/trans
omprovade=6 avvisade=3
```

### Mal
- (a) 0562 och 2023 avvisade: **AVVIKELSE** - 0562 avvisad (OK), 2023 godkand (fel; har narhet "anmalan om eldstad m.m.").
- (b) 0885, 1277, 1287, 2560 kvar: **AVVIKELSE** - 1277 och 1287 kvar (OK), 0885 avvisad (narhet eldstad+anmalan hittas inte i renat main), 2560 avvisad (main-innehall domineras av google-translate-js; forsta 300 tecken och h1-titel plockas inte korrekt). Se 200-tecknen ovan.
- (c) kalibreringen inte lagre an 27/40 och ingen pilot lagre: **OK** - 27/40 totalt. Piloterna (0115, 0117, 0123, 0160, 0162, 0163, 0186, 0188, 2321, 2380, 2580) ingar inte i de 6 omprovade; deras samlat-rader ar oforandrade.
  ```
  BAF-traff: 11/11 (mal 11/11)
  BAG-traff totalt: 27/40 = 67.5 % (mal 70)
  ```
- (d) eldstadsspecifik och niva 1-kandidat fore/efter (fore 159/122): **AVVIKELSE** - efter 156/121.

### Samla / rapport / kalibrera
```
$ samla_706.py
kopior=287 ersatta=3
```
Avvisade koder (0562, 0885, 2560) foll tillbaka till 685-raden i samlat/ (metod=okand, eldstadsspecifik=False), 2023 ar kvar som pass2_start.

```
$ rapport_290.py --dir .../samlat
rapport skriven .../samlat/rapport.md avvikelser=273
Sammanfattning: eldstadsspecifik 156, niva1_kandidat 121, json 290
```

### Tester
```
tests/test_skordare_621.py ............................................. [ 57%]
......................                                                   [ 85%]
tests/test_grundprofil_620.py ......                                     [ 93%]
tests/test_docs_storlek.py .....                                         [100%]

============================== 78 passed in 0.59s ==============================
```

### Commit och push
```
[natt/2026-12-01 f8172fb] Skordare 722: skarpare vinnarvillkor i andra passet
 4 files changed, 136 insertions(+), 7 deletions(-)

To https://github.com/MaxWallin/StartKlart.git
   422daa2..f8172fb  natt/2026-12-01 -> natt/2026-12-01
```

Ingen ytterligare regelandring (per spec vid AVVIKELSE).

## Forslag

- 0885 Borgholm: sidan listar ingreppstyper utan att skriva ut ordet "anmalan" i narheten. En mojlig fortsattning ar att komplettera `innehall_ar_eldstad_anmalan` med fler signalord ("installera en ny eldstad kraver", "lamna in"), men sedan ocksa losa trosklar sa inte kundtexter urholkas.
- 2560 Alvsbyn: sidan satter `<main>` runt google-translate-script; huvudinnehall plockar JS-stump. Framtida forbattring: om `huvudinnehall` plockar HTML dar >50 % ar javascript, fall tillbaka till body-minus-nav/header/footer eller nasta `<main>`-block.
- 2023 Malung-Salen: narheten slar pa hublurrubrik ("Bygglov, ..., anmalan om eldstad m.m."). En stramare pass2-kontroll vore att kravera minst ett HANDLING_ORD i huvudinnehall (planritning/situationsplan/kontrollplan/prestandadeklaration) for att skilja hubben fran en specifik eldstadssida. Kraver ny spec; inte infort nu.

## HEAD

- HEAD natt/2026-12-01: f8172fba653c78642ed71fb0008346f5ff387c90
- origin/natt/2026-12-01: f8172fba653c78642ed71fb0008346f5ff387c90
- origin/main: 422daa29651562b684d945c0e5d2217a1782a69c
- git branch --show-current: main

VPS ej kontrollerad.

SAMLAT
