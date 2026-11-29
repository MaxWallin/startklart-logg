# Kartläggning 499 — Fasadritning: två A3-blad med namnruta

Spec: `output/spec/499_kartlagg_fasadritning_tva_blad.md` (4274 B).
HEAD vid start lokalt = origin/main = `83b9bdee3dbdf9f66a05b4d39624c698c0e0003d`.
Underlag för session 500 (byggsession). Ingen kodändring i session 499.

## ZG1 — Generator och geometri

- Ritmotor: `startklart/generators/fasadritning.py:901` `rita_fasadritning(d)` (1195 rader). Returnerar `(pdf_bytes, png_bytes, meta)`.
- Sidformat: `_valj_papper` rad 141 (A4 eller A3 liggande, 1:100, kräver `(längd+bredd)·10 mm + 90 mm ≤ pap_w`). Dagens enda blad.
- Vyer: `_rita_vy_langsida` rad 740 och `_rita_vy_gavel` rad 830. Rubriker `'Fasad mot <väderstreck> (långsida) (A)'` / `'… (gavel) (B)'` via `_vy_rubrik` rad 625.
- Titelruta (nuvarande namnruta): `_rita_huvud` rad 398, box `70 × 32 mm` i nedre högra hörnet. Rader: `Fasadritning`, kommunnamn, beteckning, `Skala 1:100 (A4/A3)`, datum, ev. skorsten-beskrivning, samt två rader `Ritad av StartKlart utifrån Lantmäteriets byggnadsdata och angivna mått.`.
- ANMÄRKNINGAR-block: `_rita_skorsten_textblock` rad 370. Titel `Skorsten`, rader från `_bygg_nvi_text`, `_bygg_not1_text`, `_bygg_befintlig_rader`, `_a_text` och cc-raden.
- Planskiss 1:200: `_rita_planskiss` rad 462; `_rita_norrpil` rad 535; `_rita_ab_pilar` rad 550 (A/B-pilar längs valda fasadernas normal).
- Skalstock 0–5 m: `_rita_skalstock` rad 309. Rubrik `'Skala 1:100 (0-5 m)'`.
- Linjebredder i dag: kontur (väggar/skorsten) 1,6; måttlinjer 0,5; tick 0,6. Ska ersättas av 0,5 mm / 0,18 mm per Max.
- Fonter: `startklart/generators/fonts/Inter-{Regular,Medium,SemiBold,Bold}.ttf` (4 vikter, `_registrera_typsnitt` rad 35). **IBM Plex Sans Condensed finns inte i repo**. Beslut krävs: (a) använd `Inter` som i dag, (b) addera `IBMPlexSansCondensed-*.ttf` under `startklart/generators/fonts/` (OFL-licens, behövs i `.dockerignore`-check).
- Geometri: `startklart/generators/fasad_geometri.py` — `byggnad_matt` (OBB → längd/bredd/vinkel), `valj_vyer(polygon, nearest, placement_m)` rad 239 (väljer A = långsida och B = gavel utifrån eldstadens placering via `narmaste_vaggar`), `wall_info` rad 216 (ger `flip` per vägg). Behålls oförändrad.
- Regel: `startklart/rules/nvi3000.py` (kortnamn, krav, avstand_till_nock_m). Oförändrad.
- `fasadritningar.py` (gammal, 4 väderstreck-PNG:er): **oanvänd av produktionsflödet**; bara `scripts/` historik. Lämnas som den är.

## ZG2 — Fall som nya layouten måste klara

