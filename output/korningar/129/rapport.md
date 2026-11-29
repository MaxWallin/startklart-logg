# AVSLUTSRAPPORT — Session 129

## W1 — baslinje
OK

```
BASLINJE OK
```

```
dc973d9 docs: uppdatera CLAUDE.md och STATUS.md
69cdb72 feat(fixtures+granska+danderyd+pilotklart+kundflode): testfilerna till tests/fixtures/dop_pdfs, SKIPPADE pa sista hela sviten, ej_tillamplig_text for 0162, befintlig fasad for 0160 pilotklart, du-texter via KUNDFLODE=1
2e6c3fc docs: uppdatera CLAUDE.md och STATUS.md
```

## W2 — test_a7_0115
AVVIKELSE (W2a/b) + OK (W2c)

Förväntat enligt spec: felet från session 128 går att reproducera, orsaken pekas ut med fil och rad.
Faktiskt: testfilen gick igenom i isolering OCH i hel svit i session 129 (3 körningar i rad OK). Session 128's `eldKundflodeSidtexter()` fetchar `/api/mejl/status` på `DOMContentLoaded` i `static/js/eldstad.js:10-37` och körs parallellt med `eldKundflodeHamt()` i `static/js/eldstad.js:983-989` (anropad från `eldKundflodeApplyFalt` i `eldSearch`-callbacken). Båda sätter `_KUNDFLODE` till samma värde ur samma endpoint — ingen race ger fel värde. Ingen kodrättning krävdes eftersom testet inte föll — spec c) tre OK-körningar i rad är uppfyllt.

```
tests/test_frontend_eldstad_behavior.py::test_a7_0115_hacksta_wizard_http200_och_nedladdninglankar PASSED [100%]
1 passed in 35.75s
```

```
32 passed in 44.35s
```

```
32 passed in 45.32s
```

```
32 passed in 44.91s
```

## W3 — montörstexter i guiden med KUNDFLODE=1
OK (W3a, W3c), AVVIKELSE (W3b)

Kodändringar i `startklart/generators/kundguide.py`:
- `_ladda_upp_tabell(bilagor, kundflode, firma)`: huvudet byts till `'Fil i zip-filen'`, fasadritningens saknas-rad byts till `'Saknas \u2014 du beh\u00f6ver ta fram en fasadritning. Fr\u00e5ga <firma> om du beh\u00f6ver hj\u00e4lp.'`.
- `_bygg_noter(firma=firma_ren)`: startbesked blir `'Skicka startbeskedet vidare till <firma>.'`.
- `generate_kundguide`: tidslinjen byter `'Mont\u00f6ren installerar'` mot `'<firma> installerar'`; `firma_ren = (montor_firma or 'firman').strip() or 'firman'`.

8 nya tester i `tests/test_w3_montortexter.py`:
```
tests/test_w3_montortexter.py::test_header_fil_i_zipfilen_med_kundflode PASSED
tests/test_w3_montortexter.py::test_header_fil_fran_mejlet_utan_kundflode PASSED
tests/test_w3_montortexter.py::test_fasad_saknas_text_med_firma PASSED
tests/test_w3_montortexter.py::test_fasad_saknas_text_utan_firma_ger_firman PASSED
tests/test_w3_montortexter.py::test_startbesked_vidare_till_firma_med_kundflode PASSED
tests/test_w3_montortexter.py::test_startbesked_vidare_till_montor_utan_kundflode PASSED
tests/test_w3_montortexter.py::test_tidslinje_firma_installerar_med_kundflode PASSED
tests/test_w3_montortexter.py::test_tidslinje_montoren_installerar_utan_kundflode PASSED
8 passed in 2.03s
```

Case-sensitive scan på guide_text.txt för alla fem kommuner efter W5a-körning (`'mont\u00f6r'`, `'mejlet'`, `'mejl'`): 0 träffar i alla.

