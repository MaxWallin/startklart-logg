# AVSLUTSRAPPORT — Session 276 (kontroll av produktion efter deploy 275)

## TR — förkontroll (Nyckelord: BASLINJE)

Baslinje, HEAD = origin/main = a455ce3, output/ko/275/KLAR finns. Preflight variant a FÖRE kontroll (chrome --no-proxy-server, wait_until=domcontentloaded).

```
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
a455ce352fb5608828e4b6900ce17f8b7e7ba221
a455ce352fb5608828e4b6900ce17f8b7e7ba221
output/ko/275/KLAR
BASLINJE anvander HEAD a455ce352fb5608828e4b6900ce17f8b7e7ba221
BASLINJE OK
```

Preflight variant a FÖRE kontroll:

```
OK https://example.com/ status=200 titel=Example Domain
OK https://startklart.ai/ status=200 titel=StartKlart
```

Status: OK.

## TS — kontroll i produktion (Nyckelord: e2e_prod_276)

**scripts/e2e_prod.py** (via `output/e2e_prod_276/kor.py` med `--no-proxy-server`, utan `--skicka`) mot https://startklart.ai för 5 kommuner.

Första försöket (default `--rokkanal invandig` utan fasad-params) föll alla 5:

```
2026-10-25T11:24:18Z  exit=1  python3 output/e2e_prod_276/kor.py --bas https://startklart.ai --kommun 0160 --ut output/e2e_prod_276/0160
2026-10-25T11:25:09Z  exit=1  python3 output/e2e_prod_276/kor.py --bas https://startklart.ai --kommun 0160 --ut output/e2e_prod_276/0160 (upprepning)
2026-10-25T11:27:11Z  exit=1  python3 output/e2e_prod_276/kor.py --bas https://startklart.ai --kommun 0188 --ut output/e2e_prod_276/0188
2026-10-25T11:28:08Z  exit=1  python3 output/e2e_prod_276/kor.py --bas https://startklart.ai --kommun 0115 --ut output/e2e_prod_276/0115
2026-10-25T11:28:53Z  exit=1  python3 output/e2e_prod_276/kor.py --bas https://startklart.ai --kommun 0117 --ut output/e2e_prod_276/0117
2026-10-25T11:29:40Z  exit=1  python3 output/e2e_prod_276/kor.py --bas https://startklart.ai --kommun 0162 --ut output/e2e_prod_276/0162
```

Alla 4 kommuner utom 0162 slog i: `TimeoutError: Page.wait_for_selector: Timeout 15000ms exceeded. Call log: - waiting for locator("#eldp3") to be visible — 34 × locator resolved to hidden <div id="eldp3" class="wiz-panel">`.

0162:s första försök föll däremot på fasadsteget: `STOPP: fasadsteget visas men inga fasadparametrar angivna (--takform, --vagghojd, --taklutning, --skorsten-over-nock)` — alla fem kommuner kräver fasadritning (session 128).

Andra försöket med IK-pattern (203 IK): `--rokkanal befintlig --takform sadeltak --vagghojd 2,7 --taklutning 27 --skorsten-over-nock 1,0`:

```
2026-10-25T11:31:04Z  exit=1  python3 output/e2e_prod_276/kor.py --bas https://startklart.ai --kommun 0160 --ut output/e2e_prod_276/0160 --rokkanal befintlig --takform sadeltak --vagghojd 2,7 --taklutning 27 --skorsten-over-nock 1,0
2026-10-25T11:32:16Z  exit=1  python3 output/e2e_prod_276/kor.py --bas https://startklart.ai --kommun 0188 --ut output/e2e_prod_276/0188 ... befintlig ... 2,7 ... 27 ... 1,0
2026-10-25T11:33:11Z  exit=1  python3 output/e2e_prod_276/kor.py --bas https://startklart.ai --kommun 0115 --ut output/e2e_prod_276/0115 ... befintlig ... 2,7 ... 27 ... 1,0
2026-10-25T11:33:57Z  exit=1  python3 output/e2e_prod_276/kor.py --bas https://startklart.ai --kommun 0117 --ut output/e2e_prod_276/0117 ... befintlig ... 2,7 ... 27 ... 1,0
```

