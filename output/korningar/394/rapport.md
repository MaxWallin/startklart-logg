# AVSLUTSRAPPORT session 394

## JM

Baslinje + Chrome preflight.

```
natt/2026-11-04
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
a714b3f40a422e3a49983e40ec79edd8bdac50cb
a714b3f40a422e3a49983e40ec79edd8bdac50cb
output/ko/390/KLAR
BASLINJE OK
```

HEAD = origin/main = `a714b3f40a422e3a49983e40ec79edd8bdac50cb`. `output/ko/390/KLAR` finns. `baslinje.py --head a714b3f40a422e3a49983e40ec79edd8bdac50cb` → `BASLINJE OK`.

Chrome preflight (ett enda försök):

```
variant=ny_profil omg=1 status=200 ms=13345
OK variant=ny_profil omg=1
```

BASLINJE. Status: OK.

## JN

### Punkt 1 — e2e_prod.py fem kommuner

Kördes via `output/e2e_prod_394/kor.py` (omslag runt `scripts/e2e_prod.py` som dels patchar `chromium.launch` till att alltid skicka `--no-proxy-server`, dels patchar `page.goto` till `wait_until='domcontentloaded'` + 60 s timeout). TLS-verifiering orörd. Första två försöken mot 0160 föll med `Page.goto` 30 s-timeout på default `wait_until='load'`; efter patchen gick alla fem igenom.

```
API_FEL: 401 GET https://startklart.ai/api/mejl/status
API_FEL_BODY: {"pilot":"kod_kravs"}
e2e_prod OK, run_id=eldstad_taby_lahall_12_9_8a08d6c2

API_FEL: 401 GET https://startklart.ai/api/mejl/status
API_FEL_BODY: {"pilot":"kod_kravs"}
e2e_prod OK, run_id=eldstad_norrtalje_marum_8_32_d12b7e53

API_FEL: 401 GET https://startklart.ai/api/mejl/status
API_FEL_BODY: {"pilot":"kod_kravs"}
e2e_prod OK, run_id=eldstad_vallentuna_hacksta_1_14_391ce7ce

API_FEL: 401 GET https://startklart.ai/api/mejl/status
API_FEL_BODY: {"pilot":"kod_kravs"}
e2e_prod OK, run_id=eldstad_osteraker_margretelund_13_4_0cdf2bc1

API_FEL: 401 GET https://startklart.ai/api/mejl/status
API_FEL_BODY: {"pilot":"kod_kravs"}
e2e_prod OK, run_id=eldstad_danderyd_menja_6_3e0b8ca3
```

API_FEL 401 `/api/mejl/status` är väntat i KUNDFLODE-läget (mejl-routet är inaktivt → 401 från pilot-kontrollen).

Zip-innehåll per kommun (alla fem har `Fasadritning` i zip):

```
=== 0160 ===
kundguide.pdf
1_Situationsplan.pdf
2_Planritning.pdf
3_Fasadritning.pdf
4_Prestandadeklaration_eldstad.pdf
5_Kontrollplan.pdf
=== 0188 ===
kundguide.pdf
1_Situationsplan.pdf
2_Planritning.pdf
3_Fasadritning.pdf
4_Prestandadeklaration_eldstad.pdf
5_Kontrollplan.pdf
=== 0115 ===
kundguide.pdf
1_Fasadritning.pdf
2_Planritning.pdf
3_Situationsplan.pdf
4_Prestandadeklaration_eldstad.pdf
5_Kontrollplan.pdf
=== 0117 ===
kundguide.pdf
1_Planritning.pdf
2_Fasadritning.pdf
3_Prestandadeklaration_eldstad.pdf
4_Situationsplan.pdf
5_Kontrollplan.pdf
=== 0162 ===
kundguide.pdf
1_Planritning.pdf
2_Fasadritning.pdf
3_Kontrollplan.pdf
4_Prestandadeklaration_eldstad.pdf
5_Situationsplan.pdf
```

Kundguide-sidor per kommun (alla 1 sida, inkl. 0162 Danderyd ≤ 2):

```
0160 guide_pages: 1
0188 guide_pages: 1
0115 guide_pages: 1
0117 guide_pages: 1
0162 guide_pages: 1
```

Forhandsvisning + sista sidan:

```
=== 0160 ===
forhandsvisning: ok
MARKE: 5 handlingar klara
  - Fasadritning | PDF
=== 0188 ===
forhandsvisning: ok
MARKE: 5 handlingar klara
  - Fasadritning | PDF
=== 0115 ===
forhandsvisning: ok
MARKE: 5 handlingar klara
  - Fasadritning | PDF
=== 0117 ===
forhandsvisning: ok
MARKE: 5 handlingar klara
  - Fasadritning | PDF
=== 0162 ===
forhandsvisning: ok
MARKE: 5 handlingar klara
  - Fasadritning | PDF
```

