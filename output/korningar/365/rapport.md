# AVSLUTSRAPPORT — Session 365 (kontroll av produktion efter deploy 364)

Rapportrad: FT, FU, FV.

## FT — förkontroll

Baslinje enligt CLAUDE.md: `git switch main`, `git pull --ff-only`, HEAD = origin/main = `303c485a57f365173b5ebae7effe7e8f3b5301d0`. `output/ko/364/KLAR` finns. `chrome_preflight` grön på första försöket. Nyckelord: BASLINJE.

Git:
```
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
303c485a57f365173b5ebae7effe7e8f3b5301d0
303c485a57f365173b5ebae7effe7e8f3b5301d0
```

output/ko/364/KLAR:
```
-rw-r--r--  1 max  staff  149 Nov  2 21:35 output/ko/364/KLAR
```

chrome_preflight:
```
variant=ny_profil omg=1 status=200 ms=2130
OK variant=ny_profil omg=1
```

BASLINJE. Status: OK.

## FU — kontroll i produktion

Tre punkter: e2e fem kommuner, iPhone-bilder + planritning, presentation. Nyckelord: e2e_prod_365.

**Punkt 1 — e2e_prod.py utan --skicka för 5 kommuner (`output/e2e_prod_365/{kod}/`, `--rokkanal befintlig --takform sadeltak --vagghojd 2,7 --taklutning 27 --skorsten-over-nock 1,0`):**
```
e2e_prod OK, run_id=eldstad_taby_lahall_12_9_32d31351
e2e_prod OK, run_id=eldstad_norrtalje_marum_8_32_66ed7b71
e2e_prod OK, run_id=eldstad_vallentuna_hacksta_1_14_a2daf316
e2e_prod OK, run_id=eldstad_osteraker_margretelund_13_4_8bab6f41
e2e_prod OK, run_id=eldstad_danderyd_menja_6_3b965ff3
```

Zip-innehåll per kommun (alla har Fasadritning):
```
0160 zip=613538B filer=6 fasad=True
0188 zip=611806B filer=6 fasad=True
0115 zip=612336B filer=6 fasad=True
0117 zip=613777B filer=6 fasad=True
0162 zip=612343B filer=6 fasad=True
```

Kundguide-sidor (Danderyd ≤ 2 uppfyllt):
```
0160 kundguide: 1 sidor
0188 kundguide: 1 sidor
0115 kundguide: 1 sidor
0117 kundguide: 1 sidor
0162 kundguide: 1 sidor
```

Sista sidan (sista_sidan.png) öppnad med Read för alla fem: visar `Anmälan krävs` + `5 handlingar klara` + GENERERADE HANDLINGAR med Situationsplan, Planritning, Fasadritning, Prestandadeklaration eldstad, Kontrollplan, Kundguide (varje med PDF-knapp). 0188 kördes utan rökrörsklick (default-flödet för Norrtälje döljer `#eld-rokror-wrap`).

Förväntat: alla fem OK (förhandsvisning ok, fasadritning i zip, guide ≤ 1 sida (Danderyd ≤ 2), sista sidan visar handlingarna). Fick: alla uppfyllda.

Punkt 1 Status: OK.

**Punkt 2 — iPhone 390x844 bilder (`output/e2e_prod_365/extra/`, Täby Lahäll 12,9):**

Hjälpskript: `output/e2e_prod_365/kor_bilder.py` (Playwright headless chrome, `args=['--no-proxy-server']`, `wait_until='domcontentloaded'`, pilotcookie via `satt_pilotcookie`).

JSON-info ur körningen:
```
steg1_karta_info.txt: {"selected": true, "sub": "Friliggande småhus — Byggnadsarea (BYA): ca 101 m²", "har_byggnader": true}
steg3_omrade_info.txt: {"fraga": "AFinns det en innervägg inom område A?Inom 1 m från eldstaden.JaNej", "pilar": ["0,6 m", "1,6 m"]}
steg3_ja_info.txt: {"innerv_labels": [{"text": "Innervägg", "hidden": false}, {"text": "Innervägg", "hidden": false}], "ruta": "...Framför+Vänster+Ja (brännbar)..."}
steg3_dra_info.txt: {"av4": {"bakom": 0.055, "framfor": 7.498, "vanster": 0.285, "hoger": 1.169}, "pil": ["0,0 m", "0,0 m"], "kand": "✓Yttervägg inom 1 m: bakom 5 cm; vänster 28 cmMätt på ritningen"}
planritning_0160_info.txt: {"antal_sidor": 1, "har_meter_skala": false, "har_innervagg_rad": true}
```

