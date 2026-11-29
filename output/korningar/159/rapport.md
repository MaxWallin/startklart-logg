# AVSLUTSRAPPORT Session 159

## BD — e2e_prod.py följer fem steg
Status: OK

Lokalkörning av `scripts/e2e_prod.py` före rättning föll på `.doc-item`-timeout 120 s eftersom skriptet klickade `#eld-btn-gen` efter kartklicket och fastnade i fasadsteget `#eldp4f` (stegmätaren byggdes om till 5 steg med Fasad aktivt). Jag öppnade `output/e2e_159_pre/0160/vid_fel.png` med Read och såg sidan "Eldstad / rökkanal", stegmätaren 1 Fastighet / 2 Uppgifter / 3 Planritning / **4 Fasad (aktivt)** / 5 Handlingar, FASADRITNING-kortet med Sadeltak (valt), vägghöjd 2,6 m, taklutning 27°, skorsten över nock 1,0 m, förhandsvisning renderad med skorstenshöjder, "Skorstenen står där du placerade eldstaden. Vardagsrum, bottenvåning.", och knappen "Handlingar" längst ner. Skriptet rättades: `_FIRMA='Testfirma AB'`, `_fyll_fasad_steg4` fyller `#eldp4f` och klickar `#eld-btn-fasad-next`, `_vanta_fasad_eller_resultat` avgör om fasadsteget visas, `.doc-item`-väntan höjd till 180 s, API-svar >=400 loggas till `api_fel.txt`, extra skärmbilder `steg2.png`/`steg4.png`/`sista_sidan.png`. Lokal 0160 med KUNDFLODE=1 därefter: `e2e_prod OK, run_id=eldstad_taby_lahall_12_9_ce260a03`, zip-filen har `3_Fasadritning.pdf`, `api_fel.txt` tom. Commit + push `08ffb61`.

```
$ bash scripts/server.sh start KUNDFLODE=1
SERVER OK

$ python3 scripts/e2e_prod.py --bas http://localhost:8000 --kommun 0160 --ut output/e2e_159_pre/0160 --rokkanal befintlig --takform sadeltak --vagghojd 2,6 --taklutning 27 --skorsten-over-nock 1,0
...
playwright._impl._errors.TimeoutError: Page.wait_for_selector: Timeout 120000ms exceeded.
Call log:
  - waiting for locator(".doc-item") to be visible

$ python3 /tmp/snap_fel.py
aktiv_panel=wp1,kbp1,eldp4f,solp1
OK screenshot vid_fel.png

$ python3 scripts/e2e_prod.py --bas http://localhost:8000 --kommun 0160 --ut output/e2e_159_lokal/0160 --rokkanal befintlig --takform sadeltak --vagghojd 2,6 --taklutning 27 --skorsten-over-nock 1,0
e2e_prod OK, run_id=eldstad_taby_lahall_12_9_ce260a03

$ ls output/e2e_159_lokal/0160/
api_fel.txt  falt_steg2.txt  kundguide.pdf  paket.zip  resultatsida.png  resultatsida_text.txt  sista_sidan.png  startsida.png  steg2.png  steg4.png  zip.txt

$ cat output/e2e_159_lokal/0160/api_fel.txt
(tom)

$ cat output/e2e_159_lokal/0160/zip.txt
Archive:  output/e2e_159_lokal/0160/paket.zip
    50906  kundguide.pdf
  1077487  1_Situationsplan.pdf
    13844  2_Planritning.pdf
    15439  3_Fasadritning.pdf
   537334  4_Prestandadeklaration_eldstad.pdf
     2779  5_Kontrollplan.pdf

$ git log --oneline -1
08ffb61 fix(session159): e2e_prod.py foljer kundflodets fem steg
```

## BE — kontroll i fem kommuner mot produktionen
Status: OK