Alla fem: `forhandsvisning: ok`, fasadritning i zip, kundguide 1 sida, sista sidan visar handlingarna (5 handlingar klara). 0188 kördes med `--rokkanal invandig` (default) — inget rökrörsklick. Skriptet följer fem steg (Fasad före Handlingar) enligt `eldFasadStegNext()`-flödet i e2e_prod.py.

### Punkt 2 — UI-bilder (Täby LAHÄLL 12:9)

Alla bilder i `output/e2e_prod_394/extra/` (Chrome `channel='chrome'`, `args=['--no-proxy-server']`, `wait_until='domcontentloaded'`). Varje bild har lästs med Read.

**`steg1_dator_1440.png`** (1440x900 dsf 2): Toppen av sidan — StartKlart-logga + Tillbaka + Pilot-info + rubriken `Eldstad / rökkanal` + stegmätaren. Stegmätaren visar fem numrerade cirklar: `1 Fastighet` (fylld, aktiv), `2 Uppgifter`, `3 Planritning`, `4 Fasad`, `5 Handlingar`. Nedanför: sektionen `FASTIGHETSBETECKNING` med fälten Kommun (Täby vald), Trakt, Nummer, Sök fastighet-knapp. Stegmätaren har alltså exakt fem steg, det stämmer med spec.

**`steg2_iphone.png`** (390x844 dsf 3, full_page=True): Top → Tillbaka, Pilot-ruta, rubrik `Eldstad / rökkanal`, stegmätare `Fastighet · Uppgifter (aktiv) · Planritning · Fasad · Handlingar`, sektion `ÅTGÄRD · Vad vill du göra` (Nyinstallation av eldstad vald), sektion `ELDSTAD · VARUMÄRKE` med tre kort `Contura` (vald/blå), `Jøtul`, `Annan tillverkare` — **Schiedel saknas** ✓; `MODELL: 510 Style` vald; faktarutan under modellen visar `510 Style · Nominell effekt 5 kW · Verkningsgrad 80 % · Rökgastemperatur 359 °C · Rökrörsdiameter 150 mm (tillverkarens uppgift) · Vikt 105 kg (tillverkarens uppgift) · Provad enligt EN 16510-2-1:2022 · Prestandadeklaration C510-CPR-251015 · Uppgifterna kommer ur tillverkarens prestandadeklaration.`; sektionerna Konstruktion / Hur förbränningsluft tillförs / Rökkanal (Befintlig skorsten vald) / Entreprenör. Ingen separat `Fastighet`-sektion i steg 2 ✓. Enligt `steg2_iphone_info.txt`: `rokror_wrap_display=none` → ingen rökrörssektion ✓.

**`steg2_i51_iphone.png`** (390x844 dsf 3, full_page=True): Samma uppställning, men `MODELL: i51` vald. Faktarutan: `i51 · Nominell effekt 8 kW · Verkningsgrad 80 % · Rökgastemperatur 334 °C · Rökrörsdiameter 150 mm (tillverkarens uppgift) · Provad enligt EN 16510-2-1:2022 · Prestandadeklaration Ci51-CPR-251015 · Uppgifterna kommer ur tillverkarens prestandadeklaration.`; `rokror_wrap_display=none` → rökrörssektionen är fortfarande dold. **Förväntat (spec): `uppgift saknas` + rökrörsfältet synligt. Fick: `150 mm (tillverkarens uppgift)` + rökrörsfältet dolt.** Förklaring: session 392 skrev `rokror_diameter_mm=150` med källan `Contura 2026-11-04 (stos enligt anvisning)` för 37 av 48 G1-Contura (session 391 kartlade i51 som en av G1 150 mm via NO-anvisningens `Tilkoblingsstussens diameter Ø 150 mm utv.`). Produktion har alltså efter deploy 390 + skrivning 392 fått data som avviker från spec.

