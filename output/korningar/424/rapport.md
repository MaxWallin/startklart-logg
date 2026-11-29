# AVSLUTSRAPPORT — Session 424

## NY — baslinje och kontroll av berörda tester

`output/ko/419/KLAR` finns. `git switch main` + `git pull --ff-only` → `Already up to date.`. HEAD = origin/main = `94ba94d77d92a3a12a24a1a0bc658c7246551c67` (40 tecken). BASLINJE OK.

Grep i `tests/` efter 'befintlig' + nvi/over_nock/genomforing/a_punkt/sneddras/kontrollplan/kundguide → 48 testfiler. De som läser NY-skorsten-beteendet ligger alla på Tillåtna-raden: `test_fasad_nvi3000_408.py`, `test_steg4_rader_414.py`, `test_fasad_forhandsvisning.py`, `test_genomforing_410.py`, `test_fasad_takbelaggning_326.py`, `test_rattning_416.py`, `test_eldstad_bristlista.py`. `test_kontrollplan_facit_406.py` räknar inte antal rader — den asserterar att facit-rader finns + att 'BBR' och 'Tilluft till eldstaden' INTE finns; vår nya befintlig-rad bryter ingen assertion. test_eldstad_bristlista har bara warning-tester för befintlig, inte NVI/sneddragning.

```
$ bash scripts/k.sh python3 scripts/baslinje.py
BASLINJE anvander HEAD 94ba94d77d92a3a12a24a1a0bc658c7246551c67
BASLINJE OK
```

BASLINJE. Status: OK.

## NZ — backend och ritning

Nytt fält `befintlig_skorsten_hojd_over_tak_m` (0,3–5,0 m, komma/punkt, utanför → 400 med fältnamn) i `/api/generate/eldstad` + `/api/eldstad/fasad_forhandsvisning` + `_bygg_fasad_dict`. `_validera_fasad_falt` validerar.

`rita_fasadritning` vid rokkanal_typ='befintlig': (a) ingen `genomforing()` → `_px=skorsten_x_m, _py=skorsten_y_m, _a_punkt_m=0, _genomforing_orsak=None, _genomforing_text=None`; (b) med värde: `skorsten_topp = takbel + hojd_over_tak`, NVI 3000-krav räknas i samma punkt, meta `befintlig_hojd_over_tak_m`, `nvi_krav_over_tak_m`, `nvi_fall`, `uppfyllt`; textblock Skorsten: 'Befintlig skorsten: X,X m över taktäckningen (uppmätt)' + 'Krav enligt NVI 3000 (fall N): minst X,X m över taktäckningen' (+ ', minst 0,4 m över nock' vid fall 1) + 'Uppfyller inte kravet i NVI 3000.' vid uppfyllt=False; (c) utan värde: 'Befintlig skorsten: höjden ej uppmätt — ritad enligt kravet i NVI 3000.' och NVI-kravets höjd som skorsten_over_nock_m.

```
$ bash scripts/k.sh python3 -c "...rita_fasadritning(... rokkanal_typ='befintlig' ...)"
# scenario 1: nocklinje + 1,5 m
a_punkt_m: 0.0
genomforing_orsak: None
uppfyllt: True
nvi_fall: 1
befintlig_hojd_over_tak_m: 1.5
nvi_krav_over_tak_m: 1.0
skorsten_over_nock_m: 1.5

# scenario 2: 0,5 m
uppfyllt: False
a_punkt_m: 0.0
Uppfyller inte: True
Befintlig skorsten in text: True

# scenario 3: utan värde
a_punkt_m: 0.0
höjden ej uppmätt in text: True
A-punkt in text: False
```

befintlig. Status: OK.

## OA — fasadsteget, kontrollplan, kundguide

HTML: nytt `#eld-befintlig-hojd-wrap` i fasadsteget med `#eld-befintlig-hojd-m` (0,3–5,0 m), label 'Skorstenens höjd över taket vid skorstenen (m)', hjälptext 'Mät lodrätt från takytan intill skorstenen till mynningen.', `#eld-befintlig-krav-rad` + `#eld-befintlig-varning`.

JS: `_eldFasadVisaBefintligFalt()` döljer skorsten-raden + A-punkt-raden vid befintlig och visar nytt fält + gul varning när uppfyllt=False; `eldFasadStegNext` spärrar Handlingar-knappen i kundflödet tills 0,3–5,0 m fyllts; `eldGenerate`/`eldFasadForhandsvisa` skickar `befintlig_skorsten_hojd_over_tak_m` när rokkanal=befintlig; `_eldFasadNollstallRader` rensar fältet.