| Fall | I dag (1 blad 1:100) | I nya layouten (2 blad 1:50) | Risk |
|---|---|---|---|
| Sadeltak, skorsten på långsida | Fasad långsida + gavel bredvid; cc-mått horisontellt | F-01 långsida 1:50; F-02 gavel 1:50 + taklutningsbåge + cc-mått överst | Låg; raden ärvs |
| Sadeltak, skorsten på gavel | Samma; cc över gaveln | F-02 cc-matt över gavel (inget på F-01) | Låg |
| Pulpettak | `_rita_tak_gavel` med flip | Som i dag per blad; taklutningsbågen ritas mot högre takfot | Flip måste vara samma på båda blad; `_walls[vy]['flip']` |
| Valmat | Nocklinje `max(L-B,0)`; `_rita_cc_matt_h` separat gren | F-01 långsida med mittnock; F-02 gavel | Cc-mått splittas mellan blad: långsidans cc skrivs på F-02 (jämfört med 496b) — beslut krävs |
| Platt tak | Ingen takkontur, bara väggar | Samma per blad; taklutningsbåge utelämnas på F-02 | Låg |
| Skorsten invändig/befintlig | sk_bot ur `_takbelaggning_hojd` | Oförändrad; takbeläggningsmått (F-01 långsida) | Låg |
| Skorsten utanpåliggande | Ritas från marknivå, `_utanpa_nearest` | Fasad A sätts till den vägg skorstenen sitter på (via `valj_vyer`); F-01 = den väggen om A är långsida, annars F-02 | Måste se till att eldstaden syns på rätt blad vid utanpåliggande på gavel |
| Byggnad ≤ 10 m | Ryms på A3 i 1:50 (längd·20 ≤ 400 mm, marginal 20 mm) | OK | Låg |
| Byggnad 10–18 m | Långsida 200–360 mm; ryms liggande A3 (420 mm) | OK | Medium (textblock krymper) |
| Byggnad 18–20 m | 360–400 mm — knappt, textblocket (110 mm brett i dag) ryms inte med 1:50 | **Regel behövs**: vid `längd > 18 m` degradera F-01 till 1:100 och behåll `Skala 1:100` i rubriken, eller flytta textblocket under vyn | **Beslut** |
| Byggnad > 20 m | Passar inte 1:50 på A3 | Fall tillbaka till 1:100 på F-01 | Beslut |
| OBB-rotation | `byggnad_matt` ger vinkel; `wall_info` ger `flip` | Samma logik per blad; nordpil + A/B-pilar på F-01:s nyckelplan | Låg |

## ZG3 — Läsare av fasadritningen

- `startklart/routes/eldstad.py:1374` `POST /api/eldstad/fasad_forhandsvisning` → `_rf()` med `_forhandsvisning=True` → returnerar **en PNG** (`png_base64`). JS på `static/js/eldstad.js:2561` sätter `img.src = 'data:image/png;base64,' + d.png_base64`. **Beslut krävs**: (a) visa bara F-01 i steg 4, (b) rendera båda bladen staplade i en PNG, eller (c) `png_base64_blad_1`/`png_base64_blad_2`. Rekommendation: (a) F-01 ger användaren samma information som i dag (långsida + anmärkningar); F-02 är specialvy som ritas i PDF.
- `startklart/routes/eldstad.py:984` skriver `fasadritning_1.pdf` till `proj_dir`; `_plan_zip_entries` rad 186 numrerar och namnger via `_HANDLINGSNAMN['fasad']='Fasadritning'` → `3_Fasadritning.pdf`. **En PDF med 2 sidor behöver inga ändringar** här; filnamnet, rad-ordningen och arcname-counter är oberoende av sidantal.
- Kundguiden `startklart/generators/kundguide.py` listar filer ur `_HANDLINGSNAMN` + saknade_handlingar. Sidantal läses inte. OK.
- Mejlet `startklart/mejl/byggare.py` + `upload_rader`: använder `arcname` + etikett per fält. Sidantal läses inte. OK.
- Resultatsidan: `/api/actions/kommunkrav/{kod}` returnerar `fasadritning_niva_per_rokkanal` (styr om krav visas). Oförändrad.
- Rivningsflödet (`startklart/routes/rivning.py`) använder **inte** `rita_fasadritning` — fasad_foto laddas upp separat. Oförändrat.
- Ingen annan väg till PNG/PDF-innehåll (grep `rita_fasadritning` hittar bara `startklart/routes/eldstad.py` + tester + scripts).

## ZG4 — Tester som läser dagens layout

Alla filnamn relativa `tests/`. Tester som måste uppdateras med ny layout (underlag för raden `Tillåtna teständringar` i spec 500):

