# AVSLUTSRAPPORT 513

## ABU — forkontroll

Status: STOPP (STOPP-regel 4: bada fallna testfiler foll igen vid omkorning med lokal server)

Specfilens storlek (forvantat 3996 bytes, fick 3996 bytes):

```
    3996 /Users/max/StartKlart/output/spec/513_deploy_510_512c.md
```

Baslinje:

```
Thu Nov 12 22:22:26 CET 2026
119c25d475617d24b86a6d5e98fdf4562b96f970
119c25d475617d24b86a6d5e98fdf4562b96f970
```

Komarkorer:

```
=== 510 ===
KLAR
PAGAR
=== 511 ===
KLAR
PAGAR
=== 512 ===
(inga markorer)
=== 512b ===
AVBRUTEN
PAGAR
=== 512c ===
AVBRUTEN
PAGAR
```

512c AVBRUTEN efter push (commit 119c25d i git log), godtas.

Beslutslogg:

```
- 2026-11-12 19:30 — Claude: 510 granskad, godkand: KLAR exit 0, main ae371c3 (3780a49 + docs). ...
- 2026-11-12 22:25 — Claude: 512c granskad, godkand: AVBRUTEN efter push (main 119c25d). ...
```

git log --oneline 0faf51d..HEAD:

```
119c25d 512c: skorstenslistan ofiltrerad, NVI-DoP via sk_produkt_id
ae371c3 docs: uppdatera CLAUDE.md och STATUS.md
3780a49 510: ratta textkrockar pa fasadritningens blad 2 (rubrik vs cc, Allmant som klipps)
```

git diff --stat 0faf51d..HEAD -- startklart/ static/ data/ scripts/hooks/ migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore:

```
 startklart/generators/fasadritning.py | 36 ++++++++++++++++++---
 startklart/routes/eldstad.py          | 59 ++++++++++++++++++++++++++++++-----
 startklart/routes/produkter.py        | 12 ++++---
 static/index.html                     |  1 +
 static/js/eldstad.js                  | 10 +++++-
 5 files changed, 99 insertions(+), 19 deletions(-)
```

Bara tillatna paths. migrations/, requirements.txt, docker-compose.yml, Dockerfile, .dockerignore, data/ tomma.

SVIT RESULTAT (bash scripts/svit.sh 513):

```
1 failed, 3729 passed, 9 skipped, 51 warnings in 1368.67s (0:22:48)
FAS A RESULTAT: passed=3729 failed=1 errors=0 skipped=9
1 failed, 30 passed in 107.24s (0:01:47)
FAS B1 RESULTAT: passed=30 failed=1 errors=0 skipped=0
2 passed in 8.76s
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=32 failed=1 errors=0 skipped=0
SVIT RESULTAT: passed=3761 failed=2 errors=0 skipped=9
SVIT STOPP: skipped=9 failed=2 errors=0
```

passed=3761 > 3750 OK, errors=0 OK, skipped=9 <= 10 OK, failed=2 kraver omkorning.

Omkorning (STOPP-regel 4) av varje fallen testfil:

Fas A: tests/test_dold_produkt.py med lokal server utan KUNDFLODE:

```
1 failed, 11 passed, 1 warning in 1.96s
```

Fallen test (foll igen):
test_skorsten_modeller_sql_har_dold_filter — "NOT (specs ? 'dold')" ingar inte i SQL (SQL har "NOT (p.specs ? 'dold')" efter 512c:s tabell-alias).

Fas B1: tests/test_skorsten_ren_473.py med KUNDFLODE=1:

```
1 failed, 6 passed in 52.28s
```

Fallen test (foll igen):
test_efter_registerval_inga_manuella_falt — forvantar s['dop_sec']=='synlig' men ar 'dold' (512c doljer DoP-uppladdning nar has_dop).

Bada fallna testfilerna foll igen vid omkorning — STOPP. Inget mot servern. Fortsatter bara med ABY.

