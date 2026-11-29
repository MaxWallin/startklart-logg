# AVSLUTSRAPPORT session 247 — Deploy-kontroll (bara läsning) av produktion e0f876e

## PA — förkontroll

Status: OK. Nyckelord: BASLINJE.

```
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
---
f684cd4 feat(session246): rattningar i rivningsguiden efter 244
65195fc feat(session244): kundguide for rivningsflodet + startsidekortet
f4500d1 docs: uppdatera CLAUDE.md och STATUS.md
c988658 docs: uppdatera CLAUDE.md och STATUS.md
e0f876e feat(session241): rattning av kommunnamn Osteraker fran 0163 till 0117 i KOMMUNNAMN + 0115 Vallentuna
---
HEAD lokalt   = f684cd47756484caf65331425d146fee96045249
origin/main   = f684cd47756484caf65331425d146fee96045249
```

output/ko/246/KLAR + baslinje:
```
-rw-r--r--  1 max  staff  149 Oct 22 09:47 output/ko/246/KLAR
---
BASLINJE OK
```

Playwright-prob example.com (channel='chrome', domcontentloaded, timeout 20 s):
```
STATUS 200 dt=0.21
```

Chrome når nätet. Ingen testsvit (ingen kod ändras, enligt specen).

## PB — kontroll i produktion

Status: OK. Nyckelord: e2e_prod_247.

### Fem kommuner via scripts/e2e_prod.py (utan --skicka, rokkanal befintlig, sadeltak)
```
0160 Täby       : e2e_prod OK, run_id=eldstad_taby_lahall_12_9_98bf7721
0188 Norrtälje  : e2e_prod OK, run_id=eldstad_norrtalje_marum_8_32_a1c8a102
0115 Vallentuna : e2e_prod OK, run_id=eldstad_vallentuna_hacksta_1_14_9d22c4ef
0117 Österåker  : e2e_prod OK, run_id=eldstad_osteraker_margretelund_13_4_8cb356d9
0162 Danderyd   : e2e_prod OK, run_id=eldstad_danderyd_menja_6_02c97cec
```

Zip per kommun (alla fem har fasadritning + kundguide):
```
0160: kundguide.pdf, 1_Situationsplan.pdf, 2_Planritning.pdf, 3_Fasadritning.pdf, 4_Prestandadeklaration_eldstad.pdf, 5_Kontrollplan.pdf  (6 filer)
0188: kundguide.pdf, 1_Situationsplan.pdf, 2_Planritning.pdf, 3_Fasadritning.pdf, 4_Prestandadeklaration_eldstad.pdf, 5_Kontrollplan.pdf  (6 filer)
0115: kundguide.pdf, 1_Fasadritning.pdf, 2_Planritning.pdf, 3_Situationsplan.pdf, 4_Prestandadeklaration_eldstad.pdf, 5_Kontrollplan.pdf  (6 filer)
0117: kundguide.pdf, 1_Planritning.pdf, 2_Fasadritning.pdf, 3_Prestandadeklaration_eldstad.pdf, 4_Situationsplan.pdf, 5_Kontrollplan.pdf  (6 filer)
0162: kundguide.pdf, 1_Planritning.pdf, 2_Fasadritning.pdf, 3_Kontrollplan.pdf, 4_Prestandadeklaration_eldstad.pdf, 5_Situationsplan.pdf  (6 filer)
```

Guidens sidor:
```
0160 sidor=1
0188 sidor=1
0115 sidor=1
0117 sidor=1
0162 sidor=1
```

falt_steg4 per kommun (forhandsvisning: ok för alla):
```
0160: forhandsvisning: ok  (fv_tid1_s: 9,7, forsok: 1)
0188: forhandsvisning: ok  (fv_tid1_s: 15,0, fv_tid2_s: 15,0, forsok: 2)
0115: forhandsvisning: ok  (fv_tid1_s: 8,8, forsok: 1)
0117: forhandsvisning: ok  (fv_tid1_s: 13,0, forsok: 1)
0162: forhandsvisning: ok  (fv_tid1_s: 4,3, forsok: 1)
```

Pilotrutan: GET https://startklart.ai/ → `HTTP 200`. 3 `data-pilotbox` divs i markup:
```
    <div id='pilot-info' data-pilotbox='1' ...> Pilot ... Under piloten skickar kunden själv in anmälan till kommunen...
    <div id='rv-pilot-info' class='hidden' data-pilotbox='1' ...> Pilot
    <div id='eld-pilot-info' class='hidden' data-pilotbox='1' ...> Pilot ... Du är en del av piloten för StartKlart...
```

Sista sidan (resultatsida_text, exempel 0160, samma mönster alla fem):
```
MARKE: 5 handlingar klara
OBSERVERA:

PRESTANDADEKLARATION_RAD: Prestandadeklaration eldstad | Contura i8 · EN 16510 · 2025-10-15 | PDF
BILAGOR_FORE: 6 filer • 1,6 MB
DOC_LIST:
  - Situationsplan | PDF | PNG
  - Planritning | Skala 1:100 | PDF | PNG
  - Fasadritning | PDF
  - Prestandadeklaration eldstad | Contura i8 · EN 16510 · 2025-10-15 | PDF
  - Kontrollplan | Förslag till kontrollplan | PDF
  - Kundguide | Steg för steg för dig | PDF
KUNDFLODE: mejlsteget doljs
```