| Fil | Nuvarande assert | Ändring |
|---|---|---|
| `test_fasadritning_y4.py:91` | `assert len(r.pages) == 1` | `== 2` |
| `test_fasadritning_y4.py:100-104` | `'Skala 1:100' in text`; `'Fasad gavel' in text`; `'Fasad långsida' in text`; `'Fasadritning' in text` | Ersätt med `'Skala 1:50'`, `'Långsida'`, `'Gavel'`, `'FASADRITNING'` (namnrutan) |
| `test_fasadritning_z5.py:96` | `text.count('Skala 1:100 (0-5 m)') == 1` | `'Skala 1:50 (0-5 m)'`; räkna per sida (båda sidor = 2) |
| `test_skala_ritningar_409.py:91-131` | `abs(b[0] - 124.0) < 0.3` (långsida 12,4·10 mm) och motsvarande 87,0 / 150 / 100 / 120 / 80 / 100 mm | Dubblera förväntningarna till 248/174/300/200/240/160/200 (längd·20, bredd·20). Mät blad 1 för långsida, blad 2 för gavel |
| `test_skala_ritningar_409.py:134-147` | Vägghöjd 27,5 mm (2,75·10); nock 49,2 mm | Dubbla: 55,0 / 98,4 mm |
| `test_skala_ritningar_409.py:150-177` | Skalstock 5 stockar `10x2.5 mm`, total 50 mm | Oförändrad text 'Skala 1:50 (0-5 m)'; stockbredd kan vara kvar |
| `test_skala_ritningar_409.py:211-233` | `'Fasad' in r[4] and 'långsida' in r[4]` / `'gavel'`; titelrutan `'Fasadritning' == r[4].split('\n')[0]` | Rubrikerna versaler `'FASAD MOT …'` + `'Långsida'`/`'Gavel'`; titelruta blir namnruta `'FASADRITNING'`. Testet måste öppna båda sidorna |
| `test_skala_ritningar_409.py:235-241` | `meta['sidformat'] == 'A3'`, `langsida_mm == 124.0`, `gavel_mm == 87.0` | A3 OK; `langsida_mm == 248.0`, `gavel_mm == 174.0`. Metanycklarna kan behöva `langsida_mm_blad1` och `gavel_mm_blad2` om testerna ska skilja bladen |
| `test_fasadlayout_449.py:80-83` | `titel_w_mm = 70.0`, `box_h = 32.0` | Nya namnrutan `180 x 48 mm` nere till höger per Max; beräkning i testen justeras |
| `test_fasadlayout_449.py:44-54` | `s['bbox'][0] > mitten_x` (textblock till höger om mitten) | Hålls per blad; iterera `doc[0]` och `doc[1]` |
| `test_rattning_411.py:118-197` | Parametriserad över 8 konfigurationer; `titelruta_rect_pt` i 70x32 mm; `'Skala 1:100 (0-5'` i undantagslista | Namnruta 180x48; `'Skala 1:50'`. Testet måste gå per-sida (page[0], page[1]) |
| `test_rattning_411.py:215-262` | cc-matt horisontell linje `cc·10 mm` | `cc·20 mm`; linjen ligger nu på F-02 (gavelbladet) |
| `test_fasadritning_aa.py:115-117` | `'Planskiss 1:200'`, `'Fasad mot söder (långsida) (A)'`, `'Fasad mot öster (gavel) (B)'` | Rubrikerna versaler enligt Max; planskiss 1:200 kan ligga på F-01 (nyckelplanen). Texten `'Planskiss 1:200'` kan behållas eller ersättas av `'Nyckelplan 1:200'` — **beslut** |
| `test_not_layout_496b.py` | Textblock-rader; stroke-linjer korsar inga spans; fall 1/2/3 | Måste itereras per sida; förväntat beteende oförändrat |
| `test_cc_samma_ui_pdf_496.py` | Jämför UI och PDF cc; textgenomgång via `get_text` i page[0] | Hämta cc från det blad där cc-mått ritas (gavelbladet för sadeltak); loopa över sidorna |
| `test_skala_ovriga_412.py:169-181` `test_planskiss_i_fasadritning_1_200` | `planskiss_langsida_mm` | Oförändrad (Max behåller 1:200 för nyckelplanen) |
| `test_befintlig_skorsten_424.py` (sidantal via `pdf.pages` utnyttjas inte, men använder `get_text`) | Granska | Oförändrad om alla texter behålls |
| `test_steg4_rader_414.py:288-333` | `pdf` + `page[0].get_text` | Loopa över sidorna |
| `test_lahall_vyer_449.py` | Metan `vy_langsida_vagg` / `vy_gavel_vagg` | Oförändrad (valet av A/B-väggar) |
| `test_fasadritning_namn.py` | Zip-arcname `3_Fasadritning.pdf` / `_1.pdf` | Oförändrad (filnamn och counter) |

