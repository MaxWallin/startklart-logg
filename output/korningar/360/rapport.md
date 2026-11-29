# AVSLUTSRAPPORT session 360 — Kontroll av produktion efter deploy 359

Rapportrad: FC, FD, FE.

## FC — forkontroll (BASLINJE)

Baslinje enligt CLAUDE.md. git switch main, git pull --ff-only. HEAD = origin/main = `f1ee19f127dd1c74cbbf7f5051a3f29dd03a09a6`. `output/ko/359/KLAR` finns. `chrome_preflight` gick igenom på första försöket (`variant=ny_profil omg=1 status=200 ms=2214`).

```
BASLINJE anvander HEAD f1ee19f127dd1c74cbbf7f5051a3f29dd03a09a6
BASLINJE OK
Already on 'main'
Already up to date.
HEAD = f1ee19f127dd1c74cbbf7f5051a3f29dd03a09a6
origin/main = f1ee19f127dd1c74cbbf7f5051a3f29dd03a09a6
output/ko/359/KLAR
```

```
variant=ny_profil omg=1 status=200 ms=2214
OK variant=ny_profil omg=1
```

Status: OK.

## FD — kontroll i produktion (e2e_prod_360)

### Punkt 1 — fem kommuner via `output/e2e_prod_360/kor.py` (omslag runt scripts/e2e_prod.py med `--no-proxy-server`), flaggor `--rokkanal befintlig --takform sadeltak --vagghojd 2,7 --taklutning 27 --skorsten-over-nock 1,0`:

```
e2e_prod OK, run_id=eldstad_taby_lahall_12_9_07551d00         (0160)
e2e_prod OK, run_id=eldstad_norrtalje_marum_8_32_1e93fc0a    (0188)
e2e_prod OK, run_id=eldstad_vallentuna_hacksta_1_14_29cf9fee (0115)
e2e_prod OK, run_id=eldstad_osteraker_margretelund_13_4_509c12ec (0117)
e2e_prod OK, run_id=eldstad_danderyd_menja_6_0221c6cc        (0162)
```

Första försöket utan fasad-flaggorna föll (`STOPP: fasadsteget visas men inga fasadparametrar angivna`), och 0162 timade ut en gång på `page.goto(https://startklart.ai/)` innan den gick igenom direkt vid retry — båda tiderna syns under FALLNA KOMMANDON i granskningen:

```
2026-11-02T16:26:04Z  exit=1  (0160 utan takform/vagghojd/taklutning/skorsten-over-nock)
2026-11-02T16:31:11Z  exit=1  (0162 Page.goto timeout; retry OK samma minut)
```

Godkant per kommun (alla fem har `forhandsvisning: ok`, fasadritning med i zip, 6 filer i zip, kundguide = 1 sida, resultatsidan listar 6 handlingar):

```
0160 falt_steg4.txt:forhandsvisning: ok
0188 falt_steg4.txt:forhandsvisning: ok
0115 falt_steg4.txt:forhandsvisning: ok
0117 falt_steg4.txt:forhandsvisning: ok
0162 falt_steg4.txt:forhandsvisning: ok
```

```
=== 0160 === 6 files, 637903 B — kundguide.pdf, 1_Situationsplan.pdf, 2_Planritning.pdf, 3_Fasadritning.pdf, 4_Prestandadeklaration_eldstad.pdf, 5_Kontrollplan.pdf
=== 0188 === 6 files, 636423 B — kundguide, 1_Situationsplan, 2_Planritning, 3_Fasadritning, 4_Prestandadeklaration, 5_Kontrollplan
=== 0115 === 6 files, 636802 B — kundguide, 1_Fasadritning, 2_Planritning, 3_Situationsplan, 4_Prestandadeklaration, 5_Kontrollplan
=== 0117 === 6 files, 638380 B — kundguide, 1_Planritning, 2_Fasadritning, 3_Prestandadeklaration, 4_Situationsplan, 5_Kontrollplan
=== 0162 === 6 files, 637055 B — kundguide, 1_Planritning, 2_Fasadritning, 3_Kontrollplan, 4_Prestandadeklaration, 5_Situationsplan
```

```
0160: kundguide= 1 sidor
0188: kundguide= 1 sidor
0115: kundguide= 1 sidor
0117: kundguide= 1 sidor
0162: kundguide= 1 sidor
```

Resultatsidans DOC_LIST (identisk struktur per kommun — 6 filer, inklusive Fasadritning och Kundguide):

```
0160 DOC_LIST (ex): Situationsplan | Planritning (Skala 1:100) | Fasadritning | Prestandadeklaration eldstad Contura i8 EN 16510 2025-10-15 | Kontrollplan (Forslag till kontrollplan) | Kundguide (Steg for steg)
MARKE: 5 handlingar klara  (alla fem)
KUNDFLODE: mejlsteget doljs  (alla fem)
```

