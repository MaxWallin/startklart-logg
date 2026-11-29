# AVSLUTSRAPPORT — Session 367 (Raden mats som pilen)

Rapportrad: FY, FZ, GA.

## FY — SAMMA

Nyckelord: SAMMA.

JS `eldFyraAvstand` räknar nu avståndet per sida (bakom/framfor/vanster/hoger) med rekt-till-segment pa det vaggsegment som strålen från sidomittpunkten träffar. Ny hjälpare `_eldStralensSegment(ox, oy, dx, dy)` hittar segmentet; `_eldRektTillSegment(corners, ...)` ger kortaste avståndet från eldstadens rektangel. `_eldByggKandText` använder `_eldKandCmText` (floor till hel cm). Python motsvarande: nya `_stralens_segment`, `fyra_avstand_rekt_m`, `kand_text_cm`, `kand_rad_m` i `startklart/rules/placering_zoner.py`. `tre_avstand_m`/`stralavstand_m`/`pil_text_m` oförändrade (bakåtkompat).

Sanity-körning (Lahall rect 10.6 x 13.7, hornsnäppad placering, pilen (`tva_narmasta_m` + `pil_text_m`) och raden (`fyra_avstand_rekt_m` + `kand_rad_m`)):

```
klampad cx=0.5500 cy=13.1000 klampad=True
  av4= {'bakom': 0.0, 'framfor': 9.5, 'hoger': 12.5, 'vanster': 0.0}
  rad= ['bakom 0 cm', 'vänster 0 cm']
  pil= [(0.0, '0,0 m'), (0.0, '0,0 m')]
```

Vast 0,665 m rect (cx = 0.3 + 0.665 + 0.25, cy = 6.85, rg = 180):

```
vast 0.665m rg=180
  av4= {'bakom': 0.665, 'framfor': 8.835, 'hoger': 6.25, 'vanster': 6.25}
  rad= ['bakom 66 cm']
  pil= [(0.665, '0,6 m'), (6.25, '6,2 m')]
```

Vrid 90 (rg=90, hoger-sidan mot vastvaggen):

```
vrid 90 vast rg=90
  av4= {'bakom': 6.3, 'framfor': 6.3, 'hoger': 0.61, 'vanster': 8.79}
  rad= ['höger 61 cm']
  pil= [(0.61, '0,6 m'), (6.3, '6,3 m')]
```

Omrade A (`_eldBufferHorn` i JS, `_rita_omrade_runt_eldstad` i Python) ar rektangel + 1 m och var redan rect-till-segment; oförändrad. `_eldFragaVisas` (ingen fraga nar alla fyra sidor ar yttervagg inom 1 m), `_eldByggInnervRuta` (dolda hall) och `_eldRitaInnervaggarUrSvar` (innerväggsmarkör döljs vid yttervagg ≤ 1 m) läser nya `av4` ur `eldFyraAvstand`. SAMMA.

Status: OK.

## FZ — BILDER

Nyckelord: BILDER.

Nya `tests/test_rad_som_pil_367.py` (12 tester: 5 server + 7 Playwright). Berörda tester mot lokal server, `-q -rs`:

Första sviten (fem tillåtna + grundtester):
```
86 passed, 6 warnings in 365.60s (0:06:05)
```

Mobil/iPhone-tester:
```
9 passed in 117.21s (0:01:57)
```

Nya 367-testerna:
```
12 passed in 115.51s (0:01:55)
```

Full lista (`test_rad_som_pil_367.py`, fem tillåtna, `test_ingen_fraga_vid_yttervagg_332.py`, `test_ingen_fraga_vid_yttervagg_ui_332.py`, `test_innervagg_356.py`, `test_innervagg_server_356.py`, `test_mobilzoom_331.py`, `test_iphone_steg3_329.py`, `test_frontend_kontrakt.py`, `test_docs_storlek.py`):

```
107 passed, 6 warnings in 597.17s (0:09:57)
```

0 failed, 0 nya skip. Hela sviten kördes inte (per spec).

PDF-bild via POST `/api/generate/eldstad` → zip (`taby_lahall_12_9_eldstad.zip`, 604 106 B) → `2_Planritning.pdf` → PyMuPDF 200 dpi:

```
iPhone horn: {'x': 1.117, 'y': 11.642, 'pil': ['0,0 m', '0,0 m'], 'rad': '✓\nYttervägg inom 1 m: bakom 0 cm; vänster 0 cm\nMätt på ritningen', 'av4': {'bakom': 0, 'framfor': 6.727, 'vanster': 0, 'hoger': 2.283}}
Dator vast: {'x': 2.102, 'y': 6.995, 'pil': ['0,0 m', '1,1 m'], 'rad': '✓\nYttervägg inom 1 m: bakom 0 cm; höger 0 cm\nMätt på ritningen', 'av4': {'bakom': 2.22e-16, 'framfor': 6.675, 'vanster': 4.749, 'hoger': 2.22e-16}}
PDF horn: {'x': 1.117, 'y': 11.642, 'pil': ['0,0 m', '0,0 m'], 'rad': '✓\nYttervägg inom 1 m: bakom 0 cm; vänster 0 cm\nMätt på ritningen', 'av4': {'bakom': 0, 'framfor': 6.727, 'vanster': 0, 'hoger': 2.283}}
generate status=200
run_id=eldstad_taby_lahall_12_9_30517a6b zip=taby_lahall_12_9_eldstad.zip
zip status=200 bytes=604106
skrev /Users/max/StartKlart/output/e2e_367/plan_horn.png (115778 bytes)
```

Bilder i `output/e2e_367/` (öppnade med Read och beskrivna):

```
      115778  plan_horn.png
        7596  skarmar.py
       93025  steg3_horn_iphone.png
      109280  steg3_vast_dator.png
```

- `steg3_horn_iphone.png` (iPhone 390x844, Lahäll corner-snap, real Lantmäteri-polygon): header, Tillbaka, steg 1-4 (3 aktivt), Rum (Vardagsrum vald), MARKERA PLACERING, canvasen med polygonen (byggnad i mitten, inre linje streckad, 10,6 m breddmått och 13,7 m höjdmått, N-pil), eldstaden placerad i övre vänstra hörnet med två gröna `0,0 m`-etiketter (en till vänster, en ovanför), A-markör i lila bredvid. Knappen `Vrid 90°` + text "Luckan pekar öster". Grön kand-ruta: `✓ Yttervägg inom 1 m: bakom 0 cm; vänster 0 cm` + `Mätt på ritningen`. Innervagg-fråga (A: Finns det en innervägg inom område A?, Ja/Nej), materialruta (Trä/Puts sten/Vet ej). Tillbaka + Generera handlingar (disablad).
- `steg3_vast_dator.png` (dator 1366x900, Lahäll samma polygon): samma layout dator-breddat. Eldstaden snappad längs västra sidan (byggnadens notch gör att "vast 0,665 m" blir en snäpp till hornet strax under notchen). Pilar `1,1 m` (uppåt mot vast-vagg vid notch) + `0,0 m` (höger — mot väggen under notch). A-markör. Grön kand-ruta: `✓ Yttervägg inom 1 m: bakom 0 cm; höger 0 cm` + `Mätt på ritningen` — båda sidor 0 cm pga notch. Resten som iPhone-vyn. **Observation**: för en ren rektangel skulle `vast 0,665 m` ge `pil 0,6 m` + `raden bakom 66 cm`, men den riktiga Lahäll-polygonen med notch gör att snäppningen hamnar vid ett hörn.
- `plan_horn.png` (PDF-planritning, 200 dpi, PyMuPDF): titel `Planritning – Eldstad (skala 1:100) / Täby Lahäll 12:9`, legend `Ytterväggens insida` + `Brandavstånd 500 mm` uppe till höger. Byggnadens konturpolygon med streckad linje innanför. Eldstaden ritad som orange rektangel + flamma i övre vänstra hörnet, röd dashed brandavståndscirkel 500 mm, två gröna `0,0 m`-etiketter (en längs västra sidan nedanför eldstaden, en längs norra sidan höger om eldstaden). A-markör i lila bredvid eldstaden i hörnet. Lila/grå A-området skymtar från eldstadens kant. Rumsnamn `VARDAGSRUM` innanför under eldstaden. `Skala 1:100 (A4)` nere till vänster. UI-raden `bakom 0 cm; vänster 0 cm` matchar PDF-pilarna (båda `0,0 m` på samma vaggar).

BILDER.

Status: OK.

## GA — granska

Nyckelord: granska.

STATUS.md 367 överst (`## Session 367 (2026-11-03) — Raden mäts som pilen`), session 364 flyttad till `docs/status_arkiv.md`. `Senast uppdaterad: 2026-11-03 (session 367)`. STATUS.md 17 725 B < 20 000:

```
17725 STATUS.md
```

Commit + push:

```
[main deca4ee] fix(session367): raden mats som pilen
 5 files changed, 343 insertions(+), 16 deletions(-)
 create mode 100644 tests/test_rad_som_pil_367.py
To https://github.com/MaxWallin/StartKlart.git
   21db387..deca4ee  main -> main
```

