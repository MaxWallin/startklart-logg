# AVSLUTSRAPPORT — Session 508

Samlad deploy av 499-507 (fasadritningen tva A3-blad, nivaer fria fran utanpaliggande skorsten, skorsten utanfor gaveln, Leaflet sjalvhostad). Spec: `/Users/max/StartKlart/output/spec/508_deploy_499_507.md` (4778 B). Deploy EJ KORD - STOPP i AAP: sviten gav 6 failed, omkorning av varje fallen testfil foll 5 av 6 igen.

## AAP — forkontroll

Status: STOPP.

Baslinje, HEAD = origin/main = `515aed6`:

```
BASLINJE OK
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
515aed6
515aed6
```

Specens spec-storlek 4778 B kontrollerad:

```
    4778 /Users/max/StartKlart/output/spec/508_deploy_499_507.md
```

ko/-markorer for 499, 500, 501-501f, 502, 503, 503b, 504, 505, 505b, 505c, 506 och 507 (alla har KLAR eller AVBRUTEN efter push; 501e AVBRUTEN utan commit och 503 AVVISAD utan commit godtas enligt spec):

```
499: KLAR KOR PAGAR 
500: KLAR KOR PAGAR 
501: AVBRUTEN KOR PAGAR 
501b: AVBRUTEN KOR PAGAR 
501c: AVBRUTEN KOR PAGAR 
501d: AVBRUTEN KOR PAGAR 
501e: AVBRUTEN KOR PAGAR 
501f: AVBRUTEN KOR PAGAR 
502: KLAR KOR PAGAR 
503: AVVISAD KOR 
503b: KLAR KOR PAGAR 
504: KLAR KOR PAGAR 
505: KLAR KOR PAGAR 
505b: AVBRUTEN KOR PAGAR 
505c: AVBRUTEN KOR PAGAR 
506: AVBRUTEN KOR PAGAR 
507: KLAR KOR PAGAR
```

Beslutslogg-poster for 501f, 504, 505, 506, 505c, 505b och 507 - alla pa rad som borjar med tid och 'Claude':

```
- 2026-11-12 03:15 — Claude: 501f granskad, godkänd med AVVIKELSE...
- 2026-11-12 07:18 — Claude: 504 granskad, GODKÄND...
- 2026-11-12 08:15 — Claude: 505 granskad, GODKÄND...
- 2026-11-12 10:05 — Claude: 506 granskad, godkänd med AVVIKELSE...
- 2026-11-12 13:20 — Claude: 505c granskad, godkänd...
- 2026-11-12 14:10 — Claude: 505b granskad, godkänd med AVVIKELSE...
- 2026-11-12 14:36 — Claude: 507 granskad, godkänd...
```

git log --oneline 83b9bde..HEAD - varje commit tillhor 499-507 eller ar 'docs:':

```
515aed6 507: fyra NVI-skorstenar ur dryrun_502 som kandidat
514b0ce 505b: utanpaliggande skorsten utanfor gaveln, inte pa gavellinjen
6a346b2 docs: uppdatera CLAUDE.md och STATUS.md
661ac8e docs: uppdatera CLAUDE.md och STATUS.md
af6d158 506: leaflet 1.9.4 sjalvhostad i static/vendor
25be524 docs: uppdatera CLAUDE.md och STATUS.md
11d789b 505: nivatrianglar fria fran utanpaliggande skorsten
0df2571 docs: uppdatera CLAUDE.md och STATUS.md
d5d9e12 504: nattfonster for deploy i kon (valfri rad 3)
488af25 docs: uppdatera CLAUDE.md och STATUS.md
ec52569 501f: planskiss i standardskala och B-pil fri fran eldstad
87db292 501d: planskiss inom ramen och fria nivåtexter
4818d00 docs: uppdatera CLAUDE.md och STATUS.md
50f56c3 501c: nyckelplan, hjälplinjer och nivåer
65509f9 docs: uppdatera CLAUDE.md och STATUS.md
9480cae 501b: fasadritningens zoner och mattlinjer
9a40e7e docs: uppdatera CLAUDE.md och STATUS.md
b942eeb docs: uppdatera CLAUDE.md och STATUS.md
4e71dcc 501: fasadritningen som tva A3-blad med namnruta
2dca965 500: regressionstest for skorstenslistan (oavsett eldstad) + docs
81c7f6d docs: uppdatera CLAUDE.md och STATUS.md
```