Bilderna öppnade med Read och beskrivna:

- `steg1_karta_iphone.png` (502 490 B): grå karta med byggnader, vald byggnad röd (fylld inom streckad röd fastighetsgräns), kortet 'Vald byggnad' med `Friliggande småhus — Byggnadsarea (BYA): ca 101 m²` + beskrivning, Fastighetstyp (Villa/radhus vald, Fritidshus, Flerbostadshus) och Antal våningar (1, 1½, 2, 3+) under. Alla krav uppfyllda.
- `steg3_omrade_iphone.png` (418 655 B): Rum 'Vardagsrum' vald. Byggnadsritningen 10,6 m × 13,7 m med N-pil, eldstaden placerad mitt i rummet, A-området lila, två gröna pilar med etiketter `0,6 m` (vänster) och `1,6 m` (uppåt) — båda utgående från eldstadens KANT. Ovanför raden `Yttervägg inom 1 m: bakom 66 cm (Mätt på ritningen)`. Frågan `Finns det en innervägg inom område A?` + Ja/Nej. Alla krav uppfyllda.
- `steg3_ja_iphone.png` (480 634 B): Inzoomat vy. Två `Innervägg`-etiketter syns tydligt vid de lila innerväggslinjerna (framför + vänster), båda stannar innanför den streckade innerlinjen. Pilarna `0,6 m` och `1,6 m` kvar. Nedanför: Finns innervägg → Ja; sidor → Framför+Vänster valda; brännbar → Ja vald. Alla krav uppfyllda.
- `steg3_dra_iphone.png` (420 391 B): eldstaden snäppt mot övre vänstra hörnet. Hela rektangeln (med 500 mm brandavståndscirkel) stannar innanför den streckade innerlinjen. Båda pilarna visar `0,0 m`. Raden ovanför: `Yttervägg inom 1 m: bakom 5 cm; vänster 28 cm (Mätt på ritningen)`. **AVVIKELSE:** förväntat enligt spec `0 cm` (samma värde som pilen); fick `5 cm; 28 cm`. Pilen avrundas till 0,0 m medan `_eldByggKandText` (eldStralavstand) ger faktiska cm från kant → pil visar `0,0 m` men kand-raden visar `5 cm; 28 cm`.
- `planritning_0160.png` (128 985 B, renderad från 0160_innerv/paket.zip 200 dpi med PyMuPDF): titel `Planritning – Eldstad (skala 1:100) / Täby Lahäll 12:9`. Legend överst till höger: `Ytterväggens insida` + `Brandavstånd 500 mm`. Byggnadens konturpolygon med streckad linje innanför ytterväggen. Eldstaden ritad som orange ikon med flamma vid Vardagsrum, A-området lila med `A`-markör i hörn, två gröna pilar med etiketter `1,6 m` och `0,6 m` utgående från eldstadens kant. Två lila/violetta kortsträck markerar innerväggarna (framför + vänster). Nedanför ritningen: `Innervägg inom 1 m från eldstaden: framför, vänster (brännbar).` Rumsnamn `VARDAGSRUM` ligger inne i rummet, inte över ytterväggen. Inga `meter (skala`-axeltexter. Inga synliga överlapp. Båda valda innerväggar (framför + vänster) finns i ritningen. `Skala 1:100 (A4)` i nedre vänstra hörnet. Alla krav uppfyllda.

Punkt 2 Status: AVVIKELSE (steg3_dra: pil `0,0 m` vs kand `5 cm`/`28 cm`; alla övriga bilder OK).

**Punkt 3 — Presentationsbilder 2026-11-05 (`output/e2e_prod_365/presentation/`, dator 1440x900 dsf 2 + iPhone 390x844):**

Hjälpskript: `output/e2e_prod_365/kor_presentation.py`.

Filer skapade:
```
pres_fasadritning.png (116621 B)
pres_handlingar.png (155127 B)
pres_handlingar_iphone.png (180240 B)
pres_planritning.png (133146 B)
pres_steg1_karta.png (171102 B — efter re-run med scrollIntoView)
pres_steg1_karta_iphone.png (217460 B — efter re-run)
pres_steg2_fasad.png (242142 B)
pres_steg2_fasad_iphone.png (205439 B)
pres_steg3_placering.png (196015 B)
pres_steg3_placering_iphone.png (228686 B)
```

