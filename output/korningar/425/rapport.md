# AVSLUTSRAPPORT — Session 425

## OD — baslinje och kontrollplanen

- `output/ko/424/KLAR` finns. `git switch main`, `git pull --ff-only` → `Already up to date.`. HEAD lokalt och origin/main = `6a1034c643e8958775efe53185bc082b4e5b72bd`. `scripts/baslinje.py` → `BASLINJE OK`.
- `data/regler/kontrollplan_eldstad.json` rad 8 (`rader_befintlig_tillagg[0].kontrollant`) ändrad från `'Skorstensfejartekniker/sotare'` till `'Skorstensfejartekniker'` (samma ord som raden ovanför; 'sotare' stryks).
- `startklart/generators/kontrollplan_eldstad.py` oförändrad — all text läses ur JSON (grep `sotare` i filen: 0 träffar). Övriga `sotare`-referenser (`startklart/rules/kommunkrav.py`, `startklart/generators/kundguide.py`) rör brandskyddskontroll och berörs inte.

```
$ bash scripts/k.sh git rev-parse HEAD && bash scripts/k.sh git rev-parse origin/main
6a1034c643e8958775efe53185bc082b4e5b72bd
6a1034c643e8958775efe53185bc082b4e5b72bd
$ bash scripts/k.sh python3 scripts/baslinje.py
BASLINJE anvander HEAD 6a1034c643e8958775efe53185bc082b4e5b72bd
BASLINJE OK
$ bash scripts/k.sh echo BASLINJE
BASLINJE
```

Nya `tests/test_rattning_425.py::test_kontrollplan_bbox_inom_kolumngrans[befintlig|invandig]`: PyMuPDF `get_drawings()` ger tabellens x/y-gränser, `get_text('dict')` spans inom tabellens y-range (176,3–360,7 pt). Ingen span har `x0+0,5 < kolumngräns < x1-0,5`. `test_kontrollplan_nya_raden_kontrollant_skorstensfejartekniker` hittar raden via 'kontrollerad på plats mot' och assertar att samma rad innehåller 'Skorstensfejartekniker' men inte 'sotare'.

```
$ bash scripts/k.sh python3 -m pytest tests/test_rattning_425.py::test_kontrollplan_bbox_inom_kolumngrans tests/test_rattning_425.py::test_kontrollplan_nya_raden_kontrollant_skorstensfejartekniker -q
3 passed, 5 warnings in 1.13s
```

Status: OK

## OE — riktiga bilder av fasadsteget

`output/e2e_425/bild_befintlig.py` kör riktigt flöde (steg 1 LAHÄLL 12:9 via `#eld-btn-sok` → `_bkSelect` → `#eld-steg1-nasta` → steg 2 brand-card + modell + `rokkanal=befintlig` + Testfirma + bärande/förbränning/rökrör → `eldGoToPlacering()` → steg 3 eldPlacement mitt + `_eldSetInnervFinns('nej')` → `#eld-btn-gen` → steg 4 `#eldp4f.active`). Aldrig tvingad `.active`. Bilder dator 1440×900 och iPhone 390×844: utan värde, 0,5 (gul varning), 1,5 (ingen varning) → `output/e2e_425/`. Stegmätaren visar steg 4 (Fasad) aktivt (verifierat via `#elddf.className` = `wp-dot active` i test).

Fyra Playwright-tester (`test_steg_4_aktivt_via_riktigt_flode`, `test_gul_varning_vid_0_5_riktigt_flode`, `test_ingen_varning_vid_1_5_riktigt_flode`, `test_iphone_falt_och_hjalptext_syns`) assertar fält syns, hjälptext 'Mät lodrätt', `#eld-befintlig-krav-rad` 'Krav enligt NVI 3000', `#eld-apunkt-rad-wrap` dolt, gul varning vid 0,5 / dolt vid 1,5. Mockar unpkg/OSM/kommunkrav som `tests/test_rattning_416.py`. Flödet visar specen 424:s fält, hjälptext, NVI-krav, gul varning, och ingen A-punkt-rad — ingen rättning i `static/` behövdes.