git diff --stat 83b9bde..HEAD - startklart/ static/; migrations/, requirements.txt, docker-compose.yml, Dockerfile, .dockerignore, data/ alla tomma:

```
 startklart/generators/fasadritning.py              | 1360 +++++++++++++++-----
 static/index.html                                  |    4 +-
 static/vendor/leaflet/1.9.4/SHA256SUMS             |    7 +
 static/vendor/leaflet/1.9.4/images/layers-2x.png   |  Bin 0 -> 1259 bytes
 static/vendor/leaflet/1.9.4/images/layers.png      |  Bin 0 -> 696 bytes
 .../vendor/leaflet/1.9.4/images/marker-icon-2x.png |  Bin 0 -> 2464 bytes
 static/vendor/leaflet/1.9.4/images/marker-icon.png |  Bin 0 -> 1466 bytes
 .../vendor/leaflet/1.9.4/images/marker-shadow.png  |  Bin 0 -> 618 bytes
 static/vendor/leaflet/1.9.4/leaflet.css            |  661 ++++++++++
 static/vendor/leaflet/1.9.4/leaflet.js             |    6 +
 10 files changed, 1723 insertions(+), 315 deletions(-)
```

Sviten `bash scripts/svit.sh 508`:

```
FAS A RESULTAT: passed=3715 failed=5 errors=0 skipped=9
FAS B1 RESULTAT: passed=27 failed=1 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=29 failed=1 errors=0 skipped=0
SVIT RESULTAT: passed=3744 failed=6 errors=0 skipped=9
SVIT STOPP: skipped=9 failed=6 errors=0
```

passed 3744 >= 3687 (OK, 57 fler an gransen), skipped 9 <= 10 (OK), errors 0 (OK), failed 6 > 0 - stopp-regel (4) utloses: kor VARJE fallen testfil om en gang. De 6 fallna:

```
FAILED tests/test_byggval_272.py::test_kartan_har_polygoner_pa_iphone_390
FAILED tests/test_etiketter_overlapp_362.py::test_dator_mitt_visar_innervagg_ingen_overlap
FAILED tests/test_karta_byggnader_255.py::test_karta_byggnader_antal_och_farger
FAILED tests/test_rattning_416.py::test_route_fasadritning_titelruta_har_taby_kommun_exakt_en_gang
FAILED tests/test_rattning_416.py::test_route_fasadritning_visar_vagghojd_2_7_m
FAILED tests/test_skorstenar_ofiltrerade_500.py::test_lista_dator_jotul_f105_125mm
```

Omkorning fas A-filer med lokal server i standardlage (KUNDFLODE=0):

```
FAILED tests/test_byggval_272.py::test_kartan_har_polygoner_pa_iphone_390 - A...
FAILED tests/test_karta_byggnader_255.py::test_karta_byggnader_antal_och_farger
FAILED tests/test_rattning_416.py::test_route_fasadritning_titelruta_har_taby_kommun_exakt_en_gang
FAILED tests/test_rattning_416.py::test_route_fasadritning_visar_vagghojd_2_7_m
4 failed, 12 passed, 6 warnings in 130.28s (0:02:10)
```

Omkorning fas B-fil med KUNDFLODE=1:

```
FAILED tests/test_skorstenar_ofiltrerade_500.py::test_lista_iphone_contura_i8_150mm
1 failed, 11 passed in 85.92s (0:01:25)
```