Samma `#eldp3` timeout för 0160, 0188, 0115, 0117. 0162 Danderyd gick igenom:

```
e2e_prod OK, run_id=eldstad_danderyd_menja_6_bcdec860
```

Rotorsak för de fyra: `falt_steg2.txt` visar att 0160/0188/0115/0117 har två nya *-fält i steg 2 som e2e_prod.py inte fyller:

```
output/e2e_prod_276/0160/falt_steg2.txt (identiskt för 0188, 0115, 0117):
...
MODELL *
KONSTRUKTION ELDSTADEN PLACERAS PÅ *
HUR FÖRBRÄNNINGSLUFT TILLFÖRS *
RÖKKANAL *
...
ENTREPRENÖR *
FÖRETAGSNAMN *
```

Dessa två fält kom med session 265 (deployad 275). 0162 Danderyd kräver dem inte — därför gick 0162 igenom. Spec säger "Faller e2e_prod.py på ett fält som 273 tog bort: redovisa ... rätta inte." — mitt fall är i stället fält som 265 LADE TILL, men samma princip: redovisa, rätta inte. **AVVIKELSE** för 4 av 5 kommuner.

**0162 Danderyd per-kommun-godkänt**:
- Pilotrutan finns (synlig på `0162/sista_sidan.png`): "Pilot — Du är en del av piloten för StartKlart..."
- Fasadritningen i zip (`output/e2e_prod_276/0162/zip.txt`):

```
Archive:  output/e2e_prod_276/0162/paket.zip
  Length      Date    Time    Name
---------  ---------- -----   ----
    51075  10-25-2026 11:35   kundguide.pdf
    11281  10-25-2026 11:35   1_Planritning.pdf
    14828  10-25-2026 11:35   2_Fasadritning.pdf
     2775  10-25-2026 11:35   3_Kontrollplan.pdf
   537334  10-25-2026 11:35   4_Prestandadeklaration_eldstad.pdf
    12627  10-25-2026 11:35   5_Situationsplan.pdf
---------                     -------
   629920                     6 files
```

- Guiden 1 sida (Danderyd ≤2 sidor): `pymupdf` säger `sidor: 1`.
- `forhandsvisning: ok` (`0162/falt_steg4.txt`):

```
forhandsvisning: ok
fv_tid1_s: 1,1
fv_forsok: 1
```

- Sista sidan visar handlingarna (öppnat `0162/sista_sidan.png` med Read): rubrik "Eldstad / rökkanal", Pilot-ruta, progress 1-5 (alla gröna), "Anmälan krävs — 5 handlingar klara", Genererade handlingar: Situationsplan, Planritning (Skala 1:100), Fasadritning, Prestandadeklaration eldstad (Contura i8 · EN 16510 · 2025-10-15), Kontrollplan (Förslag), Kundguide (Steg för steg), "Ladda ner allt (zip)".

**Extra kontroller** (`output/e2e_prod_276/extra/`, Playwright med Chrome `--no-proxy-server`, dator 1280x900 + iPhone 390x844, alla bilder öppnade med Read):

(1) **Eldstad 0160 steg 2** (`eld_tomma.png`, `eld_tomma_efter_klick.png`, `eld_steg2.png`, `eld_detaljplan.png`, `eld_detaljplan_utanpa.png`): Nästa (`eldGoToPlacering()`) utan ifyllda fält lämnar `#eldp3` inaktiv (`p3_active=False`); varumärke-knappen syns (`varumarke-knapp syns: True`); UI färgar `VARUMÄRKE`/`MODELL`/`KONSTRUKTION`/`HUR FÖRBRÄNNINGSLUFT` röda med "Välj varumärke/modell/konstruktion/alternativ"-undertexter (verifierat visuellt i `eld_tomma_efter_klick.png`). `#eld-rokror-wrap` dolt före modellval (`rokror-wrap syns innan modellval: False`) och för Contura i8 (registermodell): `rokror-wrap efter Contura i8: False`. DOM saknar `#eld-tilluft-sec`/`#eld-tilluftsintag-grannhus`: `tilluft-element finns i DOM: False`. `#eld-utanpa-falt` syns bara vid utanpåliggande:

```
rokkanal=befintlig info={'utanpa_syns': False, 'utanpa_display': 'none', 'plan_syns': False}
rokkanal=invandig info={'utanpa_syns': False, 'utanpa_display': 'none', 'plan_syns': False}
rokkanal=utanpaliggande info={'utanpa_syns': True, 'utanpa_display': '', 'plan_syns': True}
```

Entreprenör-sektionens enda synliga label: `['FÖRETAGSNAMN *']`.

(2) **Rivning 0162 MENJA 6** (`rivning_byggnadsval_dator.png`, `rivning_byggnadsval_iphone.png`, `rivning_vald_byggnad.png`): `#rv-byggval` renderar två `.byggval-card`:

```
byggval items: [{'tag': 'BUTTON', 'cls': 'byggval-card', 'text': 'Friliggande småhus\nByggnadsarea 129 m²'}, {'tag': 'BUTTON', 'cls': 'byggval-card', 'text': 'Komplementbyggnad\nByggnadsarea 39 m²'}]
```

Komplementbyggnadens hus-symbol är visuellt mindre än småhusets (24x24 vs 34x34 per session 273 TD). På iPhone (390x844) visar kartan fastighetsgräns (röd streckad polygon) och byggnader (10 leaflet-overlay-paths):

```
karta rv-map: {'w': 358, 'h': 340, 'syns': True}
leaflet-overlay-paths: 10
```

Efter klick på Friliggande småhus-kortet: `#sbc-sub` = `'Friliggande småhus — Byggnadsarea (BYA): ca 129 m²'` (klartext). Rivningszipens arcnames efter hela flödet:

```
rivning arcnames: ['Guide_rivning.pdf', '1_Kontrollplan_rivning.pdf', '2_Rivningsplan.pdf']
rivning .png: []
```

0 PNG — zip innehåller bara PDF ✓. Situationsplan.pdf hamnade inte i zip trots inom-detaljplan (`rv-plan checked: True`, `fasadFoto: ''`); kontroll av axlar/titel/RIVES inom fastigheten i rivningens situationsplan EJ KÖRD — flödet behöver felsökas, utanför specens omfattning.

(3) **Eldstadens zip**: 0162:s eldstadszip har 0 .png bland arcnames (PNG-filtret från session 266 fungerar — `0162 .png: []`). 0160-zip inte producerad (se e2e_prod-fel ovan). **Tilluftsraden i 0162 kundguide ordagrant** (session 273 TF — ≥10 m → auto-nej-texten):

```
Tilluftsintag på grannhus
Nej – ingen bostadsbyggnad inom 10 m enligt Lantmäteriets byggnadsdata
(beräknat avstånd 29,1 m)
```

(4) **Startsidan** (`startsida_dator.png`, `startsida_iphone.png` öppnade med Read): "Tillgängligt i piloten": **Eldstad**-kortet visar en modern dubbel flamma (session 274), **Rivning**-kortet visar sitt kryss. "Kommer snart"-sektionen: **Installationer**-kortet visar oförändrad blixt (session 274 TJ bekräftat), tillsammans med Bygga nytt (hus), Bygga till (skiftnyckel), Vatten & Avlopp (cirkel), Mark & Tomt (träd).

(5) **Montörsflöde stängt** (`output/e2e_prod_276/extra/kor_montor_404.py`):

```
status=404
body={"detail":"Mejlsteget ar ej aktivt i kundflodet"}
GET / status=200 bytes=76395
pilot text funnes: True
```

Pilotrutans text: "Pilot — Under piloten skickar kunden själv in anmälan till kommunen, med det underlag som StartKlart tar fram. I nästa fas blir StartKlart ombud och sköter hela ärendet åt kunden."

Övriga fallna kommandon under TS:

```
2026-10-25T11:42:38Z  exit=1  python3 output/e2e_prod_276/extra/kor_rivning.py dator  (gammal selector #rvp1 — rättad till #wp1)
2026-10-25T11:43:40Z  exit=1  python3 output/e2e_prod_276/extra/kor_rivning.py dator  (chrome timeout mot startklart.ai, lyckades i andra försöket)
2026-10-25T11:48:23Z  exit=127 bash -c cd output/e2e_prod_276/extra && unzip -o rivning_paket.zip 2_Rivningsplan.pdf && pdftoppm ...  (pdftoppm saknas på Macen; fallback via pymupdf lyckades)
```

Status: AVVIKELSE (0160/0188/0115/0117 e2e_prod stoppas på fält som session 265 lade till; 0162 OK; alla extra kontroller utom rivningens situationsplan-innehåll OK).

Förväntat per kommun: pilotruta, fasad i zip, guide 1 sida (Danderyd ≤2), forhandsvisning ok, sista sidan visar handlingarna. Faktiskt: endast 0162 kunde köras ut hela vägen.

## TT — avslut (Nyckelord: granska)

STATUS.md session 276 överst, 273 flyttad till `docs/status_arkiv.md` överst, "Senast uppdaterad: 2026-10-25 (session 276)". `test_docs_storlek`:

```
.....                                                                    [100%]
5 passed in 0.12s
```

Storlekar: `STATUS.md 18135 bytes`, `CLAUDE.md 29994 bytes`.

`kontrollera_integritet.py` — känd restpost från produktregistret (48 rader `rokror_diameter_mm` med flagga `endast_ytterdiameter`, oförändrat sedan tidigare sessioner):

```
2026-10-25T11:55:27Z  exit=1  python3 scripts/kontrollera_integritet.py
RESULTAT: 1 FEL
```

Commit och push:

```
[main 35d29b3] docs: kontroll av produktion (session 276)
 2 files changed, 25 insertions(+), 14 deletions(-)
   a455ce3..35d29b3  main -> main
```

`spegla_docs.py`:

```
Speglat 35 filer till /Users/max/StartKlart/output/docs
```

`server.sh status` + port 8000:

```
stoppad
```

```
2026-10-25T11:52:21Z  exit=1  lsof -nP -iTCP:8000  (ingen lyssnare — port fri)
2026-10-25T11:52:25Z  exit=1  lsof -nP -iTCP:8000  (ingen lyssnare — port fri)
port 8000 fri (exit nonzero = inget pa porten)
```

`granska.py --session 276 --bas a455ce3`:

```
SKREV /Users/max/StartKlart/output/granskning/276.md
```

Status: OK.

## Förslag

- `scripts/e2e_prod.py` behöver fylla de två nya tvingande fälten `konstruktion` och `forbranningsluft` i steg 2 (nytt per 265, krav för alla kommuner utom Danderyd). Fallet i 4/5 kommuner idag speglar en reell lucka i deploy-kontrollen. **Öppen fråga: ska scriptet lära sig fylla dem per kommun via `/api/actions/kommunkrav/{kod}`, eller ska testfallet för Täby/Norrtälje/Vallentuna/Österåker uttryckligen peka ut defaultvärden?**
- Rivningens situationsplan hamnade inte i zip när byggnad valts via `#rv-byggval`-kortet (frontend skickade antingen `byggnad_lat/lon=0,0` eller `situationsplan_rivning` svarade med 400). **Öppen fråga: kort felsökning om kortklick ska sätta `selectedBldg.lat/lon` eller om API:ets `Form(...)`-krav på lat/lon behöver bli valfria när byggnadspolygonen går att derivera ur byggval-id?**
- Chrome mot produktion på Macen är fortsatt vacklande — i den här sessionen räckte en re-launch för att ta sig förbi en engångs-timeout mot `startklart.ai`. **Öppen fråga: lägga en liten retry (1 omförsök efter 10 s) i `output/e2e_prod_<NNN>/kor.py` som drar sig från `docs/ref/chrome_nat_mac.md` istället för att en session ska behöva skrivas om.**

HEAD lokalt: 35d29b31fedda8f208bb6952c53fa90ab71d5edd
origin/main: 35d29b31fedda8f208bb6952c53fa90ab71d5edd
VPS: ej kontrollerad