`spegla_docs.py`:

```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

Server stoppad; `bash scripts/server.sh status` → `stoppad`; `lsof -i :8000` exit=1 (port fri):

```
stoppad
exit=1
```

`gallra_lokalt.py --radera`:

```
Antal: 0
Raderade: 0
```

`scripts/granska.py --session 367 --bas 21db3877ca1164c8dbf72f5596c84510a2e25ff3`:

```
SKREV /Users/max/StartKlart/output/granskning/367.md
```

Fallna kommandon från `output/granskning/367.md` (tidsstämplar bevarade; alla var UI-utveckling: första körningarna av `output/e2e_367/skarmar.py` föll på Playwright-timeout mot `networkidle` innan jag bytte till `domcontentloaded`, sedan på hidden `#eld-block`-fält i äldre e2e_316-flödet, sedan på saknat produkt_id/montor-fält, sedan på fel zip-filnamn; sista föll pa generate 180s timeout när `_KUNDFLODE=true` kvarstod över `eldStep3Next`; `ls`/`which` föll pa saknade paths; `lsof` föll med exit 1 nar porten blev fri):

- `2026-11-03T08:21:01Z` exit=1 — `python3 output/e2e_367/skarmar.py` (networkidle timeout; bytte till domcontentloaded)
- `2026-11-03T08:21:54Z` exit=1 — `python3 output/e2e_367/skarmar.py` (fortsatt timeout)
- `2026-11-03T08:22:47Z` exit=1 — `python3 output/e2e_367/skarmar.py` (fortsatt timeout, laggst till `--no-proxy-server`)
- `2026-11-03T08:23:37Z` exit=1 — `ls -la /opt/homebrew/bin/claude /Users/max/.cache/ms-playwright/` (lasnkommando, inga paths fanns)
- `2026-11-03T08:23:38Z` exit=1 — `which chrome google-chrome` (inte installerade som sym-links)
- `2026-11-03T08:23:59Z` exit=1 — `python3 output/e2e_367/skarmar.py` (fortsatt timeout, bytte till `wait_until='load'`)
- `2026-11-03T08:31:56Z` exit=1 — `python3 output/e2e_367/skarmar.py` (fail pa #eld-block hidden; bytte till `#eld-nummer`)
- `2026-11-03T08:37:07Z` exit=1 — `python3 output/e2e_367/skarmar.py` (generate 180s timeout; bytte till `_KUNDFLODE = false` innan `eldStep3Next`)
- `2026-11-03T08:51:46Z` exit=1 — `lsof -i :8000` (vantar: ingen utdata nar port ar fri → exit 1)

Rapporten ocksa till `output/korningar/367/rapport.md`. VPS: ej kontrollerad.

granska.

Status: OK.

## HEAD lokalt och origin/main (VPS ej kontrollerad)

```
deca4ee7857a7397e998a4074a2597504e684091
deca4ee7857a7397e998a4074a2597504e684091
```

## Förslag

1. Lägg till en liten "test av UI = PDF-raden mot verklig Lantmäteri-polygon" i e2e_prod så att regressioner upptäcks mot riktig geometri, inte bara rect-fixtures. Dagens tester bygger på enkla rektanglar; den riktiga Lahäll-polygonen har en notch som gör att "0,665 m fran vast" ger annat resultat. Nytta: fångar att JS-snapet matchar servern i verkligheten. Risk: ytterligare 1-2 Playwright-test, ~60 s körning.
2. `output/e2e_367/skarmar.py` upprepade tolv körningsförsök på grund av att äldre `e2e_316`-helpers (hidden `#eld-block`), `_KUNDFLODE`-skillnader och default `networkidle`-timeout har olika avvikelser mellan sessioner. Lyft en gemensam `scripts/ui_lokal_hjalpare.py` som startar en Playwright-sida mot localhost:8000 med rätt route-mocks (`/api/mejl/status`), `_KUNDFLODE`-togglar och snapfunktioner (`_eldSnapRektTillInre`). Nytta: slippa duplicera felsökningar; risk: ingen om bara extraktion.
3. Textraden `Yttervägg inom 1 m: ...` finns bara i UI (JS), inte i PDF-planritningen. När raden nu är lika i mått skulle det vara trivialt att lägga `Yttervägg inom 1 m: ...` under PDF-ritningen också (direkt över innervaggraden). Nytta: handlingen innehåller samma info som kunden såg; risk: layout kan krocka med `A`/rumsnamnet (måste klaras av testet för överlapp).