Tester som är **oförändrade** vid ny layout: `test_fasadritning_aa.py:test_aa5_formvarning_lform`, `test_fasad_bild_pdf.py` (bild → PDF), `test_fasadritning_namn.py`, `test_fasad_api134.py`, `test_pilotkommuner_180.py`, `test_takform_mobil.py`, `test_fasad_steg2.py`, `test_fasadritning_ab134.py`, `test_befintlig_skorsten_424.py` (meta-läsning), `test_genomforing_410.py`.

## ZG5 — Namnrutans fält i dict:en

Namnrutan per spec (180 × 48 mm, nere till höger på båda blad): StartKlart + undertext, FASADRITNING + 'Anmälan – installation av eldstad', Fastighet, Kommun, Innehåll, Skala, Datum, Ritad av, Ritningsnummer, Blad, Status 'För anmälan'. Mot `_bygg_fasad_dict` + övrigt indata:

| Fält | Källa i dict / kod |
|---|---|
| Kommun | `d['kommunnamn']` → `kommunnamn_fullt()` (finns, rad 419 i generatorn) |
| Fastighet | `d['beteckning']` → `_bet_utan_kommun()` (finns, rad 331) |
| Datum | `date.today()` i `_rita_huvud` (finns) |
| Innehåll | Härleds per blad: `'Fasad A (långsida), nyckelplan 1:200'` / `'Fasad B (gavel), taklutning'` (ny) |
| Skala | `'1:50 (A3)'` (ny konstant; `_valj_papper` ger A3) |
| Ritad av | Konstant `'StartKlart'` + undertext `'Ritad utifrån Lantmäteriets byggnadsdata och angivna mått.'` |
| Ritningsnummer | Konstant `'F-01'` / `'F-02'` per blad (nytt, inget dict-fält behövs) |
| Blad | `'1 (2)'` / `'2 (2)'` (nytt, per blad) |
| Status | Konstant `'För anmälan'` (nytt) |

**Inget nytt fält behöver läggas till i `_bygg_fasad_dict` eller i `rita_fasadritning(d)`-anropet.** Alla värden finns eller härleds per blad.

## ZH — Förslag till byggplan för session 500

### Byggplan (ordning, fil, uppskattad storlek)

1. **`startklart/generators/fasadritning.py`** — stor omskrivning.
   - Extrahera `_rita_blad_1(fig, d, …)` och `_rita_blad_2(fig, d, …)`; `rita_fasadritning` skapar en matplotlib-`PdfPages` med två figurer A3 landskap.
   - Skalkonstant `_SKALA = 50` (i dag `_SKALA = 100`, oanvänd i dag; byt och använd).
   - Byt `_valj_papper` till alltid A3 med fallback `_SKALA = 100` om längd > ~18 m (beslut krävs).
   - Ny `_rita_namnruta(fig, meta_rad)` 180x48 mm; ersätter `_rita_huvud`.
   - F-01: `_rita_vy_langsida` i 1:50, nyckelplan 1:200 + nordpil + A/B-pilar, ANMÄRKNINGAR-block 2 kolumner, skalstock `0–5 m` (= 100 mm), namnruta, ritningsnummer `F-01`.
   - F-02: `_rita_vy_gavel` i 1:50, taklutningsbåge (nytt), cc-mått överst (nytt placering), skalstock `0–10 m` (= 200 mm), ANMÄRKNINGAR-block, namnruta, ritningsnummer `F-02`.
   - Linjebredder: kontur `0,5 mm`, mått `0,18 mm`. Byt `linewidth=1.6` → `0,5·mm_to_pt` och `0.5` → `0,18·mm_to_pt`.
   - Typsnitt: antingen `Inter` (behåll) eller lägg IBM Plex Sans Condensed i `startklart/generators/fonts/` och registrera i `_registrera_typsnitt`.
   - Uppskattad storlek: +400 rader (netto); nuvarande 1195 → ~1500.
2. **`startklart/routes/eldstad.py`** — om vi exponerar båda bladen i förhandsvisningen (b): utöka svar med `png_base64_blad_2`. Om (a): ingen ändring. Preview-rendering (`_forhandsvisning=True`) måste välja `fig = figures[0]`. +10 rader.
3. **Tester** — ändra enligt tabellen ovan. Nya tester (se nedan).