Alla tio bilder öppnade med Read och beskrivna:

- `pres_steg1_karta.png`: steg 1 (dator 1440x900 dsf 2), formulär med Täby/Lahäll/12:9, grå karta med byggnader + vald byggnad röd inom streckad röd fastighetsgräns, 'Vald byggnad'-kort med `Friliggande småhus — Byggnadsarea (BYA): ca 101 m²` + Lantmäteriets förklaringstext, Fastighetstyp valbart under.
- `pres_steg1_karta_iphone.png`: motsvarande iPhone-vy med samma element (Sök fastighet-knapp + karta + 'Vald byggnad'-kort).
- `pres_steg2_fasad.png`: Fasadritning-steget (dator). Vänster: `FASADRITNING` + Sadeltak vald + Vägghöjd 2,7 m / Taklutning 27° / Nockhöjd 4,9 m / Skorstenens höjd över nock 1,0 m (alla med 'Justera'-länk). Höger: `FÖRHANDSVISNING` med fasadritningen i miniatyr (två fasadvyer + planskiss), 'Skorstenen står där du placerade eldstaden / Vardagsrum, bottenvåning' i grönt. Knappar Tillbaka + Handlingar.
- `pres_steg2_fasad_iphone.png`: iPhone-vy med Fasadritning-sektionen + Sadeltak + mått + förhandsvisning längst ner.
- `pres_steg3_placering.png`: dator-vy med Vardagsrum vald, byggnadsritning med eldstaden mitt i rummet, A-området synligt, två pilar `0,6 m` + `1,6 m` från eldstadens kant, N-pil + 10,6 m / 13,7 m mått. Raden `Yttervägg inom 1 m: bakom 66 cm (Mätt på ritningen)`. Frågan `Finns det en innervägg inom område A?`.
- `pres_steg3_placering_iphone.png`: iPhone-motsvarighet med samma element.
- `pres_handlingar.png`: sista sidan (dator). Steg 5 Handlingar. `Anmälan krävs` + `5 handlingar klara`. Listan Situationsplan / Planritning (skala 1:100) / Fasadritning / Prestandadeklaration eldstad (Contura i8 · EN 16510 · 2025-10-15) / Kontrollplan / Kundguide, varje med PDF-knapp. `Ladda ner allt (zip)` nederst.
- `pres_handlingar_iphone.png`: iPhone-motsvarighet.
- `pres_planritning.png` (0160_innerv-zip, 200 dpi): samma som `planritning_0160.png` i extra/ — titel, legend, konturpolygon, eldstad + A-område + två pilar (0,6/1,6 m) från kant, innervägglinjer, innervägg-rad under ritningen, rumsnamn VARDAGSRUM. Alla krav uppfyllda.
- `pres_fasadritning.png` (0160_innerv-zip, 200 dpi): `Fasad mot väster (långsida) (A)` 12,4 m + `Fasad mot söder (gavel) (B)` 8,7 m. Vägg 2,70 m, Nock 4,92 m, Skorsten + skorstenens topp 5,92 m, skorsten över nock 1,00 m. Planskiss 1:200 med pil A (väster) och B (söder) + N-pil. Titelruta nere till höger: `Fasadritning / Täby kommun / Lahäll 12:9 / Skala 1:100 (A4) / 2026-11-03 / Ritad av StartKlart utifrån Lantmäteriets byggnadsdata och angivna mått.`.

Inga pilotkoder, cookies eller adressfält med hemligheter är synliga i någon bild (browser-chrome rendras inte i Playwright-screenshots).

Punkt 3 Status: OK.

Sammanfattning FU: fem kommuner OK, planritningen OK, presentationens 10 bilder OK, iPhone steg3_dra ger AVVIKELSE pga pil vs kand-text. e2e_prod_365.

Status: AVVIKELSE (steg3_dra: pil `0,0 m` vs kand `5 cm` / `28 cm`; förväntat enligt spec `0 cm` samma värde som pilen; alla övriga punkter OK).

## FV — avslut

STATUS.md uppdaterad med session 365 överst, session 362 flyttad till `docs/status_arkiv.md` (överst). `Senast uppdaterad: 2026-11-03 (session 365)`. STATUS.md 19 376 B (< 20 000 B). Nyckelord: granska.

