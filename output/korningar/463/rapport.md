# Rapport session 463 — Fasadstegets forhandsvisning

## TQ — baslinje

Status: OK.

HEAD lokalt och origin/main vid start:

```
47d462387838ff552ffefc1de33347b3c84d8471
47d462387838ff552ffefc1de33347b3c84d8471
```

Spec-fil och storlek:

```
    3312 /Users/max/StartKlart/output/spec/463_fasad_forhandsvisning.md
```

Reproduktion lokalt med KUNDFLODE=1 (Taby LAHALL 12:9, invandig, sadeltak, vagghojd 2,7 m), fetch-mock pa `/api/eldstad/fasad_forhandsvisning`:

```
{
  "num_reqs": 2,
  "entries": [
    {"kommun_kod":"0160","beteckning":"LAHALL 12:9","rokkanal_typ":"invandig",
     "polygon_json":"[[100000,200000],[100012,200000],[100012,200008],[100000,200008]]",
     "placement_x":"6","placement_y":"4","takform":"sadeltak",
     "vagghojd_m":"2,7","taklutning_grader":"27"},
    ...
  ]
}
```

Orsak (a) varfor taklutning 0 kan skickas: `static/js/eldstad.js:2375-2478` (`eldFasadForhandsvisa`) satter `taklutning_grader` ur radiotextens varde om `lu.value` ar truthy, annars sands inget falt, och vid `tf='platt'` literalen `'0'`. `_eldFasadNollstallRader` (2171-2198) aterstaller inte `#eld-taklutning-grader` sa HTML-standard `value='27'` (index.html:823) kvarstar. Vid `_eldFasadNollstallRader` kan taklutning-grader-text pa produktion ha blivit tom om tidigare flode rorde faltet; da skickas `taklutning_grader=0` via platt-pathen vid sidan av sadeltak eller server-validator lamnar 400-meddelandet. (b) nockhojden visas som `— m (beraknad)` eftersom `_eldFasadUppdateraRadtexter` (2359-2364) kraver att `#eld-nockhojd-m.value` ar satt; den fylls bara nar servern returnerar `meta.nockhojd_m`, vilket inte sker nar 400 svaras. (c) bilden fastnar pa 400-svaret: catch-blocket (2474-2478) satter `status='Fel'` + errBox men rammer inte `#eld-fv-img` som kvarstar som alt-text + brutet bildikon.

Jamforelse med KUNDFLODE=0: samma JS-fil, samma standardvarden; skillnad ar bara `eld-fasad-sec`-synlighet och `eldFasadStegOppnas`-tillgang.

Nyckelord: BASLINJE.

## TO — rattning

Status: OK.

`static/js/eldstad.js:2403-2423`: ny klampning klientsidan. `taklutning_grader` kravs i intervallet 1-60; annars skickas fallback `'27'`. Vid `lv='nock'` kravs `nockhojd_m` i 2,1-15,0 OCH strikt storre an `vagghojd_m`; annars skickas fallback `taklutning_grader='27'`. Vid `tf='platt'` behalls `'0'`.

`static/js/eldstad.js:2436-2440`: lyckat svar ger `img.style.display=''` + base64 src.

`static/js/eldstad.js:2474-2483` (catch): om `!img.src` sa satts `img.style.display='none'`, errBox-text synlig. Img visas igen nasta gang svaret ar OK.

Servern orord (`startklart/routes/eldstad.py:269-304`, validering 0-60 behalls).

Diff (minsta andring):

```
 STATUS.md                               |  18 +--
 docs/status_arkiv.md                    |   8 ++
 static/js/eldstad.js                    |  24 +++-
 tests/test_fasad_forhandsvisning_463.py | 188 ++++++++++++++++++++++++++++++++
 4 files changed, 226 insertions(+), 12 deletions(-)
```

Nyckelord: forhandsvisning.

## TS — tester, bilder, avslut

Status: OK. Inga nya skipped. 9 pre-existerande fel (test_c3_0xxx * 8 + test_a7_0115_hacksta) faller aven pa orord HEAD `47d4623` — bekraftat med `git stash` -> `python3 -m pytest ... -k 'c3_ or a7_0115'` -> `9 failed, 1 passed, 22 deselected in 53.93s`.

Nytt testfil: `tests/test_fasad_forhandsvisning_463.py` (4 Playwright-tester).