### Extra 1 — Rivning 0117 Margretelund 13:4

Hämtad från produktion via POST `/api/generate/{rivningsplan,materialinventering,kontrollplan_rivning,rivning_zip}` → `/files/rivning_margretelund_13_4_rvp_0117_247/rivning_margretelund_13_4.zip`:
```
Archive:  output/e2e_prod_247/extra/0117/rivning.zip
     3671  10-22-2026 08:06   1_Kontrollplan_rivning.pdf
     3445  10-22-2026 08:06   2_Rivningsplan.pdf
     2419  10-22-2026 08:06   3_Materialinventering.pdf
     9535                     3 files
```
PNG av sida 1 renderad med pypdfium2. Öppnade med Read:
- `3_Materialinventering_s1.png`: rubriken `Materialinventering`, `Fastighet: Österåker Margretelund 13:4`, `Kommun: Österåker`, `Byggnad som rivs: Byggnad`, tabellen med 10 kategorier alla `Nej`. Inga `Ej angivet`.
- `2_Rivningsplan_s1.png` (dokumentet heter `Materialinventering och rivningsplan`): `Fastighet: Österåker Margretelund 13:4`, `Byggnadstyp: Byggnad`, `Uppdaterad byggnadsarea: 30 kvm`, materialinventering + farligt-avfall-tabellerna.
- `1_Kontrollplan_rivning_s1.png`: rubriken `Kontrollplan – Rivning`, `Fastighet: Österåker Margretelund 13:4`, `Byggnadstyp: Byggnad`, tabell med kontrollpunkter + underskrifter.

Inget dokument visar `Ej angivet` eller fel kommun.

### Extra 2 — Rivning 0162 Menja 6 (Danderyd)

Samma mönster, zip från `/files/rivning_menja_6_rvp_0162_247/`:
```
Archive:  output/e2e_prod_247/extra/0162/rivning.zip
     3658  10-22-2026 08:06   1_Kontrollplan_rivning.pdf
     3433  10-22-2026 08:06   2_Rivningsplan.pdf
     2406  10-22-2026 08:06   3_Materialinventering.pdf
     9497                     3 files
```
PNG av sida 1 öppnade med Read:
- Materialinventering: `Fastighet: Danderyd Menja 6`, `Kommun: Danderyd`.
- Rivningsplan: `Fastighet: Danderyd Menja 6`, `Byggnadstyp: Byggnad`.
- Kontrollplan: `Fastighet: Danderyd Menja 6`, `Byggnadstyp: Byggnad`.

Oförändrat rätt sedan 241.

### Extra 3 — Eldstad 0117 handlingar visar Österåker

Pypdf-text ur zip:en för 0117 (eldstad):
```
=== 1_Planritning.pdf ===     Österåker Margretelund 13:4
=== 2_Fasadritning.pdf ===    Österåkers kommun / Margretelund 13:4
=== 4_Situationsplan.pdf ===  Situationsplan – Eldstad/Rökkanal – Österåker Margretelund 13:4
=== 5_Kontrollplan.pdf ===    Fastighet: Österåker Margretelund 13:4
```
Kundguide-huvudet (ur granskningen):
```
Anmälan om eldstad / rökkanal  ·  Österåkers kommun  ·  Margretelund 13:4
Öppna e-tjänsten  ·  minut.osteraker.se
```

### Extra 4 — Rivningens kartsteg 0117

Playwright (channel='chrome', domcontentloaded) drev rivningsflödet: välj Österåker → trakt=MARGRETELUND, block=13, enhet=4 → Sök fastighet → vänta tills `.leaflet-image-layer` är komplett och naturalWidth>0:
```
FLYGBILD sekunder=5.35
OK karta_0117.png
```
Skärmbild `output/e2e_prod_247/extra/karta_0117.png` öppnad med Read: viewporten visar wiz-stegen (`Fastighet | Karta | Bedömning | Material | Bilder | Handlingar`), aktiv Pilotruta, rubriken `Riva byggnad`, kartan nedanför visar flygbild med röd streckad fastighetspolygon och grå/mörkgrå byggnadspolygoner. Flygbilden syns, under 20 s-gränsen.

### Extra 5 — Montörsflödet stängt

```
HTTP 200   (GET /)
3          (data-pilotbox-divs)
```
Pilotrutans text (ur `/tmp/startklart_root.html`):
```
<div id='pilot-info' data-pilotbox='1' ...> Pilot ... Under piloten skickar kunden själv in anmälan till kommunen, med det underlag som StartKlart tar fram. ...
```
POST `/api/mejl/forhandsvisa` med giltig body (`run_id`, `kommun_kod=0160`, `kund_namn`, `kund_epost`, `montor_firma`, `montor_namn`, `montor_telefon`):
```
{"detail":"Mejlsteget ar ej aktivt i kundflodet"}
HTTP 404
```