Alla fem kommuner (0160/0188/0115/0117/0162) körde igenom med rättat skript mot `https://startklart.ai` (produktion = f4c9d18), rökkanal `befintlig`, utan `--skicka`. Varje kommun svarade `e2e_prod OK`. `api_fel.txt` tom för alla fem. Zip innehåller 6 filer inklusive Fasadritning.pdf per kommun; prefixens siffror varierar (0160/0188 `3_Fasadritning.pdf`, 0115 `1_Fasadritning.pdf`, 0117/0162 `2_Fasadritning.pdf`). Fasadritningens kommunrad per kommun: `Täby kommun`, `Norrtälje kommun`, `Vallentuna kommun`, `Österåkers kommun`, `Danderyds kommun`. Kundguiden 1 sida för alla fem. Grep i `guide_text.txt`: `eget BankID` 1 st och `Efter startbeskedet` 1 st per kommun; `Fakturamottagare` och `Medsökande` saknas i 0160 (Täbys mall), 1 st i övriga fyra. Resultatsidan: `5 handlingar klara`, `KUNDFLODE: mejlsteget doljs` i alla fem.

Öppnade `output/e2e_prod_159/0160/steg2.png`: visar steg 2 (Uppgifter aktivt) med stegmätaren 4 steg (Fastighet, Uppgifter, Planritning, Handlingar — Fasad döljs eftersom eldWizStep inte körs om vid rökkanal-byte, stegmätaren byggs på panelbyte), rutor Åtgärd (`Nyinstallation av eldstad` vald), Fastighet (LAHÄLL 12:9 — Täby, Villa/småhus vald, 1 våning), Eldstad (Contura/i8, rökrör 150, konstruktion och förbränningsluft `Välj…`), Rökkanal (`Befintlig skorsten` vald), Installatör med `FÖRETAGSNAMN *` = `Testfirma AB`, `KONTAKTPERSON` = `Test Kontakt`, `TELEFON` = `070-000 00 00`.

Öppnade `output/e2e_prod_159/0160/steg4.png`: visar fasadsteget (Fasad aktivt, stegmätaren 5 steg), FASADRITNING-kortet med Sadeltak vald, vägghöjd 2,6 m (reglage + fält), takform-reglage `Jag vet taklutningen` vald, taklutning 27°, skorsten över nock 1,0 m, länk `Jag har en egen fasadritning`, FÖRHANDSVISNING-kortet med `Uppdaterar…` och grön ruta `Skorstenen står där du placerade eldstaden. Vardagsrum, bottenvåning.`.

Öppnade `output/e2e_prod_159/0162/sista_sidan.png`: visar sista steget (stegmätaren 5 steg, Handlingar aktivt), rubrikrad `Anmälan krävs vid installation/ändring av eldstad (PBL 6 kap 5 §). Sotarbesiktning krävs innan slutbesked.`, badge `5 handlingar klara`, lista GENERERADE HANDLINGAR: Situationsplan (PDF/PNG), Planritning Skala 1:100 (PDF/PNG), Fasadritning (PDF), Prestandadeklaration eldstad Contura i8 · EN 16510 · 2025-10-15 (PDF), Kontrollplan Förslag till kontrollplan (PDF), Kundguide Steg för steg för dig (PDF), länk `Ladda ner allt (zip) ↓`.

Ingen produktionsavvikelse — alla fem genererade handlingarna lika i produktion som på localhost.

