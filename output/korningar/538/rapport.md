# Rapport session 538 — Namnruta: kommun utan default

Spec `output/spec/538_namnruta_kommun.md` (2460 B).

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/538_namnruta_kommun.md
    2460 /Users/max/StartKlart/output/spec/538_namnruta_kommun.md
```

HEAD vid start lokalt = origin/main = `e3518de94534a99319dc4f4f4bb61ae7f9d89323`.

## AEW — rattning

**Status: OK**

Rotorsak: `output/exempel_537/bild.py:28` skickade hardkodat `kommunnamn='Stockholm'` till `generate_planritning_inomhus_pdf`. Produktionsrouten `startklart/routes/eldstad.py:852` tar kommunen ur `fastighet.get('kommunnamn') or _KNAMN.get(kommun_kod, '')` (dvs. fastighetens kommunfalt, med `startklart/config/__init__.py:55` `'0160': 'T\u00e4by'` som fallback) och skickar den vidare till `_gen_plan_pdf(..., kommunnamn=_kommunnamn)` (rad 1024) och `_bygg_fasad_dict(..., kommunnamn=_kommunnamn, ...)` (rad 1061). Flodet var alltsa redan rätt; bara exempelfilen hade hardkodad Stockholm.

Fix: `startklart/generators/fasadritning.py:581` satter `rad_kommun = kommunnamn_fullt(kn) or '\u2014'` sa namnrutans Kommun-cell visar em-dash (U+2014) nar kommun saknas, aldrig blankt eller 'Stockholm'. `kommunnamn_fullt('')` oforandrad (returnerar `''` — kravs av `tests/test_ad_fasad_136.py:39`). Planritningen anvander samma `_rita_namnruta` via alias (`planritning_inomhus.py:31 _rita_namnruta as _fasad_namnruta`), sa fix galler bada.

Ingen andring i `startklart/routes/` eftersom kommunen redan skickades vidare.

### Rå git-diff

```
diff --git a/startklart/generators/fasadritning.py b/startklart/generators/fasadritning.py
@@ -578,7 +578,7 @@ def _rita_namnruta(fig, pap_w_mm, pap_h_mm, blad, kommunnamn, beteckning,
     if kn and kn.isupper():
         kn = kn.title()
     bet = _bet_utan_kommun(kn, beteckning)
-    rad_kommun = kommunnamn_fullt(kn)
+    rad_kommun = kommunnamn_fullt(kn) or '\u2014'
```

### Ny test tests/test_namnruta_kommun_538.py (5 fall)

- (a) planritning kommun='T\u00e4by' -> PDF innehaller 'Täby kommun', ingen 'Stockholm'
- (b) planritning kommun='' -> PDF innehaller em-dash (U+2014), ingen 'Stockholm'
- (c) fasadritning kommun='T\u00e4by' och '' speglat
- (d) full route `/api/generate/eldstad` for 0160 LAHALL 12:9 via FastAPI TestClient med mockad Lantmateriet (`kommunnamn='T\u00e4by'` i fastighet) -> bade `planritning_inomhus.pdf` och `fasadritning_1.pdf` innehaller 'Täby kommun', aldrig 'Stockholm'

### Delsvit

```
$ bash scripts/k.sh python3 -m pytest tests/test_namnruta_kommun_538.py tests/test_planritning_namnruta_537.py tests/test_pil_etikett_531.py tests/test_sidnamn_532.py tests/test_plan*.py tests/test_fasad*.py tests/test_docs_storlek.py
=========== 215 passed, 23 skipped, 6 warnings in 121.77s (0:02:01) ============
```

Inga nya skipped (23 = samma som 537 sviten minus 532 utan server + nya 538-tester).

### Lokal server med KUNDFLODE=1

Startade `bash scripts/server.sh start KUNDFLODE=1`; `/health` svarar `{"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}`. POST `/api/generate/eldstad` med 0160 LAH\u00c4LL 12:9 via `output/korningar/538/apikall.py`. run_id `eldstad_taby_lahall_12_9_363e6f55`, status 200. PDF-text:

```
planritning_inomhus.pdf: taby=1 stockholm=0
fasadritning_1.pdf: taby=2 stockholm=0
```

Namnrutans Kommun-cell visar 'Täby kommun' pa alla tre bladen (1 plan + 2 fasad). Servern stoppad efter kontrollen (`bash scripts/server.sh stop`).

### Bilder output/exempel_538/

Kort om `bild.py` (med `kommunnamn='T\u00e4by'`), skrivit till `output/exempel_538/`:

- `Planritning_exempel_innervagg_Lahall_12_9.pdf`, `.png` (A3 1:100, PDF sha256 `d48c771a68bbf3eb0a4eed47694d40f0bce7b7f610ab01acf7c50c375f3733a8`)
- `Planritning_exempel_Lahall_12_9.pdf`, `.png` (A3 1:100, PDF sha256 `c054f433dde4690b049e239e320626bd8ee4208031343ed72a10a7f9a1539cb8`)

Namnrutans fält (bäda bilderna):

- Vänstra kolumnen: **StartKlart** (fet) ovan, under: 'Ritad utifr\u00e5n Lantm\u00e4teriets byggnadsdata och angivna m\u00e5tt.'
- Övre bandet (hogra kolumnen): **PLANRITNING** (rubrik), 'Anm\u00e4lan – installation av eldstad' (underrubrik)
- Rad 1: Fastighet=**Lahäll 12:9** | Kommun=**Täby kommun** | Innehåll=**Plan, eldstadens placering**
- Rad 2: Skala=**1:100 (A3)** | Datum=**2026-11-14** | Ritad av=**StartKlart**
- Rad 3: Ritningsnummer=**A-01** | Blad=**1 / 1** | Status=**För anmälan**

Första bilden (innervagg): grön pil '0,7 m' åt väster, lila innervägg med '0,60 m' pil mot norr, VARDAGSRUM-etikett, under-rad 'Innervägg 0,60 m norr om eldstaden (höger sett framifrån).'. Andra bilden (utan innervagg): gröna pilar '0,8 m' (väster) och '3,1 m' (norr), under-rad 'Ingen innervägg inom 1 m från eldstaden.'.

**Nyckelord: Täby kommun**

## AEX — dokument

**Status: OK**

- Ny `## Session 538 (2026-11-14) — Namnruta: kommun utan default` överst i `STATUS.md`
- `## Session 532` flyttad överst i `docs/status_arkiv.md`
- `Senast uppdaterad: 2026-11-14 (session 538)`

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/STATUS.md /Users/max/StartKlart/CLAUDE.md
   15879 /Users/max/StartKlart/STATUS.md
    8607 /Users/max/StartKlart/CLAUDE.md

$ bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py
============================== 5 passed in 0.12s ===============================
```

**Nyckelord: STATUS**

## AEY — avslut

**Status: OK**

```
$ bash scripts/k.sh git log --oneline origin/main~2..origin/main
f381d46 docs: uppdatera CLAUDE.md och STATUS.md
a2bd716 538: namnruta visar em-dash nar kommun saknas (ingen Stockholm-default)

$ bash scripts/k.sh python3 /Users/max/StartKlart/scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs

$ bash scripts/k.sh bash /Users/max/StartKlart/scripts/server.sh status
stoppad

$ bash scripts/k.sh python3 /Users/max/StartKlart/scripts/granska.py --session 538 --bas e3518de94534a99319dc4f4f4bb61ae7f9d89323
SKREV /Users/max/StartKlart/output/granskning/538.md
```

Granska-rapporten `output/granskning/538.md` anmarker 4 fallna kommandon (ofarliga: ls i mapp som inte fanns innan, `python` -> `python3`, grep i obefintlig `storage/`-mapp — alla loste sig direkt). Inga PRODUKTIONSKOMMANDON, ingen SAKERHET, inga SKIPPADE, inga KORMAPPAR.

**Nyckelord: granska**

## Förslag

- Hooken `scripts/hooks/sparra_kommando.py` som stannar vid `python` utan `3` skulle kunna tipsa om `python3` i stället for bara spars.
- Ett smatest som sakrar att alla exempel-skript under `output/exempel_*/bild.py` anvander kommun som matchar fastighetens faktiska kommun (t.ex. forbud mot hardkodad 'Stockholm'). Skulle fanga samma bugg tidigare.

## HEAD

- HEAD lokalt: `f381d46fbebdb1caaaa55f042675763533893877`
- origin/main: `f381d46fbebdb1caaaa55f042675763533893877`
- VPS: ej kontrollerad