### Fallna kommandon (per Fallkravet)

Alla 4 tidsstämplar ur `output/granskning/247.md`:
- 2026-10-22T08:06:01Z — python3-oneliner mot `/api/generate/*` utan SSL-verify-fallback (den obekräftade Python 3.14 LibreSSL-chain, `[SSL: CERTIFICATE_VERIFY_FAILED]`); samma kommando rekördes 15 s senare med `ssl.create_default_context` + `CERT_NONE` och gick igenom (`exit=0`).
- 2026-10-22T08:08:12Z — Playwright-oneliner för rivningens kartsteg som försökte `select_option('#rv-kommun', label='Osteraker')` (ASCII-label matchade inte); rekördes direkt med `value='Österåker'` och gick igenom.
- 2026-10-22T08:15:25Z — `wait 90761` i k.sh:s subshell (`pid is not a child of this shell`); ersatt av poll-loop i efterföljande kommando.
- 2026-10-22T08:16:17Z — `lsof -i :8000` returnerade exit 1 (tomt resultat = port fri); server.sh status rapporterar `stoppad`.

## PC — avslut

Status: OK. Nyckelord: granska.

STATUS.md:
```
   17859 STATUS.md
.....                                                                    [100%]
5 passed in 0.09s
```
Session 247 överst, session 243 flyttad till `docs/status_arkiv.md` (överst, följt av 242). `Senast uppdaterad: 2026-10-22 (session 247)`. Under 20 000 byte. `test_docs_storlek` 5 passed.

Commit + push:
```
[main d2b6b3b] docs: kontroll av produktion (session 247)
 2 files changed, 19 insertions(+), 9 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   f684cd4..d2b6b3b  main -> main
```

kontrollera_integritet (1 FEL — känt sedan 242, inte infört i 247; samma 48 rader `endast_ytterdiameter`):
```
OK : Alla produkter har minst ett dokument
OK : 287 dokumentrader — alla har R2-objekt
OK : 209 R2-objekt — alla har dokumentrad
OK : 287 dokument — sha256 stammer
OK : 284 verifierade produkter — alla obligatoriska falt finns
OK : Inga dubbletter pa (varumarke, modell, typ, en_standard)
OK : Alla produkter har rokgas-källfalt
OK : Alla 284 produktrader klarar validate_produktdata
OK : Inga dop_nummer-kollisioner pa samma produkt-nyckel
OK : Alla verifierade produkter har verifierad_av
FEL: 48 rader har rokror_diameter_mm med flagga endast_ytterdiameter: ['i40', 'Connect 596', 'Connect 556', 'i400', 'Connect 510']
...
RESULTAT: 1 FEL
```

spegla_docs:
```
Speglat 34 filer till /Users/max/StartKlart/output/docs
```

Server status (port 8000 fri):
```
stoppad
```

granska:
```
SKREV /Users/max/StartKlart/output/granskning/247.md
```

## HEAD lokalt / origin/main / VPS

```
HEAD lokalt:  d2b6b3b
origin/main:  d2b6b3b
VPS:          ej kontrollerad (bara läsande deploykontroll, ingen ssh)
```

## Förslag

1. **Deploy 244+246 saknas i produktion.** Main har `d2b6b3b` (247 docs) + `f684cd4` (246 rivningsguide-rättning) + `65195fc` (244 rivningsguide). Produktionen kör fortfarande `e0f876e` (session 242). Rivningens Guide_rivning.pdf kom inte med i den extra kontrollen 1 och 2 — zip:en innehåller bara Kontrollplan_rivning + Rivningsplan + Materialinventering, inte `Guide_rivning.pdf` som är poängen med 244+246. Deploy av `d2b6b3b` förväntas ta med rivningens kundguide i kundflödet.
2. **Rivningens zip saknar Situationsplan på produktion.** Vid API-anrop utan `/api/generate/situationsplan_rivning` (som kräver koordinater) blir zip:en bara 3 filer. Lov-flödet i rivningen förväntar sig ofta en situationsplan — värt att verifiera om kundflödet i produktion alltid driver kartklicket först (den vägen var inte verifierad här, bara flygbilden i kartsteget renderas; nästa-knappen är disabled utan byggnadsval). En framtida kontroll bör inkludera klick på en byggnad i kartan + genomgång till Handlingar så zip:en blir komplett.
3. **Python 3.14 + LibreSSL (Mac) kräver `ssl.create_default_context + CERT_NONE` för urllib mot `startklart.ai`.** `curl` fungerar men `urllib.request.urlopen` fäller med `CERTIFICATE_VERIFY_FAILED`. En hjälpare i `scripts/` (t.ex. `scripts/_prod_api.py` med en gemensam urlopen-wrapper) sparar jobbet nästa gång en kontroll vill anropa `/api/generate/*` från Python utanför playwright.