```
$ for k in 0160 0188 0115 0117 0162; do python3 scripts/e2e_prod.py --bas https://startklart.ai --kommun $k --ut output/e2e_prod_159/$k --rokkanal befintlig --takform sadeltak --vagghojd 2,6 --taklutning 27 --skorsten-over-nock 1,0; done
e2e_prod OK, run_id=eldstad_taby_lahall_12_9_ea6156c9
e2e_prod OK, run_id=eldstad_norrtalje_marum_8_32_6e116260
e2e_prod OK, run_id=eldstad_vallentuna_hacksta_1_14_84d94295
e2e_prod OK, run_id=eldstad_osteraker_margretelund_13_4_db43c258
e2e_prod OK, run_id=eldstad_danderyd_menja_6_f6c44b7e

$ for k in 0160 0188 0115 0117 0162; do echo "--- $k zip ---"; cat output/e2e_prod_159/$k/zip.txt | tail -8; echo "--- $k api_fel ---"; cat output/e2e_prod_159/$k/api_fel.txt; done
--- 0160 zip ---
    50906  kundguide.pdf
  1076232  1_Situationsplan.pdf
    11445  2_Planritning.pdf
    14755  3_Fasadritning.pdf
   537334  4_Prestandadeklaration_eldstad.pdf
     2779  5_Kontrollplan.pdf
--- 0160 api_fel ---
--- 0188 zip ---
    51469  kundguide.pdf
  1327810  1_Situationsplan.pdf
    11299  2_Planritning.pdf
    14605  3_Fasadritning.pdf
   537334  4_Prestandadeklaration_eldstad.pdf
     2783  5_Kontrollplan.pdf
--- 0188 api_fel ---
--- 0115 zip ---
    51362  kundguide.pdf
    14764  1_Fasadritning.pdf
    11117  2_Planritning.pdf
  1253126  3_Situationsplan.pdf
   537334  4_Prestandadeklaration_eldstad.pdf
     2779  5_Kontrollplan.pdf
--- 0115 api_fel ---
--- 0117 zip ---
    51728  kundguide.pdf
    11266  1_Planritning.pdf
    14734  2_Fasadritning.pdf
   537334  3_Prestandadeklaration_eldstad.pdf
  1353646  4_Situationsplan.pdf
     2789  5_Kontrollplan.pdf
--- 0117 api_fel ---
--- 0162 zip ---
    51520  kundguide.pdf
    11297  1_Planritning.pdf
    14612  2_Fasadritning.pdf
     2775  3_Kontrollplan.pdf
   537334  4_Prestandadeklaration_eldstad.pdf
  1051758  5_Situationsplan.pdf
--- 0162 api_fel ---

$ python3 -c "...kundguide-sidor + fasadritning kommunrad..."
0160 kundguide: 1 sidor
  0160 fasad: Täby kommun
0188 kundguide: 1 sidor
  0188 fasad: Norrtälje kommun
0115 kundguide: 1 sidor
  0115 fasad: Vallentuna kommun
0117 kundguide: 1 sidor
  0117 fasad: Österåkers kommun
0162 kundguide: 1 sidor
  0162 fasad: Danderyds kommun

$ python3 -c "...grep sökord i guide_text..."
0160 eget BankID: 1   Fakturamottagare: 0   Medsökande: 0   Efter startbeskedet: 1
0188 eget BankID: 1   Fakturamottagare: 1   Medsökande: 1   Efter startbeskedet: 1
0115 eget BankID: 1   Fakturamottagare: 1   Medsökande: 1   Efter startbeskedet: 1
0117 eget BankID: 1   Fakturamottagare: 1   Medsökande: 1   Efter startbeskedet: 1
0162 eget BankID: 1   Fakturamottagare: 1   Medsökande: 1   Efter startbeskedet: 1
```

## BF — fasadsteget vid befintlig skorsten
Status: OK (avvikelse mot Max beslut — se Förslag 1)

