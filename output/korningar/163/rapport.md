# AVSLUTSRAPPORT — Session 163

Varning i steg 3 nar eldstaden star nara ytterväggen (gul ruta, KUNDFLODE=1).
Ingen deploy. Loggkrav: ja. Nyckelordskrav: ja. Granskningskrav: ja.

## BV — baslinje och kartlaggning
Status: OK

Baslinje:
```
BASLINJE OK
```

Spec-storlek:
```
    3854 /Users/max/StartKlart/output/spec/163_varning_yttervagg.md
```

Steg 3 ritar byggnaden och eldstaden: canvas `#eld-canvas` i
`static/index.html:866`; `eldLocalCoords` sätts i
`static/js/eldstad.js:503` ur `bldg.coords_sweref`; placeringen sparas
som `eldPlacement = {x, y}` i click-handlern pa
`static/js/eldstad.js:426`. Backend tar emot `placement_x/y` i
`startklart/routes/eldstad.py` och mappar till SWEREF via
`target_poly.bounds`.

SELECT: nycklar i `specs jsonb` for verifierade eldstäder (270 rader):
```
('rokgas_temp_stos_c', 270)
('verkningsgrad', 270)
('effekt_kw', 270)
('en_standarder', 270)
('varumarke', 270)
('kalla_falt', 270)
('rokgas_temp_c', 270)
('dop_nummer', 269)
('benamning', 265)
('vikt_kg', 197)
('flaggor', 178)
('rokgas_temp_nominell_c', 160)
('stos_ytterdiameter_mm', 130)
('manuella_andringar', 108)
('modell_kalla', 100)
('modell_dop_original', 100)
('modell_pdf', 88)
('vikt_kg_kalla', 68)
('en_standarder_stod', 12)
('anslutning_alternativ', 6)
('serie', 5)
('soknamn', 2)
('dold', 1)
```
Inga nycklar for avstand till brännbart material: `avstand_bak_brannbart_cm`
och `avstand_sida_brannbart_cm` finns i 0 produkter. DoP-parsern
(`startklart/dop/parser.py`) extraherar inte sådana värden; inte heller
anvisningsparsern (`startklart/dop/anvisning.py`).

Contura i8 i registret (produkt_id `54a0db16-be2f-4c88-b88f-0d122c5ded0d`,
DoP `Ci8-CPR-251015`, EN 16510-2-2:2022, specs: `effekt_kw=7.0`,
`verkningsgrad=0.77`, `rokgas_temp_c=389`, `vikt_kg=100.0`,
`stos_ytterdiameter_mm=150`). Inga avstandsvärden i registret för i8.

## BW — avstandsberakning
Status: OK

Vald: Python i `startklart/rules/avstand_yttervagg.py`. Motivering:
logiken ska enhetstestas i pytest; samma matte porteras till JS
(`_eldValjYcm`, `_eldAvrunda5`, `_eldUppdateraNaraVagg` i
`static/js/eldstad.js`) för live canvas-uppdatering. Serveranrop vore
för långsamma. JS använder redan befintliga `eldNearestWall` som har
samma seg-dist-matte.

Funktioner: `kortaste_avstand_m(polygon, placement)` — meter;
`valj_y_cm(bak_cm, sida_cm, riktning=None)` — bak/sida vid känd
riktning, annars max(bak, sida), None om båda saknas; `avrunda_5(cm)`
närmaste 5; `varning_nara_yttervagg(...)` returnerar `{x_cm, y_cm,
nara}` eller None.

`tests/test_avstand_yttervagg.py` (8 tester, täcker nära bak/sida med
riktning, langt ifran, saknas, hörn okänd riktning, valj_y_cm fallback,
avrunda_5, tom polygon):
```
tests/test_avstand_yttervagg.py::test_nara_bakvagg_med_riktning PASSED   [ 12%]
tests/test_avstand_yttervagg.py::test_nara_sidovagg_med_riktning PASSED  [ 25%]
tests/test_avstand_yttervagg.py::test_langt_ifran_alla_vaggar PASSED     [ 37%]
tests/test_avstand_yttervagg.py::test_saknar_vardena_ger_none PASSED     [ 50%]
tests/test_avstand_yttervagg.py::test_hornfall_okand_riktning_tar_max PASSED [ 62%]
tests/test_avstand_yttervagg.py::test_valj_y_cm_fallback_och_riktning PASSED [ 75%]
tests/test_avstand_yttervagg.py::test_avrunda_5_naraste PASSED           [ 87%]
tests/test_avstand_yttervagg.py::test_kortaste_avstand_tom_polygon PASSED [100%]

============================== 8 passed in 0.12s ===============================
```

## BX — gul ruta i steg 3
Status: OK

Nytt `<div id='eld-nara-vagg' class='warn-box hidden'>` i
`static/index.html:870` under canvas-hinten i `#eldp3`. JS
`_eldUppdateraNaraVagg()` i `static/js/eldstad.js:518-547` läser Y ur
`ELD_MODELLER[idx]`, räknar X via `eldNearestWall(eldPlacement.x,
eldPlacement.y).dist * 100`, visar rutan när `_KUNDFLODE && mod &&
y_cm != null && x_cm < y_cm`.

Exakt text (med X och Y insatta): 'Eldstaden står X cm från
ytterväggen. Är väggen av brännbart material kräver tillverkaren minst
Y cm.' — texten är hårdkodad bara i `_eldUppdateraNaraVagg`.

Rutan uppdateras direkt vid canvas-klick, återställs vid
`eldInitCanvas` och vid modellbyte (`eldModChange`).
`startklart/routes/produkter.py:65-66` exponerar
`avstand_bak_brannbart_cm` och `avstand_sida_brannbart_cm`.