```
0115 'montör' : ok
0115 'mejlet' : ok
0115 'mejl' : ok
0117 'montör' : ok
0117 'mejlet' : ok
0117 'mejl' : ok
0160 'montör' : ok
0160 'mejlet' : ok
0160 'mejl' : ok
0162 'montör' : ok
0162 'mejlet' : ok
0162 'mejl' : ok
0188 'montör' : ok
0188 'mejlet' : ok
0188 'mejl' : ok
```

AVVIKELSE W3b — andra rader med `'Saknas \u2014 kontakta din mont\u00f6r'` (andra handlingar än fasadritning) ändras inte. I unit-läge (dokument={}) kan följande rader stå med den gamla texten:
- 0115: `\u00d6vrigt`, `F\u00f6rslag till kontrollplan`
- 0117: `Planritning`, `Prestandadeklaration`, `\u00d6vriga filtyper`
- 0160: `Situationsplan`, `Planritning`, `\u00d6vriga filtyper`
- 0162: `Planritning`, `Kontrollplan`, `Broschyr`
- 0188: `Situationsplan i skala 1:400, 1:500 eller 1:1000`, `Planritning i skala 1:100`, `\u00d6vriga bilagor`

I e2e_prod-körningen (fulla handlingar) triggas raderna inte eftersom alla fält har filer; strängsökningen ovan bekräftar 0 'mont\u00f6r'-träffar.

## W4 — Danderyds situationsplan som notis
OK

Kodändringar i `startklart/generators/kundguide.py`:
- `_ladda_upp_tabell` returnerar `(tabell, notis)`; fält med `lage=ej_tillamplig` som har filer utelämnas ur tabellen och deras `ej_tillamplig_text` samlas i `notis`-listan.
- `_bygg_steg` lägger till ett `Observera`-step efter `Ladda upp handlingar` för varje notis-text.
- `generate_kundguide` räknar `antal_etjanst` från `upload_rader`-rader där `lage != 'ej_tillamplig'` och använder till `_piller`.

4 nya tester i `tests/test_w4_danderyd_notis.py`:
```
tests/test_w4_danderyd_notis.py::test_piller_3_filer_vid_befintlig_skorsten_0162 PASSED
tests/test_w4_danderyd_notis.py::test_situationsplan_inte_som_tabellrad_0162 PASSED
tests/test_w4_danderyd_notis.py::test_notis_text_finns_i_guiden_0162 PASSED
tests/test_w4_danderyd_notis.py::test_zipfilen_lista_har_fyra_filer_0162 PASSED
4 passed in 1.50s
```

Mejl för 0162 KUNDFLODE=0 (W4d) — `output/e2e_129/montor_0162/mejl_fulltext.txt` oförändrat:
```
BILAGOR
1_Planritning.pdf: laddas upp i fältet Planritning
Fasadritning: saknas, kontakta din montör
2_Kontrollplan.pdf: laddas upp i fältet Kontrollplan
3_Prestandadeklaration_eldstad.pdf: laddas upp i fältet Broschyr
4_Situationsplan.pdf: Situationsplan finns i zip-filen men behöver inte laddas upp. Danderyds e-tjänst har inget fält för den.
kundguide.pdf: steg-för-steg-guiden, laddas inte upp
```

## W5 — körning, hela sviten och dokumenten
OK

W5a — Server `KUNDFLODE=1 MEJL_AKTIV=0` + `e2e_prod.py --rokkanal befintlig` för alla fem:
```
e2e_prod OK, run_id=eldstad_taby_lahall_12_9_2ac0205d
e2e_prod OK, run_id=eldstad_norrtalje_marum_8_32_9e78b80f
e2e_prod OK, run_id=eldstad_vallentuna_hacksta_1_14_b86ae043
e2e_prod OK, run_id=eldstad_osteraker_margretelund_13_4_a53cef40
e2e_prod OK, run_id=eldstad_danderyd_menja_6_342ed020
```

guide_text.txt skrivet för alla fem:
```
0115 skrivit output/e2e_129/0115/guide_text.txt 2351 tecken
0117 skrivit output/e2e_129/0117/guide_text.txt 2565 tecken
0160 skrivit output/e2e_129/0160/guide_text.txt 2409 tecken
0162 skrivit output/e2e_129/0162/guide_text.txt 2732 tecken
0188 skrivit output/e2e_129/0188/guide_text.txt 2487 tecken
```