`fasad_rokkanal_typer` definieras i `startklart/rules/kommunkrav.py:440` (DEFAULT), `:450` (TABY 0160), `:478` (NORRTALJE 0188), `:519` (VALLENTUNA 0115), `:598` (OSTERAKER 0117), `:686` (DANDERYD 0162). DEFAULT och 0160 har `['invandig', 'utanpaliggande']` — utan `'befintlig'`. 0188/0115/0117/0162 har alla tre. `/api/actions/kommunkrav/<kod>` returnerar två fält: `fasad_rokkanal_typer` (fallback ur `kommunkrav.py`) och `fasadritning_niva_per_rokkanal` (auktoritativ, kommer ur `startklart/rules/fasad.py:fasadritning_niva_per_rokkanal` → `fasadritning_niva` som läser `bilagor.falt` / `steg[eldstad].5_bilagor.falt` med `roll=Fasadritning` → `logiska_nycklar=['fasad']` ur `startklart/data/byggr/<kod>.json`). Produktionen svarar för alla fem kommuner `fasadritning_niva_per_rokkanal = {befintlig:kravs, invandig:kravs, utanpaliggande:kravs}`. Klienten (`static/js/eldstad.js:266-275`, `static/js/wizard.js:50-80`, `eldFasadStegAktivt` i `static/js/eldstad.js:885-892`) läser först `fasadritning_niva_per_rokkanal` och faller tillbaka på `fasad_rokkanal_typer` bara om det förra saknas. Fasadsteget visas därför för alla fem kommuner även vid `befintlig`, och `N_Fasadritning.pdf` hamnar i alla fem zip:erna (BE:s zip.txt bekräftar). Ingen kod ändrad.

```
$ grep -n "fasad_rokkanal_typer" startklart/rules/kommunkrav.py
440:    'fasad_rokkanal_typer': ['invandig', 'utanpaliggande'],
450:    'fasad_rokkanal_typer': ['invandig', 'utanpaliggande'],
478:    'fasad_rokkanal_typer': ['invandig', 'utanpaliggande', 'befintlig'],
519:    'fasad_rokkanal_typer': ['invandig', 'utanpaliggande', 'befintlig'],
598:    'fasad_rokkanal_typer': ['invandig', 'utanpaliggande', 'befintlig'],
686:    'fasad_rokkanal_typer': ['invandig', 'utanpaliggande', 'befintlig'],

$ grep -n "fasad_rokkanal_typer\|fasadritning_niva" startklart/routes/actions.py
8:from ..rules.fasad import fasadritning_niva_per_rokkanal as _fasad_per_rok
62:    krav['fasadritning_niva_per_rokkanal'] = _fasad_per_rok(kod, arendetyp)

$ for k in 0160 0188 0115 0117 0162; do echo "--- $k ---"; curl -sS https://startklart.ai/api/actions/kommunkrav/$k | python3 -c "import json,sys; d=json.load(sys.stdin); print('fasad_rokkanal_typer:', d.get('fasad_rokkanal_typer')); print('fasadritning_niva_per_rokkanal:', d.get('fasadritning_niva_per_rokkanal'))"; done
--- 0160 ---
fasad_rokkanal_typer: ['invandig', 'utanpaliggande']
fasadritning_niva_per_rokkanal: {'befintlig': 'kravs', 'invandig': 'kravs', 'utanpaliggande': 'kravs'}
--- 0188 ---
fasad_rokkanal_typer: ['invandig', 'utanpaliggande', 'befintlig']
fasadritning_niva_per_rokkanal: {'befintlig': 'kravs', 'invandig': 'kravs', 'utanpaliggande': 'kravs'}
--- 0115 ---
fasad_rokkanal_typer: ['invandig', 'utanpaliggande', 'befintlig']
fasadritning_niva_per_rokkanal: {'befintlig': 'kravs', 'invandig': 'kravs', 'utanpaliggande': 'kravs'}
--- 0117 ---
fasad_rokkanal_typer: ['invandig', 'utanpaliggande', 'befintlig']
fasadritning_niva_per_rokkanal: {'befintlig': 'kravs', 'invandig': 'kravs', 'utanpaliggande': 'kravs'}
--- 0162 ---
fasad_rokkanal_typer: ['invandig', 'utanpaliggande', 'befintlig']
fasadritning_niva_per_rokkanal: {'befintlig': 'kravs', 'invandig': 'kravs', 'utanpaliggande': 'kravs'}
```