### Punkt 2 — Playwright genom webbgranssnittet, iPhone 390x844 (`output/e2e_prod_360/kor_bilder.py` → `output/e2e_prod_360/extra/`):

- `steg1_nummer_iphone.png`: faltet NUMMER visar `12:9` efter inmatning av `12,9` med tangentbordet (nummerFiltrera i `ui.js` konverterar komma till kolon).

  ```
  steg1_nummer_varde.txt = 12:9
  ```

- `steg1_karta_iphone.png`: efter Sok visas en RIKTIG karta med grå bakgrund och byggnader (Leaflet-attribution nere till höger), fastighetsgränsen rödstreckad, den valda byggnaden rödmarkerad. Kortet 'Vald byggnad' har neutral husikon och textraden `Friliggande småhus — Byggnadsarea (BYA): ca 101 m²`. Fastighetstyp (Villa/småhus, Fritidshus, Flerbostadshus) och Antal våningar (1, 1½, 2, 3+) ligger under.

  ```
  steg1_karta_info.txt: selected=True sub=Friliggande småhus  —  Byggnadsarea (BYA): ca 101 m² har_byggnader=True
  ```

- `steg1_fel_iphone.png`: efter klick på `Nästa` utan vald byggnad visas felet `Välj byggnaden där eldstaden ska installeras.` i rött under kartan.

  ```
  steg1_fel_text.txt = Välj byggnaden där eldstaden ska installeras.
  ```

- `steg2_rokkanal_iphone.png`: rökkanal-sektionen visar `Befintlig skorsten` vald (blå), `Ny invändig rökkanal` ovald, `Ny utanpåliggande skorsten` grå med `KOMMER SNART` på egen rad under beskrivningen. Rubriken `RÖKKANAL *` är hel.

  ```
  steg2_rokkanal_info.txt: {'disabled': True, 'class': 'check-row check-row-soon', 'text': 'Ny utanpåliggande skorsten Skorstenen monteras på fasaden — kan kräva bygglov inom detaljplan Kommer snart'}
  ```

- `steg3_omrade_iphone.png`: eldstaden placerad i rummets mitt, ett lila bufferområde med bokstaven `A` i hörnet, avståndspilen `2,0 m` ritad till ytterväggen (den andra pilen är kort pga `bakom 66 cm`). Innerväggsfrågan `Finns det en innervägg inom område A?` syns med knapparna Ja/Nej.

  ```
  steg3_omrade_info.txt: ruta=A Finns det en innervägg inom område A? Inom 1 m från eldstaden. Ja Nej
  kand=✓ Yttervägg inom 1 m: bakom 66 cm — Mätt på ritningen
  ```

- `steg3_ja_iphone.png`: efter Ja → Framför+Vänster valda (lila), innerväggslinjer ritade i rummet, materialfrågan `Är väggen av brännbart material...?` med Ja/Nej/Vet ej. Innerväggens label `Innervägg` syns överst i canvas.

  ```
  steg3_ja_info.txt: ruta=A Finns det en innervägg... Åt vilket håll? Framför Vänster Höger Är väggen av brännbart material (t.ex. trä eller gips på träregel)? Ja Nej Vet ej
  ```

- `steg3_dra_iphone.png`: eldstaden flyttad mot hörnet (bakom+vänster yttervägg), stannar vid den streckade innerlinjen, båda pilarna visar `0,0 m`.

  ```
  steg3_dra_info.txt: {"bakom": 0, "framfor": 7.76, "vanster": 0, "hoger": 1.10}
  Kand-raden: 'Yttervägg inom 1 m: bakom 0 cm; vänster 0 cm'
  ```

- `steg3_zooma_ut_iphone.png`: efter `_eldZoomVid` kring eldstaden är kartan inzoomad kring eldstaden, knappen `Zooma ut` är synlig (klass utan `hidden`).

  ```
  steg3_zooma_ut_info.txt: {'hidden': False, 'text': 'Zooma ut'}
  ```

- `steg2_0188_iphone.png` (Norrtälje MARUM 8:32, Contura i8): rökrörsdiametersektionen (`#eld-rokror-wrap`) är dold mellan MODELL och KONSTRUKTION ELDSTADEN PLACERAS PÅ. 0188 saknar rökrörs-fält_id i e-tjänsten.

  ```
  steg2_0188_info.txt: {'display': 'none', 'synlig': False}
  ```