0160 guide_text.txt (fullständig):
```
StartKlart
Så lämnar du in din anmälan
Anmälan om eldstad / rökkanal  ·  Täby kommun  ·  Lahäll 12:9
Tar cirka 10–15 minuter
Du behöver BankID
4 filer att ladda upp
Det här finns i zip-filen du laddade ner
1_Fasadritning.pdf
2_Situationsplan.pdf
3_Prestandadeklaration_eldstad.pdf
4_Kontrollplan.pdf
Frågor? Kontakta Testfirma
Test Montör
Testfirma
070-000 00 00
```

0162 guide_text.txt (fullständig):
```
StartKlart
Så lämnar du in din anmälan
Anmälan om eldstad / rökkanal  ·  Danderyd kommun  ·  Menja 6
Tar cirka 10–15 minuter
Du behöver BankID
3 filer att ladda upp
Det här finns i zip-filen du laddade ner
1_Planritning.pdf
2_Kontrollplan.pdf
3_Prestandadeklaration_eldstad.pdf
4_Situationsplan.pdf
Frågor? Kontakta Testfirma
Test Montör
Testfirma
070-000 00 00
...
Observera
Situationsplan finns i zip-filen men behöver inte laddas upp. Danderyds e-tjänst har inget fält för den.
```

W5b — Server `KUNDFLODE=0 MEJL_AKTIV=1` + `e2e_prod.py --rokkanal befintlig --kommun 0162`:
```
e2e_prod OK, run_id=eldstad_danderyd_menja_6_847acb62
```

W5c — pytest-slutrad hela sviten med servern igång:
```
1977 passed, 1 skipped, 28 warnings in 454.65s (0:07:34)
```

Neon-vakten:
```
0
```

pilotklart.py:
```
Totalt: 5/5 PASS
```

sok_personnummer.py:
```
Inga personnummer hittade.
```

kontrollera_integritet.py:
```
RESULTAT: OK
```

Server stoppad:
```
stoppad
```

W5d — STATUS.md (session 129 överst, session 126 flyttad till `docs/status_arkiv.md`), docs/ref/eldstad_mejl.md (Danderyd-sektion + ny KUNDFLODE=1-sektion), docs/ref/frontend.md (du-texter-sektion utökad), docs/ref/tester.md (test_w3_montortexter + test_w4_danderyd_notis).

head -20 STATUS.md:
```
# STATUS.md — StartKlart

> **Syfte:** Aktuellt projektläge: de tre senaste sessionerna, Nästa och Kända rester. Alltid senast överst.
> För arbetsregler, se CLAUDE.md. För teknisk referens, se `docs/ref/`.
> Senast uppdaterad: 2026-10-12 (session 129)

> Arkiv: [docs/status_arkiv_75_97b.md](docs/status_arkiv_75_97b.md) (session 75–97b), [docs/status_arkiv.md](docs/status_arkiv.md) (äldre)

## Nästa

1. **Nytt flöde under piloten: kunden gör allt själv.** Session 120 deployas inte; flödet byggs om så att fastighetsägaren själv lämnar in med eget BankID.
2. **Pilotstart** med två firmor, en i Täby och en i Norrtälje. Piloten är gratis och StartKlart är inte ombud.
3. **Skarp körning i produktion** finns för Täby (sessionerna 96 och 113), Norrtälje (session 99), Vallentuna (session 103), Österåker (sessionerna 110 och 119) och Danderyd (session 111).
4. **Vägar i situationsplanen** från NVDB (Trafikverket), om de behövs. OpenStreetMap får inte användas.
5. **Utredning om egen fasadritning**, se `docs/ref/fasadritning_utredning.md`.

## Kända rester

- Alla fem kommuner kräver fasadritning även vid befintlig rökkanal (beslut 2026-10-12). Styrs via `bilagor.falt` + `startklart/rules/fasad.py:fasadritning_niva` som läser `lage=kravs`/`valfri` ur `data/byggr/<kod>.json`.
```

