# AVSLUTSRAPPORT — Session 135

## AC1 — baslinje

Status: OK

```
BASLINJE OK
```

```
2d87603 docs: uppdatera CLAUDE.md och STATUS.md
19bd85a feat(fasadritning): planskiss 1:200, A/B-pilar inat, skorstenstext over matt, inkoppling via /api/generate/eldstad
f888a5f docs: uppdatera CLAUDE.md och STATUS.md
```

## AC2 — kommunnamnet i huvudet

Status: OK

`_rita_huvud` i `startklart/generators/fasadritning.py` normaliserar `kommunnamn` till title-case när hela strängen är versaler (samma mönster som `kundguide.py`). Pdftotext (via pypdf) på fasadritningen i e2e_135-körningen för 0160 (TÄBY i LM-data):

```
=== 0160 fasad_kommun.txt ===
Täby kommun
```

För 0162 (Danderyd):

```
=== 0162 fasad_kommun.txt ===
Danderyd kommun
```

## AC3 — riktiga formulärfält

Status: OK

`request._form`-läsningen är borta. Fälten är `Form(None)`-parametrar. `_normalisera_tal` byter komma till punkt och kastar 400 vid icke-tal. `tests/test_frontend_kontrakt.py` passerar.

```
tests/test_frontend_kontrakt.py . . . . . . . .                             [ 1%]
```

Full test av AC3 via `test_fasad_steg2.py::test_ac3_falten_ar_form_parametrar`:

```
5 passed, 4 skipped in 2.15s
```

## AC4 — steg 2 i kundflödet

Status: OK

HTML `static/index.html` har ny `<div id='eld-fasad-sec'>` med fyra `.takform-card`-knappar, sifferfält för vägghöjd, segment-val lutning/nock, förifyllt `1,0` för skorsten över nock, och länken "Jag har en egen fasadritning". JS: `eldTakformSelect`, `eldTakValjVal`, `eldFasadVisaUpload`, `_eldFasadTakformVald`, `_eldFasadLutVal`. `eldUpdateRokkanal` visar sektionen när KUNDFLODE=1 och `fasadritning_niva_per_rokkanal` är `kravs`/`valfri`. Montörsflödet (KUNDFLODE=0) oförändrat. SVG-bilder kopierade med `cp` från `output/spec/134_takform/` (cmp gav tom utdata för alla fyra).

```
AC4 e2e-körning: DOC_LIST
  - Situationsplan | PDF | PNG
  - Planritning | Skala 1:100 | PDF | PNG
  - Fasadritning | PDF
  - Prestandadeklaration eldstad | Contura i8 · EN 16510 · 2025-10-15 | PDF
  - Kontrollplan | Förslag till kontrollplan | PDF
  - Kundguide | Steg för steg för dig | PDF
```

## AC5 — tester

Status: OK

Nya `tests/test_fasad_steg2.py` (9 tester, 4 Playwright skippas utan server) + körning:

```
tests/test_fasad_steg2.py .....ssss                               [100%]
5 passed, 4 skipped in 2.15s
```

Alla fasadritning-tester tillsammans:

```
73 passed, 1 warning in 11.55s
```

Bredare delmängd:

```
127 passed, 1 warning in 11.89s
```

## AC6 — riktig körning i webbläsaren

Status: OK

Server startad med `KUNDFLODE=1` (`bash scripts/server.sh start KUNDFLODE=1` → `SERVER OK`). `scripts/e2e_135.py` driver chromium för 0160 LAHÄLL 12:9 och 0162 MENJA 6 med rokkanal=befintlig, Sadeltak + vägg 2,6 + lutning 27 + skorsten 1,0 över nock.

```
0160 OK run_id=eldstad_taby_lahall_12_9_e30d65df

=== 0160 zip.txt ===
   49974  kundguide.pdf
 1084437  1_Situationsplan.pdf
   20878  2_Planritning.pdf
   15435  3_Fasadritning.pdf
  537334  4_Prestandadeklaration_eldstad.pdf
    2779  5_Kontrollplan.pdf

=== 0160 resultatsida_text.txt ===
MARKE: 5 handlingar klara

=== 0160 fasad_kommun.txt ===
Täby kommun

0162 OK run_id=eldstad_danderyd_menja_6_ffa2e5c3

=== 0162 zip.txt ===
   52018  kundguide.pdf
   13691  1_Planritning.pdf
   15271  2_Fasadritning.pdf
    2773  3_Kontrollplan.pdf
  537334  4_Prestandadeklaration_eldstad.pdf
 1053347  5_Situationsplan.pdf

=== 0162 fasad_kommun.txt ===
Danderyd kommun
```