Skärmbilder via `scripts/snapshot_163.py` (0160 LAHALL 12:9 med testdata
`bak=50, sida=15` injicerade i `ELD_MODELLER` eftersom Contura i8
saknar värden i registret):
```
steg3_nara.png: /Users/max/StartKlart/output/e2e_163/steg3_nara.png
steg3_langt.png: /Users/max/StartKlart/output/e2e_163/steg3_langt.png
```
`output/e2e_163/steg3_nara.png` (öppnad med Read): placering (5.0, 0.3)
syns som eldstadssymbolen vid underkant av 10x8 m-byggnaden,
rum-kort `Vardagsrum` högst upp, canvas 1 m-skala nere till vänster,
norrpil uppe till höger. Under hinten "Klicka inuti byggnaden..."
ligger den gula warn-box med texten: "Eldstaden står 30 cm från
ytterväggen. Är väggen av brännbart material kräver tillverkaren minst
50 cm." Knapparna Tillbaka och Generera handlingar nedanför.

`output/e2e_163/steg3_langt.png` (öppnad med Read): placering (5.0,
4.0) i mitten av byggnaden, blå streckad linje visar närmaste vägg
4,00 m. Ingen warn-box. Tillbaka/Generera handlingar synliga.

## BY — tester i webblasaren
Status: OK

`tests/test_steg3_nara_yttervagg.py` (4 Playwright-tester, Chrome
headless): `test_nara_vagg_visar_ruta` (KUNDFLODE=true, bak=50, sida=15,
placement (5.0, 0.3)) → box synlig, text har 30 cm och 50 cm;
`test_langt_ifran_gommer_ruta` (placement (5.0, 4.0)) → box dold;
`test_kundflode_0_ingen_ruta` (KUNDFLODE=false) → box dold;
`test_saknar_varden_ingen_ruta` (bak=None, sida=None) → box dold.

```
tests/test_steg3_nara_yttervagg.py::test_nara_vagg_visar_ruta PASSED     [ 25%]
tests/test_steg3_nara_yttervagg.py::test_langt_ifran_gommer_ruta PASSED  [ 50%]
tests/test_steg3_nara_yttervagg.py::test_kundflode_0_ingen_ruta PASSED   [ 75%]
tests/test_steg3_nara_yttervagg.py::test_saknar_varden_ingen_ruta PASSED [100%]

============================== 4 passed in 53.04s ==============================
```

Commits:
```
83df0e2 docs: uppdatera CLAUDE.md och STATUS.md
a6ae608 feat(session163): varning nara yttervagg i steg 3
```

## BZ — svit och avslut
Status: OK

Hela sviten mot standardserver (lokal server, utan KUNDFLODE):
```
2193 passed, 1 skipped, 54 warnings in 841.46s (0:14:01)
```
Fore session 163: `2181 passed, 1 skipped`. Nu: `2193 passed, 1
skipped` (+12 nya tester: 8 enhetstester + 4 Playwright).

Pilotklart:
```
Totalt: 5/5 PASS
```
Personnummer:
```
Inga personnummer hittade.
```
Integritet:
```
RESULTAT: OK
```
Docs-spegling:
```
Speglat 29 filer till /Users/max/StartKlart/output/docs
```
Server stoppad:
```
stoppad
```
Port 8000 ledig:
```
port 8000 ledig
```
Granska:
```
SKREV /Users/max/StartKlart/output/granskning/163.md
```

Fallna kommandon (ur granska 163):
- `2026-10-16T08:49:37Z` exit=2 — `bash scripts/baslinje.py` (fel: körde
  utan `python3` först; omkört med `python3` → BASLINJE OK).
- `2026-10-16T08:50:14Z` exit=1 — `ls startklart/db` (katalogen finns
  inte; produktregistret ligger i Neon via `startklart/db.py`).
- `2026-10-16T09:18:26Z` exit=1 — `test -f /tmp/this_file_doesnt_exist`
  (medveten paus mellan kommandon medan bakgrundsintegritetstestet
  skrev klart).
- `2026-10-16T09:18:52Z` exit=1 — `lsof -i :8000` (ingen match → exit
  1, bekraftar att porten ar fri efter server.sh stop).

Inga fallna produktionskommandon. Inga `--apply`. Inga mejl skickade.

## Forslag
1. Lägg till `avstand_bak_brannbart_cm` och `avstand_sida_brannbart_cm`
   i produktregistret för Contura i8 och övriga pilotmodeller. Nytta:
   varningen slar till pa riktiga placeringar; risk: måste parsas ur
   installationsanvisningen manuellt (anvisning.py extraherar inte
   dessa idag).
2. Lagg till en orienteringskontroll (riktning='bak'/'sida') i steg 3,
   t.ex. "Vilken sida av eldstaden ligger närmast ytterväggen?". Idag
   används alltid `max(bak, sida)` som konservativ fallback. Nytta:
   mer korrekt varning; risk: fler frågor i kundflödet.
3. Enhetstest för `scripts/granska.py`-rapportens fallna kommandon:
   bevis att `logs/STOPP` inte skrivs vid harmlösa exit-1 (lsof utan
   match, test -f pa saknad fil). Nytta: hooken rapporterar vad som
   är verkligt problem; risk: inga.

## Versioner
HEAD lokalt: `83df0e2`
origin/main: `83df0e2`
VPS kod (git): `c093b3f` (session 162 git pull); container kör
  `34fadd5` enligt CLAUDE.md (session 162 deploy, oförändrad i session
  163 — ingen deploy).