**`steg3_dator_1440.png`** (1440x900 dsf 2): Toppen av steg 3 — sektion `RUM` med Vardagsrum (vald), Kök, Sovrum, Hall, Annat; sektion `MARKERA PLACERING` med byggnadsritningen (inzoomad, visar byggnadens övre vänstra hörn och huvuddel), eldstaden mitt i rummet (orange fyrkant med vit flamma), röd streckad cirkel runt eldstaden (brandavstånd 500 mm radie), orange triangel som pekar åt öster (luckans riktning), två gröna pilar med etiketter **vid pilarna**: `1,6 m` (längre pil mot ytterväggen uppe) och `0,6 m` (kortare pil mot ytterväggen vänster). Scalebar `1 m` i nedre vänstra hörnet. Zooma ut-knapp, `Vrid 90°  Luckan pekar öster`, och grönruta `✓ Yttervägg inom 1 m: bakom 65 cm · Mätt på ritningen`. **INGEN bokstav A** syns i bilden ✓. Mätning (ur `steg3_dator_info.txt`): `diff = [0.008, 0.0]` CSS px mellan eldstadens mitt (`eld_css`) och flammans mitt (`fl_css`) → flamman ligger exakt PÅ eldstaden (≤ 2 px ✓). **Pixlar per meter:** `eldPxPerMeter` är inte exponerad i JS (`px_per_meter: null`); scalebaren är ca 100 CSS-px bred för `1 m` vid dsf 2 (ca 200 bitmap-px per meter), men värdet lästes inte programmatiskt. Frågan `Finns det en innervägg inom det markerade området?` syns inte i detta viewport-utsnitt (ligger under scrollpositionen i bilden, men `innerv`-labels noll).

**`steg3_innervagg_dator_1440.png`**: Samma uppställning som ovan, men efter klick på `Ja + Framför + Vänster + Brännbar=Ja`. Innervägg-området markeras som en lila/purple rektangel runt eldstaden; två lila `Innervägg`-pill-etiketter sitter intill innerväggsmarkeringarna (en uppe, en höger). Två gröna pilar `< 1 m` med etiketterna **vid pilarna**: övre pilen pekar uppåt mot övre Innervägg-pillen (etiketten `< 1 m` ligger strax till höger om pilen under Innervägg-pillen); högra pilen pekar åt höger mot höger Innervägg-pillen (etiketten `< 1 m` ligger strax under spetsen av pilen). Eldstaden, brandavstånd-cirkel och Vrid-knapp som förut. Grönruta `Yttervägg inom 1 m: bakom 65 cm` ligger kvar.

**`steg3_horn_iphone.png`** (390x844 dsf 3): Stegmätaren syns i toppen. Eldstaden är dragen till övre vänstra innerhörnet; triangeln pekar söder. Två `0,0 m`-pilar syns (en ovanför eldstaden och en till höger). Grönruta: `✓ Yttervägg inom 1 m: bakom 5 cm; höger 4 cm · Mätt på ritningen`. **Förväntat (spec): `0 cm`. Fick: `bakom 5 cm; höger 4 cm`.** Pilarna visar 0,0 m (korrekt) men grönrutan visar inte exakt 0 cm — JS-snap landar på 5 resp. 4 cm vid hörnet.

**`plan_horn.png`** (Planritning för horn-flödet, ur `plan_horn.zip` genererad genom UI-flödet på iPhone, 200 dpi via PyMuPDF): Titel `Planritning – Eldstad (skala 1:100)`, underrubrik `Täby Lahäll 12:9`. Legend upp till höger: `Ytterväggens insida` (streckad), `Brandavstånd 500 mm` (röd streckad). Huset ritat med svart heldragen ytterväggslinje, streckad inre linje (ytterväggens insida). Eldstaden ligger i övre vänstra innerhörnet (orange fyrkant med flamma och triangel som pekar neråt), omgiven av röd streckad brandavstånds-cirkel. Två `0,0 m`-etiketter nära eldstaden: en strax till höger om eldstaden (**innanför** huset) och en strax nedanför (den vänstra ligger sticker ut strax **utanför** ytterväggens svarta linje — en avvikelse mot spec `rumsnamn och etiketter helt inom huset`). Rumsnamnet `VARDAGSRUM` är stort och ligger innanför huset. Längst ner: `Ingen innervägg inom 1 m från eldstaden.`. Nere i vänstra kanten: `Skala 1:100 (A4)`. **INGEN bokstav A** syns.

**`plan_fv.png`** (Planritning för Ja+Framför+Vänster, ur `plan_fv.zip` genererad genom UI-flödet på datorn, 200 dpi): Samma titel + legend. Eldstaden ligger ungefär mitt i rummet (orange fyrkant med flamma, triangel pekar neråt), omgiven av röd streckad brandavstånds-cirkel. En **lila kvadrat** runt eldstaden markerar innervägg-området. Två gröna pilar `< 1 m` med etiketterna vid pilarna — en uppåt och en åt höger — pekar mot lila `Innervägg`-ränder (bakom och till höger). Rumsnamnet `VARDAGSRUM` innanför huset. Längst ner: `Innervägg inom 1 m från eldstaden: framför, vänster (brännbar).`. Alla etiketter och rumsnamnet ligger helt innanför huset ✓. **INGEN bokstav A.**