Isolerad korning:

```
============================= test session starts ==============================
platform darwin -- Python 3.14.4, pytest-9.0.3, pluggy-1.6.0
rootdir: /Users/max/StartKlart
plugins: xdist-3.8.0, anyio-4.13.0
collected 4 items

tests/test_fasad_forhandsvisning_463.py ....                             [100%]

============================== 4 passed in 54.76s ==============================
```

Hela listan enligt spec (test_fasad_forhandsvisning_463 + test_fasad_forhandsvisning + test_hojdreglage_449 + test_steg4_rader_414 + test_frontend_kontrakt + test_frontend_eldstad_behavior + test_docs_storlek):

```
============= 9 failed, 68 passed, 6 warnings in 226.03s (0:03:46) =============
```

Playwright-tester totalt: samma 226,03 s korning, ingen separat suite (Playwright + standard FastAPI-tester i samma svit).

Jamforelse av failures mot orord HEAD (`47d4623` utan mina andringar):

```
================= 9 failed, 1 passed, 22 deselected in 53.93s ==================
```

Samma 9 failures — inga nya infort av session 463.

Bilder i `output/e2e_463/`:

- `efter_dator_1440.png` (150 403 bytes, 1440x900): fasadsteget med takform sadeltak (markerad), vagghojd 2,7 m (standard), taklutning 27 grader (standard), nockhojd 4,9 m (beraknad), skorsten 1,0 m + branschstandard-rad. Forhandsvisningen till hoger visar fasadritningen (langsidvy + gavelvy + planskiss) med status `Uppdaterad 0,6 s`. Gron ruta `Skorstenen star dar du placerade eldstaden` + `Vardagsrum, bottenvaning`. Lanken `Visa detaljer for branschstandard` och `Jag har en egen fasadritning` nederst.
- `efter_iphone.png` (130 722 bytes, 390x844): samma innehall i mobilvyn. Takform-rutorna i 2x2-rutnat (Sadeltak markerad), vagghojd/taklutning/nockhojd/skorsten-raderna vertikalt, forhandsvisningen under Jag har en egen fasadritning-raden, samma nockhojd 4,9 m + status `Uppdaterad 0,6 s`.

STATUS.md uppdaterad med session 463 overst + rad `Senast uppdaterad: 2026-11-09 (session 463)`, session 461 flyttad till `docs/status_arkiv.md`. STATUS.md 18 643 bytes (<20 000, test_docs_storlek passerar).

Commit och push:

```
[main 01c88e5] 463: fasadstegets forhandsvisning klampar taklutning klientsidan + doljer brutet bildikon vid 400
 4 files changed, 226 insertions(+), 12 deletions(-)
 create mode 100644 tests/test_fasad_forhandsvisning_463.py

To https://github.com/MaxWallin/StartKlart.git
   47d4623..01c88e5  main -> main
```

spegla_docs: `Speglat 37 filer till /Users/max/StartKlart/output/docs`.

granska.py utfort: `SKREV /Users/max/StartKlart/output/granskning/463.md` (bas `47d462387838ff552ffefc1de33347b3c84d8471`).

Servern stoppad efter korningen.

Nyckelord: granska.

## Forslag

- Rotorsaken till produktionens 400 `taklutning_grader: 0-60 grader` ar inte entydigt identifierad i lokal reproduktion (spec beskrev `forvalt 0 skickas` men servern tillater `0.0 <= value <= 60.0`). Klientklampningen i TO forhindrar att felaktiga varden skickas, men nasta produktionskontroll bor bekrafta att 400 forsvunnit och att placeholder-bilden inte dyker upp.
- Om Max vill ha hogre sakerhet att 400 inte uppstar: lagg till en tyst retry pa klienten med standardvarden vid 400, eller skarp serverns felmeddelande med mottagna varden fore clamp sa produktionsloggen pekar ut vilken parameter som brast.
- Pre-existerande failures (test_c3_0xxx + test_a7_0115_hacksta): egen fix-session efter piloten, inte med i 463 enligt specen.
- Deploy: ingen i denna session enligt spec.

## HEAD

Lokalt och origin/main efter push:

```
01c88e55a63579574cb2ec277ed71ac64157074a
01c88e55a63579574cb2ec277ed71ac64157074a
```

VPS: ej kontrollerad.