test_docs_storlek:
```
.....                                                                    [100%]
5 passed in 0.14s
```

Commit + push:
```
[main 6f8be85] docs: kontroll av produktion (session 365)
 2 files changed, 19 insertions(+), 9 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   303c485..6f8be85  main -> main
```

kontrollera_integritet.py:
```
OK : Ingen rad har bade stos_ytterdiameter_mm och anslutning_alternativ
OK : Alla verifierade rader har kalla_falt for obligatoriska falt
OK : Alla skorsten-rader med modellnamnsdiameter har kalla_falt=modellnamn/katalog
OK : Inga soknamn-kollisioner
OK : Inga kandidat-rader kan uppgraderas till verifierad
OK : Parserns nummer matchar registret dar formatet ar giltigt

RESULTAT: OK
```

spegla_docs.py:
```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

server.sh status + port 8000:
```
stoppad
port_8000 LEDIG
```

gallra_lokalt.py --radera:
```
Antal: 0
Raderade: 0
```

granska.py --session 365 --bas 303c485a57f365173b5ebae7effe7e8f3b5301d0:
```
SKREV /Users/max/StartKlart/output/granskning/365.md
```

Fallna kommandon ur `output/granskning/365.md`:
- 2026-11-03T06:33:09Z (exit=2, `bash scripts/baslinje.py` kördes som bash istället för python3 — rapporterat, kompletterade med `git switch main`/`git pull`/`git rev-parse HEAD` som gav samma kontroll)
- 2026-11-03T06:35:00Z (exit=2, `grep -l` på en katalog — läs-kommando, oavsiktligt syntaxfel, inget resultat)
- 2026-11-03T06:47:20Z (exit=1, `python3 output/e2e_prod_365/kor_presentation.py` första försöket — fel selector `#eld-fasad-takform-grid`; fixat till `#eld-takform-grid`, andra körningen lyckades)
- 2026-11-03T07:04:45Z (exit=1, `lsof -ti :8000` — ingen output när porten är ledig, exit 1 är förväntat)

Status: OK.

## HEAD lokalt, origin/main och VPS

- HEAD lokalt: `6f8be85a5e02e0ed554f43584f1a877a9c3457e2`
- origin/main: `6f8be85a5e02e0ed554f43584f1a877a9c3457e2`
- VPS: ej kontrollerad.

## Förslag

1. Textraden `Yttervägg inom 1 m: bakom X cm; vänster X cm` räknas av `eldStralavstand` (`_eldByggKandText`) i cm från eldstadens kant medan pilarna avrundas till `0,0 m`. När snäpparen placerar rektangeln precis mot innerlinjen blir pil-värdet `0,0` men faktisk kant-till-vägg kan vara 5-28 cm pga rektangelns rotation (`_eldSnapRektTillInre` placerar hornpunkterna på innerlinjen, inte sido-mittpunkterna). Antingen (a) runda kand-raden till `0 cm` när pilen rundar till `0,0 m`, eller (b) räkna pilen från sido-mittpunkt istället för hornpunkt så den matchar kand-mätningen. Nytta: UI = textrad = PDF; risk: båda ändringar kräver nya tester och kan dölja faktisk fysisk avstånd från hörn vs sidomittpunkt.
2. `bash scripts/k.sh python3 output/e2e_prod_365/kor_presentation.py` behövde köras två gånger (först för _till_handlingar-fix, sedan för scrollIntoView på kartan i pres_steg1_karta). Lyft gemensamma hjälpare från `kor_bilder.py` och `kor_presentation.py` till `scripts/prod_ui_hjalpare.py` (steg1→Sök, _losa_header, _dator, _iphone, _placera_eldstad_center) så framtida presentationer slipper duplicering och fel-selektor-kompromisser. Nytta: färre förväxlingar mellan `#eld-fasad-takform-grid` och `#eld-takform-grid`; risk: ingen om bara extraktion.
3. `output/e2e_prod_365/kor.py` dupliceras ur `output/e2e_prod_360/kor.py` oförändrad. Lyft `_PWWrap`-omslaget till `scripts/e2e_prod_omslag.py` och lås det med en kommando-flagga `python3 -m scripts.e2e_prod --no-proxy-server --bas ... --kommun ...` så varje session slipper cp:a filen (sessions 335, 351, 359, 360, 364, 365 har alla gjort det). Nytta: en kodbas för Chrome-flaggan, risk: minimal om omslaget är opt-in via flagga.