- `planritning_0160.png` renderad med PyMuPDF ur `2_Planritning.pdf` i en separat 0160-körning med `--innervagg-ja framfor,vanster --innervagg-brannbar ja` (`output/e2e_prod_360/0160_innerv/`): avståndspilar `2,0 m` och `0,9 m`, lila bufferområde med bokstaven `A`, textraden `Innervägg inom 1 m från eldstaden: framför, vänster (brännbar).` syns ovanför ritningen, rumsnamn `VARDAGSRUM`.

  ```
  pymupdf page_count=1 size=2339 x 1654
  TEXT:
    Planritning – Eldstad (skala 1:100)
    Täby Lahäll 12:9
    AVARDAGSRUM
    Innervägg inom 1 m från eldstaden: framför, vänster (brännbar).
    Ytterväggens insida
    Brandavstånd 500 mm
    0,9 m
    2,0 m
  ```

**AVVIKELSE p.2 planritning:** Textraden `(brännbar)` i raden om innervägg överlappar visuellt den högerplacerade legendboxen (`Yttervägg insida` + `Brandavstånd 500 mm`). Specen säger `inga overlapp`. Rumsnamnet som renderas (`VARDAGSRUM`) saknar å/ä/ö — spec säger `rumsnamn med a/a/o`. Övriga krav (pilar, A, raden om innervägg) uppfyllda.

Status: AVVIKELSE (planritning: textrad om innervägg överlappar legendboxen; rumsnamn utan å/ä/ö).

### Punkt 3 — Dator 1280x900:

`steg1_karta_dator.png`: Täby Lahäll `12:9` i steg 1 med stegvisaren 1–5, Sök fastighet-knapp, hintraden `Klicka på byggnaden där eldstaden ska installeras. Byggnader på tomten visas i grått.`, Leaflet-karta med grå bakgrund och byggnader, röd streckad fastighetsgräns, Fastighetstyp (Villa/småhus vald), Antal våningar och Nästa-knapp.

Status: OK.

## FE — avslut (granska)

STATUS.md: `## Session 360 (2026-11-02) — Kontroll av produktion efter deploy 359` överst. Session 356 flyttad till `docs/status_arkiv.md` (överst). `Senast uppdaterad: 2026-11-02 (session 360)`. `wc -c STATUS.md = 16508` (< 20000). `pytest tests/test_docs_storlek.py` → `5 passed in 0.12s`.

```
   16508 STATUS.md
tests/test_docs_storlek.py .....                                 [100%]
5 passed in 0.12s
```

Commit och push:

```
[main 07a6cff] docs: kontroll av produktion (session 360)
 2 files changed, 23 insertions(+), 16 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   f1ee19f..07a6cff  main -> main
```

Integritetskontroll (bakgrundskörning klar, exit 0):

```
Produkter i DB: 284
Dokument i DB: 287
RESULTAT: OK
```

Spegla docs:

```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

Server + port 8000:

```
stoppad
port 8000 fri
```

Granska:

```
SKREV /Users/max/StartKlart/output/granskning/360.md
```

Fallna kommandon under `## FALLNA KOMMANDON` i `output/granskning/360.md`:

```
2026-11-02T16:26:04Z
2026-11-02T16:31:11Z
```

Status: OK.

## Förslag

1. **e2e_prod.py: försök goto på nytt vid timeout mot https://startklart.ai/** — 0162 timade ut en gång på `page.goto` under FD punkt 1 (`Page.goto: Timeout 30000ms exceeded`) men gick igenom direkt vid retry. Lägg till en inbyggd retry på `page.goto`/`satt_pilotcookie` (max 2 omgångar) med samma `--no-proxy-server`-flagga. Nytta: färre AVVIKELSE i rapporten från rena nätverkstoppar; risk: ingen (produktionen svarar lika).

2. **Flytta legendboxen i planritning_inomhus.py så (brännbar)-textraden inte överlappar den** — textraden om innervägg (`Innervägg inom 1 m från eldstaden: framför, vänster (brännbar).`) läggs i övre delen av ritningen och överlappar visuellt legendboxen (`Yttervägg insida` + `Brandavstånd 500 mm`). Antingen (a) förkorta `(brännbar)` till `(br.)`/flytta legenden till övre vänstra hörnet, eller (b) placera textraden under ritningen. Nytta: tydligare planritning i både PDF och render; risk: liten layoutändring kan påverka `tests/test_planritning_pilar_355.py:overlap`.

3. **Rendera planritningen i FD-skriptet via samma PDF-utdata som FD punkt 1-körningen** — kräver `--innervagg-ja` på minst en 0160-körning för att visa A-området. Idag kör sessionen två 0160-körningar (en utan och en med innerväggsflaggor). Lägg till `--innervagg-ja framfor,vanster` som default för pilotverifiering (0188 kan behålla `nej`). Nytta: en körning per kommun räcker för att verifiera både tabellutseende och planritning med A-område; risk: ingen för resultatsidan — bara ritningen förändras.

HEAD lokalt: 07a6cffcd0c3cd23a3d2ebd30e4c80909cd46c28
origin/main: 07a6cffcd0c3cd23a3d2ebd30e4c80909cd46c28
VPS: ej kontrollerad.