## W6 — commits, granskning, spegling
OK

Kod-commit + push:
```
[main 9c5770f] feat(kundguide): du-texter + fasad-saknas i KUNDFLODE=1, Danderyd situationsplan som notis
 3 files changed, 230 insertions(+), 18 deletions(-)
   dc973d9..9c5770f  main -> main
```

Docs-commit + push:
```
[main ac2ad45] docs: uppdatera CLAUDE.md och STATUS.md
 5 files changed, 46 insertions(+), 20 deletions(-)
   9c5770f..ac2ad45  main -> main
```

git show --stat HEAD:
```
commit ac2ad45abb540bb7848e23df45e6baede5cc146a
    docs: uppdatera CLAUDE.md och STATUS.md

 STATUS.md                | 30 ++++++++++++++----------------
 docs/ref/eldstad_mejl.md | 15 +++++++++++++--
 docs/ref/frontend.md     |  4 ++--
 docs/ref/tester.md       |  2 ++
 docs/status_arkiv.md     | 15 +++++++++++++++
```

git status --short: ren.

bash scripts/server.sh status:
```
stoppad
```

python3 scripts/spegla_docs.py:
```
Speglat 25 filer till /Users/max/StartKlart/output/docs
```

git rev-parse HEAD origin/main:
```
ac2ad45abb540bb7848e23df45e6baede5cc146a
ac2ad45abb540bb7848e23df45e6baede5cc146a
```

granska.py:
```
SKREV /Users/max/StartKlart/output/granskning/129.md
```

FALLNA KOMMANDON ur `output/granskning/129.md`:
```
- 2026-10-12T15:05:10Z  exit=1  python3 -m pytest tests/ -q --no-header -x --tb=short
- 2026-10-12T15:05:44Z  exit=1  python3 -m pytest tests/ -q --no-header --tb=line --ignore=tests/test_docs_storlek.py
- 2026-10-12T15:13:41Z  exit=1  python3 -m pytest tests/test_frontend_pilot_j4.py -v --tb=short
- 2026-10-12T15:20:47Z  exit=1  grep (ingen trafft)
- 2026-10-12T15:22:46Z  exit=1  grep (ingen trafft)
- 2026-10-12T15:26:02Z  exit=1  ls tests/test_w3*
- 2026-10-12T15:26:32Z  exit=1  python3 -m pytest tests/test_w3_montortexter.py -v --tb=short
- 2026-10-12T15:33:00Z  exit=2  grep (fil saknas)
- 2026-10-12T15:52:18Z  exit=1  python3 -m pytest tests/ --tb=no -r s --no-header
- 2026-10-12T16:02:22Z  exit=1  python3 -m pytest tests/ --tb=short -q
- 2026-10-12T16:18:53Z  exit=1  grep -c ANVAND INTE PRODUKTIONS-DB
```

SKIPPADE ur `output/granskning/129.md`:
```
- 2026-10-12T15:05:44Z  1 skipped (hel svit)
- 2026-10-12T15:42:21Z  2 skipped (hel svit)
- 2026-10-12T16:00:33Z  60 skipped (hel svit)
- 2026-10-12T16:02:22Z  1 skipped (hel svit)
- 2026-10-12T16:11:09Z  1 skipped (hel svit)
```

HEAD lokalt: `ac2ad45abb540bb7848e23df45e6baede5cc146a`
origin/main: `ac2ad45abb540bb7848e23df45e6baede5cc146a`
VPS: oförändrad på `e0afc27` (ej kontrollerad per spec).

## Förslag

- Lägg kundguide_layout.py en liten `s.get('text_slut')`-stöd så notis-steget `Observera` kan ligga under tabellen utan egen stegnumrering.
- Flytta `_MONTOR_NAMN` i `scripts/e2e_prod.py` till ett namn utan `Mont\u00f6r` så guidens case-insensitive scan också blir ren (frånsett person-namn).
- Lägg `tests/test_frontend_pilot_j4.py` som skipp när `KUNDFLODE=1` i servermiljön; i dag faller testen när full svit körs mot server med KUNDFLODE=1.