Brand-card-active-fix: `.locator().first.click()` + `wait_for_timeout(500)` efter steg 2-aktiv. eldBrandSelect via `evaluate()` förlorar `.active` när eldLaddaVarumarken-fetchen rebuildar grid.

```
$ bash scripts/k.sh python3 output/e2e_425/bild_befintlig.py
== Dator 1440x900 ==
  skrev output/e2e_425/fasadsteget_dator_befintlig_utan_varde.png
  skrev output/e2e_425/fasadsteget_dator_befintlig_0_5.png
  skrev output/e2e_425/fasadsteget_dator_befintlig_1_5.png
== iPhone 390x844 ==
  skrev output/e2e_425/fasadsteget_iphone_befintlig_utan_varde.png
  skrev output/e2e_425/fasadsteget_iphone_befintlig_0_5.png
  skrev output/e2e_425/fasadsteget_iphone_befintlig_1_5.png
```

Status: OK

## OF — tester, bilder och avslut

Alla krävda testfiler körs med lokal server (default-miljö): `tests/test_rattning_425.py tests/test_befintlig_skorsten_424.py tests/test_kontrollplan_facit_406.py tests/test_frontend_kontrakt.py tests/test_regelregister.py tests/test_dockerbild_422.py tests/test_docs_storlek.py`:

```
$ bash scripts/k.sh python3 -m pytest tests/test_rattning_425.py tests/test_befintlig_skorsten_424.py tests/test_kontrollplan_facit_406.py tests/test_frontend_kontrakt.py tests/test_regelregister.py tests/test_dockerbild_422.py tests/test_docs_storlek.py -q
62 passed, 6 warnings in 155.72s (0:02:35)
```

0 failed, 0 skipped.

`output/e2e_425/kontrollplan_befintlig_150dpi.png` renderad med PyMuPDF `get_pixmap(dpi=150)`. Rubrik 'Kontrollplan gällande Eldstad/rökkanal' + underrubrik BBR 2025-07-01, Fastighetsbeteckning 'Täby Lahäll 12:9' ifylld, Sökande/E-post/Telefon tomma, syftesruta, 'En kontrollplan ska utformas...'-mening, tabell med 7 facit-rader + ny rad 8 'Skorstenens höjd över tak kontrollerad på plats mot NVI 3000 | Skorstensfejartekniker | Besiktning och mätning | NVI 3000 och fasadritning' — inget 'sotare', ingen text över kolumngräns, texten bryts inom cellen. Fotnot om BFS, slutbeskedsdel, källrad.

De 6 fasadsteg-bilderna beskrivna med Read:
- **dator utan värde**: Pilot-ruta överst, rubrik 'Eldstad / rökkanal', stegmätare 1 (Fastighet done)–2 (Uppgifter done)–3 (Planritning done)–4 (Fasad AKTIV, blå ring)–5 (Handlingar). FASADRITNING-panel: Sadeltak vald takform-kort, Vägghöjd 2,7 m (standard), Taklutning 27° (standard), Nockhöjd 4,9 m (beräknad), fält 'SKORSTENENS HÖJD ÖVER TAKET VID SKORSTENEN (M)' tom, hjälptext 'Mät lodrätt från takytan intill skorstenen till mynningen.', 'Krav enligt NVI 3000: minst 1,0 m över taktäckningen (fall 1).', 'Avstånd cc skorsten–nock 0,18 m'. Höger: FÖRHANDSVISNING (fasadritning två fasader + planskiss), 'Skorstenen står där du placerade eldstaden Vardagsrum, bottenvåning'. Tillbaka + Handlingar-knapp.
- **dator 0,5**: Som ovan men värdet '0,5' i fältet och gul varning 'Skorstenen uppfyller inte NVI 3000 (minst 1,0 m över taktäckningen). Fråga kommunen om den godtar befintlig skorsten eller om den måste höjas.'.
- **dator 1,5**: Värdet '1,5' i fältet, ingen varning (uppfyller kravet).
- **iPhone utan värde/0,5/1,5**: Samma info i vertikal layout (en kolumn). Takform-korten i 2×2-grid. Förhandsvisning under formuläret. Stegmätaren horisontellt med alla 5 steg synliga, steg 4 aktiv.