### Beslut som krävs av Max

1. **Typsnitt**: `Inter` (finns i repo) eller lägg till IBM Plex Sans Condensed.
2. **Stora byggnader > 18 m**: automatisk fallback till 1:100 på F-01 (och text i rubriken `Skala 1:100`), eller tvåsides-blad i 1:50 med ovanpå-liggande ANMÄRKNINGAR-block.
3. **Förhandsvisning i steg 4**: (a) bara F-01, (b) båda blad staplade i en PNG, (c) båda blad som separata PNG. Rekommendation: (a).
4. **Sidantal i kundguiden**: ingen ändring i guiden; filen `3_Fasadritning.pdf` innehåller 2 sidor. Bekräfta att guiden inte ska nämna sidantal.
5. **`Planskiss 1:200` → `Nyckelplan 1:200`** eller behåll `Planskiss`?
6. **Cc-mått vid valmat sadeltak**: ska cc-raden ritas på F-02 (gavel) även om den gäller längsmed nocken? Max 496/496b-session hade cc över både vyer; nu läggs det bara på F-02.

### Tillåtna teständringar (sammanfattning, per fil)

- `tests/test_fasadritning_y4.py` — sidantal 1→2; textsträngar `'Skala 1:50'` / versaler.
- `tests/test_fasadritning_z5.py` — `'Skala 1:50 (0-5 m)'` × 2.
- `tests/test_fasadritning_aa.py` — vyrubriker versaler; `'Planskiss 1:200'` eventuell omdöpning.
- `tests/test_skala_ritningar_409.py` — alla konstanter dubblas (längd·20, bredd·20).
- `tests/test_fasadlayout_449.py` — namnruta 180x48 mm; iteration per blad.
- `tests/test_rattning_411.py` — namnruta 180x48; `'Skala 1:50'`; cc-matt-längd dubbleras; iteration per blad.
- `tests/test_not_layout_496b.py` — iteration per blad.
- `tests/test_cc_samma_ui_pdf_496.py` — iteration per blad, hämta cc från rätt sida.
- `tests/test_steg4_rader_414.py` — iteration per blad.

### Nya tester (session 500)

- `tests/test_fasadritning_tva_blad_499.py` — asserter:
  - `len(r.pages) == 2`; sidformat A3 (`841,89 × 595,28 pt`).
  - F-01 innehåller `'FASAD MOT'`, `'Långsida'`, `'Nyckelplan 1:200'` (eller `'Planskiss 1:200'`), `'F-01'`, `'Blad 1 (2)'`.
  - F-02 innehåller `'FASAD MOT'`, `'Gavel'`, `'F-02'`, `'Blad 2 (2)'`, taklutningsgrad `'27°'` (via `_fmt_grader`).
  - Namnrutan 180x48 mm nere till höger på båda blad; `'FASADRITNING'` + `'Anmälan – installation av eldstad'` + `'För anmälan'` + kommun + fastighet + datum.
  - Skala via `get_drawings`: långsida-horisontal = `längd·20 mm ± 0,3 mm` på F-01; gavel-horisontal = `bredd·20 mm ± 0,3 mm` på F-02. Lahall 12,4·20 = 248,0 mm; 8,7·20 = 174,0 mm.
  - Inga textspans korsar linjer på vare sig F-01 eller F-02 (återanvänd `_hitta_korsningar` från `test_not_layout_496b.py`).
  - Inga textrader bryter mellan tal och enhet på F-01 eller F-02.
  - Namnrutans fält hämtas ur samma källa som idag (rad `Täby kommun` ur `kommunnamn_fullt()`, rad `Lahäll 12:9` ur `_bet_utan_kommun()`).
  - Linjebredder (kontur 0,5 mm, mått 0,18 mm) läses ur `get_drawings`-items[].

### Uppskattad tid

- Session 500 (bygget): 3-5 timmar aktiv körning, exklusive granskning. 85 % kod + 15 % tester.
- Rekommendation: bygg i skarp testdriven ordning med 3-4 commits (generator, preview, tests-y4/z5/aa, tests-409/411/449/496b).

Nyckelord: granska.