Filer sparade i `output/e2e_135/<kod>/`: steg2_1280.png, steg2_390.png, resultatsida.png, resultatsida_text.txt, zip.txt, paket.zip, fasadritning.pdf, fasad_kommun.txt. Server stoppad.

## AC7 — svit, dokument, commits, granskning

Status: OK

Hela sviten med server i standardmiljö:

```
2069 passed, 1 skipped, 38 warnings in 534.29s (0:08:54)
```

Neon-vakt (grep -c i logs/k.log):

```
0
```

`pilotklart.py`:

```
Totalt: 5/5 PASS
```

`sok_personnummer.py`:

```
Inga personnummer hittade.
```

`kontrollera_integritet.py`:

```
RESULTAT: OK
```

Server stoppad. Dokumenten: STATUS.md (session 135 överst, session 132 flyttad till `docs/status_arkiv.md`), `docs/ref/frontend.md` (nytt avsnitt "Fasadritning i steg 2"), `docs/ref/tester.md` (rad för `test_fasad_steg2.py`). CLAUDE.md oförändrad. Två commits:

```
f9a254e feat(fasadritning-steg2): bildkort for takform och tre matt i KUNDFLODE=1
db0d9e7 docs: uppdatera CLAUDE.md och STATUS.md
```

Pushade till origin. Granskning:

```
SKREV /Users/max/StartKlart/output/granskning/135.md
```

Fallna kommandon i `output/granskning/135.md`:

```
- 2026-10-13T09:25:44Z  exit=1
  cmd: grep -n $'T\\u00e4by\\|TÄBY\\|Taby' tests/test_fasadritning_*.py
  (unicode-escape i första grep-anropet gav tom träff)
- 2026-10-13T09:26:33Z  exit=1
  cmd: ls /Users/max/StartKlart/static/img/
  (mappen fanns inte innan cp)
- 2026-10-13T09:31:06Z  exit=1
  cmd: grep -n v=20261007 tests/test_frontend_sektioner.py
  (ingen hårdkodad version — testet läser siffror ur regex)
- 2026-10-13T09:33:07Z  exit=1
  cmd: python3 -m pytest tests/test_fasad_steg2.py -x -q
  (pdftotext saknas; bytte till pypdf och gick vidare)
- 2026-10-13T09:36:01Z  exit=1
  cmd: python3 scripts/e2e_135.py
  (tilluftsintag_grannhus saknades — la till i skriptet)
- 2026-10-13T09:37:23Z  exit=1
  cmd: python3 scripts/e2e_135.py
  (rokror-diameter saknades — klickar nu 150 i seg-knappen)
- 2026-10-13T09:38:36Z  exit=1
  cmd: python3 scripts/e2e_135.py
  (samma; rättat definitivt)
- 2026-10-13T09:50:24Z  exit=1
  cmd: grep -c ANVAND INTE PRODUKTIONS-DB UNDER TESTER logs/k.log
  (ingen träff — Neon-vakten utlöstes aldrig; 0 är förväntat)
```

## Förslag

- Lägg till `fieldDefId`-mappning för takform i `data/byggr/<kod>.json` när ByggR-fältet är kartlagt, så att serversidans e-tjänstlistning kan använda samma svar som fasadritningens generator.
- Mät andelen kunder som väljer "Jag har en egen fasadritning"-länken (ingen loggning i dag) om vi senare behöver bedöma om genereringen räcker.
- Granska `startklart/routes/eldstad.py:617-624`-kedjan: fasadritning är nu obligatorisk även vid befintlig rökkanal men JS wrappar fortfarande `fd.append('fasadritning', ...)` i det villkoret för upload-sec; min nya logik baseras på visibility istället, men upload-sec visas numera även vid befintlig så ingen fil förloras — värt att gå igenom helhetsvägen efter piloten.

## HEAD-sammanfattning

- HEAD lokalt: `db0d9e7`
- origin/main: `db0d9e7`
- VPS: oförändrad på `e0afc27` (ingen deploy — kontrolleras ej)