Nyckelord: passed (STOPP: 3761 passed < krav 3750? Nej, 3761 > 3750, men failed=2 efter omkorning triggar STOPP).

## ABV — deploy

Status: EJ KORD (STOPP i ABU).

## ABW — kontroll efter deploy

Status: EJ KORD (STOPP i ABU).

## ABX — dokumenten

Status: EJ KORD (STOPP i ABU).

## ABY — avslut

Status: OK.

pilotklart.py:

```
Totalt: 5/5 PASS
rapport.txt -> /Users/max/StartKlart/output/pilotklart/rapport.txt
kontroll.pdf -> /Users/max/StartKlart/output/pilotklart/kontroll.pdf
```

sok_personnummer.py:

```
Inga personnummer hittade.
```

kontrollera_integritet.py (AVVIKELSE: 3 FEL, 7 varningar om format):

```
VARNING: 7 rader har registret ett varde utan giltigt format
     Schiedel PERMETER 25 DN (80-300) Bet.1 reg='009-DOP-2018-06-04' parser=None
     Schiedel PERMETER 25 DN (80-300) Bet.2 reg='009-DOP-2018-06-04' parser=None
     Schiedel PERMETER 25 DN (80-300) Bet.3 reg='009-DOP-2018-06-04' parser=None
     Schiedel PERMETER 25 DN (80-300) Bet.4 reg='009-DOP-2018-06-04' parser=None
     Schiedel PERMETER 25 DN (80-700) Bet.5 reg='009-DOP-2018-06-04' parser=None
     Schiedel PERMETER 25 DN (80-300) Bet.6 reg='009-DOP-2018-06-04' parser=None
     Schiedel PERMETER 25 DN (80-300) Bet.7 reg='009-DOP-2018-06-04' parser=None

RESULTAT: 3 FEL
```

spegla_docs.py:

```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

server.sh status, port 8000 fri:

```
stoppad
port 8000 fri
```

gallra_lokalt.py --radera:

```
Antal: 0
Raderade: 0
```

granska.py:

```
SKREV /Users/max/StartKlart/output/granskning/513.md
```

granska_kort.py:

```
SKREV /Users/max/StartKlart/output/granskning/513_kort.md
```

Fallna kommandon ur output/granskning/513.md:
- 2026-11-12T17:48:20Z  exit=127  cmd: python /Users/max/StartKlart/output/korningar/510/render.py (tidigare session 510, inte 513)

Nyckelord: granska.

## Forslag

1. tests/test_dold_produkt.py rad 76: assert soker efter 'NOT (specs ? dold)', men 512c:s SQL-byte till tabell-alias `p.` ger `NOT (p.specs ? dold)`. Testet maste uppdateras till den nya strangen eller harstamma substrangen fore 512c kor igen. Nytta: slapper igenom 512c. Risk: ingen produktrisk.
2. tests/test_skorsten_ren_473.py::test_efter_registerval_inga_manuella_falt rad 138: testet forvantar sk-dop-sec synlig efter registerval (gammalt beteende), men 512c doljer sk-dop-sec nar has_dop finns i registret (nytt onskat beteende). Testet bor spegla det nya beteendet: forvanta `dop_sec == dold` nar modellen har DoP. Nytta: slapper igenom 512c, bevisar att DoP-registret anvands. Risk: ingen produktrisk.
3. Lagga till en sparr som pekar ut ovanstaende tester fore push: en liten preflight (bash scripts/svit.sh --diff <bas>..HEAD) som pa .py-filer under startklart/routes/produkter.py och .../eldstad.py korar relevanta fil-par fore push till main. Nytta: bada ovanstaende hade fastnat i 512c-kon, inte vid 513-deploy. Risk: ingen.

## HEAD

- HEAD lokalt: 119c25d
- origin/main: 119c25d
- VPS: EJ KORD (ABX inte kord, inget git pull mot servern)