**`situationsplan.png`** (ur 0160 `paket.zip`, filen `1_Situationsplan.pdf`, 200 dpi): Titel `Situationsplan – Eldstad/Rökkanal – Täby Lahäll 12:9`. Legend uppe till höger: `Fastighetsgräns` (röd), `Byggnad med eldstad` (orange), `Eldstadens läge` (röd prick). Röd fastighetsgräns (polygon) runt den aktuella fastigheten. Orange huskontur (med utsvängda kanter) inom fastigheten med `ELDSTAD`-etikett ovanför huset och en röd prick för eldstadens läge i mitten av huset. Grå grannhus runtomkring. Nere i vänstra kanten: `Skala 1:500 (A4)`. **INGA röda trianglar** ✓.

Leaflet laddades (ingen unpkg.com-varning i browser-loggen; ingen `AVVIKELSE`-anledning där).

e2e_prod_394. Status: AVVIKELSE (tre kosmetiska/datadrift-avvikelser: (a) i51 visar nu `150 mm (tillverkarens uppgift)` och rökrörssektionen är dold, medan specen väntade `uppgift saknas` + synlig rökrörssektion — orsak: session 392 skrev i51 150 mm; (b) horn-flödets grönruta visar `bakom 5 cm; höger 4 cm` istället för exakt `0 cm`; (c) plan_horn:s vänstra `0,0 m`-etikett hamnar strax utanför ytterväggen. Alla övriga punkter enligt spec).

## JO

STATUS.md: ny sektion `## Session 394 (2026-11-04) — Kontroll av produktion efter deploy 390` överst med JM/JN/JO. Session 390 flyttad till `docs/status_arkiv.md` (överst). `Senast uppdaterad: 2026-11-04 (session 394)`. STATUS.md 17458 B (< 20 000). `test_docs_storlek`:

```
.....                                                                    [100%]
5 passed in 0.11s
```

Commit + push main:

```
[main 95cd173] docs: kontroll av produktion (session 394)
 2 files changed, 19 insertions(+), 11 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   a714b3f..95cd173  main -> main
```

Integritet:

```
RESULTAT: OK
```

spegla_docs:

```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

Server:

```
stoppad
port 8000 fri
```

granska:

```
SKREV /Users/max/StartKlart/output/granskning/394.md
```

granska. Status: OK.

## Fallna kommandon (ur output/granskning/394.md ## FALLNA KOMMANDON)

- 2026-11-04T15:54:31Z `ls tests/test_svit_sh.py tests/test_server_sh.py` — exit 1, `test_svit_sh.py` finns inte (test_server_sh.py finns). Felskrivet listkommando, utan effekt.
- 2026-11-04T16:12:09Z `cat output/e2e_prod_374/0160/forhandsvisning.json` — exit 1, filen finns inte i 374-utmappen (sökte för referens).
- 2026-11-04T16:12:27Z `cat output/e2e_prod_374/presentation/kor_presentation.py` — exit 1, 374 hade inget `kor_presentation.py`. Utan effekt.
- 2026-11-04T16:12:55Z `python3 output/e2e_prod_394/kor.py --bas https://startklart.ai --kommun 0160 ... befintlig --innervagg-ja framfor,vanster ...` — `Page.goto: Timeout 30000ms` på default `wait_until='load'`. Patchades sedan till `wait_until='domcontentloaded'` + 60 s timeout i `kor.py`.
- 2026-11-04T16:14:09Z — samma kommando, samma fel, före patchen.
- 2026-11-04T16:26:31Z `python3 output/e2e_prod_394/kor_bilder.py horn` — `TypeError: Cannot read properties of null (reading 'x')` i `_eldZoomVid(eldPlacement.x, ...)` — en engångsrace när `_dra_till_horn` ännu inte satt `eldPlacement`. Andra försöket gick igenom.

## HEAD

- Lokalt: `95cd173f5c2d822866502123c5d17df8670f2b5c`
- origin/main: `95cd173f5c2d822866502123c5d17df8670f2b5c`
- VPS: ej kontrollerad.

## Förslag

- Patch av `wait_until` i `scripts/e2e_prod.py` själv (eller via ett opt-in `--wait-until domcontentloaded`-argument). Nu måste varje omslag (`output/e2e_prod_*/kor.py`) upprepa monkey-patchen för att undvika 30 s `load`-timeout mot startklart.ai (startsidan triggar polling som aldrig blir `load`-klar snabbt).
- `_dra_till_horn` kan vänta med `wait_for_function` på `window.eldPlacement != null` innan den återlämnar kontroll; så slipper nästa `_eldZoomVid`-anrop den observerade race-conditionen vid iPhone-viewporten.
- Specen för kontrollsessioner bör uttryckligen nämna att i51 nu har `rokror_diameter_mm=150` efter session 392 — annars kommer fram­tida sessioner att rapportera samma AVVIKELSE av spec-text som är föråldrad.