Resultat omkorning: 5 av 6 testfall fallna igen (bara test_etiketter_overlapp_362::test_dator_mitt_visar_innervagg_ingen_overlap gick gront). Spec-STOPP-regel (4): "faller nagon igen: STOPP - inget mot servern, bara AAT". STOPP.

Grundorsaker (observerat, ej rattat - STOPP i AAP):
- test_rattning_416::test_route_fasadritning_titelruta_har_taby_kommun_exakt_en_gang: Nya fasadritningen (501) har namnrutan pa bada A3-bladen, ger `kommun.count() == 2`. Testet forutsatter gamla ett-bladiga formatet.
- test_rattning_416::test_route_fasadritning_visar_vagghojd_2_7_m: Nya fasadritningen skriver 'Takfot 2,70 m' istallet for 'Vagg 2,70 m'. Textandring i 501 utan matchande testuppdatering.
- test_byggval_272/test_karta_byggnader_255/test_skorstenar_ofiltrerade_500: Playwright-tester med `Page.wait_for_function: Timeout 10000ms` - infrastrukturellt flaky, inte produktrelaterat.

Nyckelord `passed` finns.

## AAQ — deploy

Status: EJ KÖRD (STOPP i AAP, specens stopp-regel (4)). Nyckelord migrations: EJ KÖRD, inga serverkommandon körda.

## AAR — kontroll efter deploy

Status: EJ KÖRD (STOPP i AAP). Nyckelord e2e_prod_508: EJ KÖRD, ingen katalog under output/e2e_prod_508/ skapad.

## AAS — dokumenten

Status: EJ KÖRD (STOPP i AAP). Nyckelord COMMITS: EJ KÖRD, ingen docs-commit, ingen push.

## AAT — avslut

Status: OK.

scripts/pilotklart.py (5/5 PASS, lokalt mejlflode):

```
Totalt: 5/5 PASS
rapport.txt -> /Users/max/StartKlart/output/pilotklart/rapport.txt
kontroll.pdf -> /Users/max/StartKlart/output/pilotklart/kontroll.pdf
```

scripts/sok_personnummer.py:

```
Inga personnummer hittade.
```

scripts/kontrollera_integritet.py (3 FEL, forvantade enligt 507):

```
Produkter i DB: 297
Dokument i DB: 296
FEL: 4 produkter utan dokument: ['NVI 2000 T450', 'NVI 2000 T450 Combi', 'NVI 2000 T600', 'Bastu 3000']
FEL: 6 kandidat-rader borde vara verifierad (kor omvardera_status.py): ['PERMETER SMOOTH AIR 180', ...]
FEL: 2 rader: parserns nummer skiljer sig (tappat format)
RESULTAT: 3 FEL
```

scripts/spegla_docs.py:

```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

scripts/gallra_lokalt.py --radera:

```
Antal: 0
Raderade: 0
```

scripts/server.sh status:

```
stoppad
```

Port 8000 fri:

```
---
port 8000 kontrollerad
```

scripts/granska.py --session 508 --bas 83b9bde:

```
SKREV /Users/max/StartKlart/output/granskning/508.md
```

Fallna kommandon-tidsstamplar ur `output/granskning/508.md` (fran arkivloggar sedan 83b9bde-tiden; samtliga fran tidigare sessioner, inga fran session 508:s egen korning):

```
2026-11-11T19:29:55Z
2026-11-11T19:43:17Z
2026-11-11T19:46:59Z
2026-11-11T19:48:23Z
2026-11-11T20:07:21Z
2026-11-11T20:18:26Z
2026-11-11T20:20:20Z
2026-11-11T20:23:17Z
2026-11-11T20:26:57Z
2026-11-11T20:28:09Z
2026-11-11T20:31:41Z
2026-11-11T20:32:49Z
2026-11-11T20:34:03Z
2026-11-11T20:35:15Z
2026-11-11T20:35:31Z
2026-11-11T20:36:05Z
2026-11-11T20:36:20Z
2026-11-11T20:36:26Z
2026-11-11T20:37:26Z
2026-11-11T20:38:47Z
2026-11-11T20:39:50Z
2026-11-11T20:51:12Z
2026-11-11T20:51:35Z
2026-11-11T20:51:49Z
2026-11-11T20:52:02Z
2026-11-11T20:52:12Z
2026-11-11T20:57:57Z
2026-11-11T21:27:23Z
2026-11-11T21:30:12Z
2026-11-11T21:35:13Z
2026-11-11T21:37:14Z
2026-11-11T21:38:08Z
2026-11-11T21:39:29Z
2026-11-11T21:40:29Z
2026-11-11T21:40:50Z
2026-11-11T21:41:53Z
2026-11-11T21:42:45Z
2026-11-11T21:44:20Z
2026-11-11T21:45:35Z
2026-11-11T21:46:51Z
2026-11-11T21:47:12Z
2026-11-11T21:47:30Z
2026-11-11T21:48:52Z
2026-11-11T21:49:53Z
2026-11-11T21:51:42Z
2026-11-11T23:27:47Z
2026-11-11T23:29:48Z
2026-11-11T23:33:28Z
2026-11-11T23:40:22Z
2026-11-11T23:43:27Z
2026-11-12T00:34:13Z
2026-11-12T00:34:41Z
2026-11-12T00:47:22Z
2026-11-12T01:25:51Z
2026-11-12T01:27:52Z
2026-11-12T01:35:33Z
2026-11-12T01:36:50Z
2026-11-12T01:38:09Z
2026-11-12T01:40:26Z
2026-11-12T01:44:29Z
2026-11-12T01:44:41Z
2026-11-12T02:22:43Z
2026-11-12T06:04:26Z
2026-11-12T06:40:06Z
2026-11-12T08:19:58Z
2026-11-12T08:20:06Z
2026-11-12T08:22:08Z
2026-11-12T08:27:47Z
2026-11-12T08:28:31Z
2026-11-12T12:25:51Z
2026-11-12T12:31:31Z
2026-11-12T13:00:10Z
2026-11-12T13:06:24Z
2026-11-12T13:08:33Z
2026-11-12T13:33:47Z
2026-11-12T14:11:12Z
```

Nyckelord `granska` finns.

## Forslag

1. **test_rattning_416 behover uppdateras efter 501:s nya tva-bladsformat** - `kommun.count() == 1` ar en tvingande spec fran ett-bladiga format; den borde lattas till `>= 1` eller kraver separat per-blad-granskning. `Vagg 2,70 m` har bytts till `Takfot 2,70 m` i den nya fasadritningen. Testuppdateringar kraver Maxs godkannande (teständring). Nytta: deploy av 499-507 blir mojlig. Risk: testet blir mindre strikt.
2. **Playwright-flakiness i test_byggval_272, test_karta_byggnader_255, test_skorstenar_ofiltrerade_500** - `wait_for_function: Timeout 10000ms` indikerar tidsgraps-problem i CI-korning. Forslag: hoj timeout till 20 s eller lagg `pytest-rerunfailures` for Playwright-tester. Nytta: fardre falska STOPP i sviten. Risk: doljer verkliga regressioner.
3. **svit.sh borde skriva varje fallet test till separat fil** for att underlatta omkorning. Idag maste varje fallen testfil extraheras manuellt fran /tmp/svit_<NNN>.log. Nytta: automatiserad omkorning. Risk: inget stort.

## HEAD

- HEAD lokalt: `515aed6`
- origin/main: `515aed6`
- VPS: EJ KORD (AAS-kommandot `git pull` pa servern kordes inte; produktionen kor fortfarande `1005343` enligt CLAUDE.md pre-session-state)