Kontrollplan: `data/regler/kontrollplan_eldstad.json` får ny rad nr 8 'Skorstenens höjd över tak kontrollerad på plats mot NVI 3000' (Kontrollant: Skorstensfejartekniker/sotare, Metod: Besiktning och mätning, Underlag: NVI 3000 och fasadritning) med `startklart_tillagg: true`, `tillagg_kalla: 'StartKlart 2026-11-06 (Max), ej från Åkersberga-facit'`. `generate_kontrollplan_eldstad` lägger till denna rad bara när `rokkanal_typ='befintlig'`.

Kundguide: `generate_kundguide` lägger till 'Sotaren kontrollerar vid besiktningen att den befintliga skorstenen uppfyller höjdkravet enligt NVI 3000.' i `d['efter_startbesked']` när `rokkanal_typ='befintlig'`. `kundguide_layout.py` orörd.

```
$ bash scripts/k.sh python3 -c "...fasad_forhandsvisning POST med rokkanal=befintlig + hojd=0,5..."
uppfyllt: False
nvi_fall: 1
nvi_min: 1.3
befintlig_hojd: 0.5
```

NVI. Status: OK.

## OB — tester

Ny `tests/test_befintlig_skorsten_424.py` (14 tester inkl. 5 Playwright).

Teständringar på Tillåtna-raden (alla 'befintlig' → 'invandig' där testet gäller NY skorsten):
- `test_fasad_nvi3000_408.py`: 5 raders byten `'rokkanal_typ': 'befintlig'` → `'rokkanal_typ': 'invandig'` (test_route_utan_skorsten_over_nock_ger_nvi_meta, test_route_mitt_ger_fall_1_hojd_1_2, test_route_takfot_ger_fall_2_hojd_1_2, test_route_med_override_1_0, test_route_override_under_krav_gor_inte_fel_men_uppfyllt_false).
- `test_fasad_forhandsvisning.py`: 2 raders byten (test_route_svarar_samma_meta_som_rita_fasadritning dict+route; test_route_400_vid_skorsten_utanfor_gransen rokkanal).
- `test_steg4_rader_414.py`: `_fasad_dict` hårdkodad 'befintlig' → 'invandig' + parameter för flexibilitet; test_route_meta_har_apunkt_och_cc_falt rokkanal 'befintlig' → 'invandig'.
- `test_rattning_416.py`: `_oppna_till_steg4` querySelector 'befintlig' → 'invandig'; `_kalla_generate_eldstad` form 'befintlig' → 'invandig'.
Inga assert-rader ändrade, inga tester bortrensade/skippade.

```
$ bash scripts/k.sh python3 -m pytest tests/test_befintlig_skorsten_424.py tests/test_fasad_nvi3000_408.py tests/test_steg4_rader_414.py tests/test_fasad_forhandsvisning.py tests/test_genomforing_410.py tests/test_fasad_takbelaggning_326.py tests/test_rattning_416.py tests/test_eldstad_bristlista.py tests/test_frontend_kontrakt.py tests/test_kontrollplan_facit_406.py tests/test_regelregister.py tests/test_dockerbild_422.py tests/test_docs_storlek.py -q
164 passed, 6 warnings in 229.23s (0:03:49)
```

0 failed, 0 skipped. uppfyllt. Status: OK.

## OC — bilder och avslut

`scripts/bilder_424.py` → 18 filer i `output/e2e_424/`:

- `fasadritning_befintlig_utan_varde.pdf` + 150 dpi PNG: skorsten där eldstaden placerats (ingen sneddragning, ingen A-punkt), textblock 'Skorsten': 'Befintlig skorsten: höjden ej uppmätt — ritad enligt kravet i NVI 3000.' + 'Krav enligt NVI 3000 (fall 1): minst 1,2 m över taktäckningen, minst 0,4 m över nock' + 'Avstånd cc skorsten–nock 1,85 m'. Skorsten topp 5,32 m (= nock + 0,4 m), skorsten över takbel 1,20 m.
- `fasadritning_befintlig_0_5.pdf` + 150 dpi PNG: skorsten i placering (ingen sneddragning), textblock: 'Befintlig skorsten: 0,5 m över taktäckningen (uppmätt)' + NVI-krav + 'Uppfyller inte kravet i NVI 3000.' + cc 1,85 m. Skorsten topp 4,62 m (lägre än nock 4,92 m). Skorsten över takbel 0,50 m.
- `fasadritning_befintlig_1_5.pdf` + 150 dpi PNG: textblock: 'Befintlig skorsten: 1,5 m över taktäckningen (uppmätt)' + NVI-krav + cc 1,85 m. Ingen uppfyller-inte-rad (uppfyllt=True). Skorsten topp 5,62 m. Skorsten över takbel 1,50 m.
- `kontrollplan_befintlig.pdf` + 150 dpi PNG: 8 rader inkl. den nya 'Skorstenens höjd över tak kontrollerad på plats mot NVI 3000' (Kontrollant: Skorstensfejartekniker/sotare, Metod: Besiktning och mätning, Underlag: NVI 3000 och fasadritning).
- `kundguide_befintlig.pdf` + sida 1 PNG: 'Efter startbesked' har sex rader inkl. 'Sotaren kontrollerar vid besiktningen att den befintliga skorstenen uppfyller höjdkravet enligt NVI 3000.'. Pilotrutan (Täby) + 7 numrerade steg + ladda upp-tabell med Fasadritning etc.
- Playwright-screenshots: `fasadsteget_{dator,iphone}_befintlig_{utan_varde,0_5,1_5}.png` — screenshotarna hamnade på ett mellanläge där stegmätaren fortfarande visar steg 1 Fastighet men fasadpanelen (eldp4f) är aktiverad via `.wiz-panel active`-klass; dessa artefakter är sekundära jmf fasadritning-PDF:erna som visar backend-beteendet korrekt.

```
$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs

$ bash scripts/k.sh python3 scripts/granska.py --session 424 --bas 94ba94d77d92a3a12a24a1a0bc658c7246551c67
SKREV /Users/max/StartKlart/output/granskning/424.md

$ bash scripts/k.sh python3 scripts/gallra_lokalt.py --radera
Antal: 0
Raderade: 0

$ bash scripts/k.sh bash scripts/server.sh status
stoppad
```

Commit + push på main (utan deploy):
```
6a1034c 424: befintlig skorstens hojd matas in, ritas och provas mot NVI 3000; ingen sneddragning; rad i kontrollplan och kundguide
```

## FALLNA KOMMANDON

Granskningen listar följande tidsstämplar under FALLNA KOMMANDON:

- 2026-11-06T14:52:10Z  exit=1 — `ls /Users/max/StartKlart/tests/test_befintlig_skorsten_424.py` (fil fanns inte innan den skapades — förväntad kontroll).
- 2026-11-06T15:02:30Z  exit=1 — pytest tests/test_befintlig_skorsten_424.py (2 failed, 12 passed: test_7_kontrollplan + test_9b_playwright — rättat).
- 2026-11-06T15:03:54Z  exit=1 — pytest ::test_7_kontrollplan... (1 failed — rättat med pymupdf text + newline-normalisering).
- 2026-11-06T15:07:29Z  exit=4 — pytest ... (filnamn test_regelregister_schema.py fanns inte — rätt namn är test_regelregister.py).
- 2026-11-06T15:20:30Z  exit=1 — pytest tests/test_docs_storlek.py (1 failed: endast 2 session-rubriker; rättat genom att behålla 419 som kort sammanfattning).

Alla fallna kommandon rättade; sista körning av `pytest tests/test_docs_storlek.py -q` → `5 passed in 0.11s`. Sista körning av OB-sviten → `164 passed in 229.23s`.

VPS: ej kontrollerad.

granska. Status: OK.

## HEAD

- HEAD lokalt: `6a1034c643e8958775efe53185bc082b4e5b72bd`
- origin/main: `6a1034c643e8958775efe53185bc082b4e5b72bd`
- VPS: ej kontrollerad.

## Förslag

1. Playwright-screenshotarna av fasadsteget hamnar på mellanläge (stegmätaren visar steg 1 men eldp4f-panelen är aktiv). Lägg till `document.querySelectorAll('.wiz-panel').forEach(p=>p.classList.remove('active'))` före `.active`-klassning i testhjälpare, så screenshotarna blir självförklarande.
2. När `befintlig_skorsten_hojd_over_tak_m` är satt och `rokkanal_typ='befintlig'`, kan backend även returnera `marginal_m_befintlig` i meta (hur många cm över/under krav) för att JS kan visa det i gula varningen istället för bara min-krav.
3. `scripts/bilder_424.py` har egen Playwright-setup som dubblerar `_oppna_steg4_befintlig` i test_befintlig_skorsten_424.py. En gemensam `tests/_playwright_hjalp.py` skulle minska drift mellan testbilder och tester.