Gemensamt för alla: 'Avstånd cc skorsten–nock 0,18 m' syns även i befintlig-läge (cc-raden visas trots att befintlig inte sneddras — ej ändrat i denna session; faller utanför specen).

Commit + push på main:

```
$ bash scripts/k.sh git add STATUS.md data/regler/kontrollplan_eldstad.json tests/test_rattning_425.py
$ bash scripts/k.sh git commit -m "425: kontrollplan rad 8 kontrollant blir Skorstensfejartekniker; bbox-test; riktigt flode for fasadsteg-bilder"
[main 2e27932] 425: kontrollplan rad 8 kontrollant blir Skorstensfejartekniker; bbox-test; riktigt flode for fasadsteg-bilder
 3 files changed, 354 insertions(+), 8 deletions(-)
 create mode 100644 tests/test_rattning_425.py
$ bash scripts/k.sh git push origin main
To https://github.com/MaxWallin/StartKlart.git
   6a1034c..2e27932  main -> main
$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs
$ bash scripts/k.sh bash scripts/server.sh stop
$ bash scripts/k.sh bash scripts/server.sh status
stoppad
$ bash scripts/k.sh lsof -i :8000 || echo "port 8000 fri"
port 8000 fri
$ bash scripts/k.sh python3 scripts/granska.py --session 425 --bas 6a1034c643e8958775efe53185bc082b4e5b72bd
SKREV /Users/max/StartKlart/output/granskning/425.md
```

Fallna kommandon (ur granska.py):
- 2026-11-06T15:34:25Z — python3 -c genererade kontrollplan utan att `output/e2e_425/` fanns; rättat med `mkdir -p` + ny körning.
- 2026-11-06T15:38:23Z — pytest bbox + kontrollant: första assertionen letade 'NVI 3000'+'kontrollerad' i samma span, men PyMuPDF delar upp dem; test omskrivet att leta 'kontrollerad på plats mot' och sedan samla spans på samma y.
- 2026-11-06T15:38:59Z + 15:43:12Z + 15:44:42Z + 15:45:05Z — real-flow Playwright-test föll fyra gånger under utveckling: (1) brand-card tappade `.active` när eldBrandSelect kördes via `evaluate` — fixat med `.locator().first.click()`; (2) `eldStep3Next` stoppade på vägg-fråga — fixat med `_eldSetInnervFinns('nej')`; (3) assertion läste `.wiz-panel.active` som matchade rivnings wp1 — fixat med id-lista. Efter rättningarna: 7 passed.

Status: OK

## Förslag

- `Avstånd cc skorsten–nock X,X m` visas i fasadsteget även vid `rokkanal_typ=befintlig`, trots att befintlig inte sneddras (A-punkt=0). Raden är därför missvisande för befintlig. Föreslår: dölj `#eld-cc-rad-wrap` i `_eldFasadVisaBefintligFalt()` när rokkanal=befintlig (speglar hur A-punkt redan döljs).
- `_oppna_steg4_befintlig` i `tests/test_befintlig_skorsten_424.py` tvingar fortfarande `eldp4f.className = 'wiz-panel active'` på panelen i stället för att gå genom Nasta-knapparna. Spec 425 ersätter visserligen de bilderna, men testerna 9a–9e i 424 kan vara skört. Föreslår: byt `_oppna_steg4_befintlig` till samma `_ga_till_steg4_riktigt` som i 425 (låt båda filerna dela hjälpfunktion i en ny `tests/_steg4_helpers.py` efter Maxs godkännande).
- 425:s Playwright-tester är nu beroende av `/fastighet/search` mot riktiga Lantmäteriet (LAHÄLL 12:9). Testerna hoppas över när server/credentials saknas, men LM-avbrott gör dem instabila i CI. Föreslår: en lokal fixture som mockar `/fastighet/search` med LAHÄLL 12:9-polygon (behåller riktiga Nasta-knappsflödet utan nätberoende).

HEAD lokalt: `2e279321d2274bf123d7be3b6b36d768fc14921a`
origin/main: `2e279321d2274bf123d7be3b6b36d768fc14921a`
VPS: ej kontrollerad.