## BG — avslut
Status: OK

STATUS.md (session 159 överst, session 156 → arkiv), docs-commit + push. Pilotklart 5/5 PASS. Inga personnummer. Integritet OK. Docs speglade. Servern stoppad, port 8000 fri. Granska 159 skriven.

```
$ wc -c CLAUDE.md STATUS.md
   29959 CLAUDE.md
   15959 STATUS.md

$ python3 -m pytest tests/test_docs_storlek.py -q
5 passed in 0.09s

$ git commit -m "docs: uppdatera CLAUDE.md och STATUS.md"
[main 9636214] docs: uppdatera CLAUDE.md och STATUS.md

$ git push
   08ffb61..9636214  main -> main

$ python3 scripts/pilotklart.py
Totalt: 5/5 PASS

$ python3 scripts/sok_personnummer.py
Inga personnummer hittade.

$ python3 scripts/kontrollera_integritet.py
RESULTAT: OK

$ python3 scripts/spegla_docs.py
Speglat 28 filer till /Users/max/StartKlart/output/docs

$ bash scripts/server.sh stop && bash scripts/server.sh status
stoppad

$ lsof -i :8000
exit=1 (port fri)

$ python3 scripts/gallra_lokalt.py --radera
Antal: 5
Raderade: 5

$ python3 scripts/granska.py --session 159 --bas f4c9d18
SKREV /Users/max/StartKlart/output/granskning/159.md
```

Fallna kommandon ur `output/granskning/159.md`:

```
2026-10-16T06:15:39Z
2026-10-16T06:16:53Z
2026-10-16T06:19:57Z
2026-10-16T06:29:54Z
2026-10-16T06:30:06Z
2026-10-16T06:30:28Z
2026-10-16T06:30:46Z
2026-10-16T06:37:55Z
```

## HEAD
- HEAD lokalt: 9636214797e1cdf5ce7ace722a4cef7378edab9d
- origin/main: 9636214797e1cdf5ce7ace722a4cef7378edab9d
- VPS: f4c9d18686edc3990544d9aa25325f4697f3b9f4 (oförändrat — ingen deploy enligt spec)

## Förslag
1. Ändra `startklart/rules/kommunkrav.py:450` (TABY) och `:440` (DEFAULT) så att `fasad_rokkanal_typer` blir `['invandig', 'utanpaliggande', 'befintlig']`. Idag står motsägelsen i API-svaret för 0160: `fasad_rokkanal_typer` saknar `befintlig` medan `fasadritning_niva_per_rokkanal.befintlig = 'kravs'`. I praktiken påverkas inget (klienten läser den auktoritativa `fasadritning_niva_per_rokkanal` först), men fallback-fältet strider mot Max beslut 2026-10-12. (nytta: tar bort motsägelsen i API-svaret och synkar fallback med den auktoritativa källan, risk: låg.)
2. Lägg till `data/byggr/<kod>.json`-skriptfilen i både `startklart/data/byggr/` och granska pathvarianterna: hooken under BD föll första greppet mot `/data/byggr/` (riktig path är `startklart/data/byggr/`). Lätt att råka skriva fel. En envariabel i granska.py eller en liten helper (`byggr_path(kod)`) tar bort fallgropen. (nytta: färre fallna greps, risk: låg.)
3. Stegmätarens antal (4 eller 5 steg) uppdateras bara vid panelbyte (eldWizStep), inte vid rokkanal-byte i steg 2. Vid screenshot/UX-granskning i steg 2 syns därför bara 4 steg även när kunden valt `befintlig` som senare ger fasadsteg. Att binda `_eldRokkanalChange` till en `eldWizStep(nuvarandeSteg)`-tick skulle göra stegmätaren konsekvent redan i steg 2. (nytta: UI-konsekvens, risk: låg — ingen funktionell ändring.)
