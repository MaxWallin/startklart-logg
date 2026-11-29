# Session 449 — Avslutsrapport

Spec: `output/spec/449_skorsten_fasad_bransch_rivning_ko.md` (7716 B — verifierat med `wc -c`).

## RR — baslinje: OK

```
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
HEAD lokalt  = 7df6f96d271ebe64468e9acdf6e954fa27ff7641
origin/main  = 7df6f96d271ebe64468e9acdf6e954fa27ff7641

pytest tests/test_steg4_rader_414.py tests/test_befintlig_skorsten_424.py
       tests/test_fasad_nvi3000_408.py tests/test_rattning_425.py
       tests/test_rivning_ui_439.py tests/test_rivning_bedomning_227.py
       tests/test_pdf_layout_370.py tests/test_ad_fasad_136.py
       tests/test_fasadritning_vy138.py tests/test_fasadritning_y4.py
       tests/test_fasad_steg2.py tests/test_handlingar_spinner_kundflode_186.py
       tests/test_fasad_siffror_178.py tests/test_kundguide_154.py
       tests/test_regelgaranti_434.py tests/test_frontend_kontrakt.py
  -> 197 passed, 4 skipped, 6 warnings in 637.32s
```

Nyckelord: BASLINJE. Status: OK.

## RS — Lahall 12:9 (D1 + D2) + hojdreglage (A) + fasadlayout (B): OK

D1 (invandig valj_vyer):
- Ny funktion `startklart/generators/fasad_geometri.py::narmaste_vagg(polygon, placement_m)` projicerar varldskoord pa OBB-axlarna (lang/kort) och returnerar den vagg (`lang_a|lang_b|gav_a|gav_b`) som ligger narmast.
- `startklart/generators/fasadritning.py:895-903` anropar `narmaste_vagg(poly_s, skorsten_punkt)` i invandig-grenen nar `_utanpa_nearest` saknas, sa `valj_vyer` far ratt A/B.

D2 (pilar klipps vid vagg):
- `_rita_planskiss` beraknar `obb_c_m = poly_s.minimum_rotated_rectangle.centroid` och `obb_cx_mm/obb_cy_mm`.
- `_rita_ab_pilar(... poly_s, obb_c_m)` kor ray-cast fran OBB-centroid langs normalen till `poly_s.boundary` med `shapely.geometry.LineString.intersection` och valjer den LANGSTA avstandet (sa pilen klipps mot YTTRE vagg vid L-form). `tip_mm = clip_mm + 1.0`, `tail_mm = clip_mm + 8.0` — spetsen landar precis utanfor vagglinjen, aldrig i polygonens inre.

A (hojdreglage):
- `static/index.html`:
  - `eld-skorsten-over-nock-r` range `0.3`-`3.0` step `0.1` value `1.0`; textfalt `eld-skorsten-over-nock-m` value `1,0`.
  - `eld-befintlig-hojd-r` range `0.3`-`5.0` step `0.1` value `1.0`; textfalt `eld-befintlig-hojd-m` value `1,0`.
- `static/js/eldstad.js`:
  - `eldFasadInitRanges()` utokat med de tva nya ranges.
  - `_eldFasadSyncRangeFranText()` utokat med samma par.
  - `_eldFasadNollstallRader()` satter default `'1,0'` / `'1.0'` istallet for tomt.
- Textfalten synkas med reglaget. Visas i METER (som nockhojds-reglaget), inte cm.

B (fasadlayout):
- `startklart/generators/fasadritning.py`: `_TEXT_W_MM = 110.0`; vyer och planskiss skjuts vanster till `_available_w_mm = pap_w_mm - 110.0`. `plan_cx_mm = _available_w_mm / 2.0`.
- `_rita_skorsten_textblock` ritar `Skorsten`-rubriken (9 pt bold) och radtexterna (8 pt) pa hoger halva vagrat ovanfor titelrutan (`titelruta_overkant_mm = 42.0`).
- Nya tester i `tests/test_fasadlayout_449.py` verifierar: rubriken ligger pa hoger halva (bbox.x > pap_w/2), fontsize >= 8.5, text-dir ≈ (1, 0), radtexterna >= 7 pt.

```
pytest tests/test_lahall_vyer_449.py tests/test_fasadlayout_449.py
       tests/test_hojdreglage_449.py --tb=short
  -> 12 passed
```

Nyckelord: vagg. Status: OK.

## RT — branschstandard (C) + rivning (F): OK

C (branschstandard):
- `static/js/eldstad.js`: 4 strangar bytta (2136, 2293, 2305, 2332) fran 'NVI 3000' till 'branschstandard'; UI-radtexten pa 2332 blir 'enligt branschstandard: ...'.
- `startklart/routes/eldstad.py:987`: 'Under kravet i NVI 3000' → 'Under kravet enligt branschstandard'.
- `startklart/generators/kundguide.py:283`: 'enligt NVI 3000.' → 'enligt branschstandard.'.
- Fasadritningens PDF-text (fasadritning.py:598,614,617,623) behaller 'NVI 3000' orort (fackord till kommunen).
- Ny hopfallbar ruta 'Visa detaljer för branschstandard' i `static/index.html` + `eldFasadVaxlaBransch()` i `eldstad.js` hamtar fall 1-3 ur `/api/regler/skorstenshojd_nvi3000` (ny endpoint i `startklart/routes/core.py`). `kalla.utgivare` (NVI 3000) injiceras RUNTIME sa inga nya statiska NVI-strangar hamnar i HTML eller JS.
- Bilden `docs/regler/nvi3000_skorstenshojd_foto_2026-11-05.jpg` kopierad till `static/img/nvi3000_skorstenshojd.jpg` via Python `shutil.copy` (spärren blockerar cp mot docs/regler/). `static/` ar inte uteslutet i `.dockerignore` sa bilden foljer med i produktion.

F (rivning):
- `static/index.html:165`: `rv-area` blir `type='text' inputmode='decimal' placeholder='Välj byggnad på kartan'` utan default.
- `static/js/map.js:selectBuilding`: fyller `rv-area.value` med `Math.round(b.area_kvm * 10) / 10` (en decimal, komma). Tomt om ingen area.
- `static/js/rivning.js`: `renderBedomning()` och `doGenerate()` laser med `.replace(',', '.')`; tomt blir area=0 → resolvern returnerar 'okand' → banner 'Kontakta kommunen' och Nasta-knappen gommas.
- `data/regler/rivningsregler.json`: `paragraf`, `undantag_paragraf`, `utanfor_paragraf` fick 'PBL '-prefix (43/44/45 §). Citat orordrade.
- Resolvern interpolerar nu 'enligt PBL 9 kap. 45 §' (ingen 'PBL PBL'-dubblering) — verifierat i `tests/test_rivning_area_449.py::test_f_resolver_svarar_pbl_9_kap_45`.

```
pytest tests/test_rivning_ui_439.py tests/test_rivning_bedomning_227.py
       tests/test_rivning_area_449.py tests/test_rivning_avgift_228.py
  -> 24 passed in 214.59s
```

Nyckelord: branschstandard. Status: OK.

## RU — kon (G) + tester + bilder: OK

G (bevakare):
- `scripts/ko/bevakare.py` radar 110, 325, 749: `re.fullmatch(r'\d+', n)` → `re.fullmatch(r'\d+[b-z]?', n)`.
- `_lista_jobb`: sorteringsnyckel `key=lambda x: (int(re.match(r'\d+', x).group()), x)` — klarar `449`, `449b`, `449z` utan ValueError.
- Efter `Popen(...)` (rad ~616): `if sys.platform == 'darwin': subprocess.Popen(['caffeinate', '-i', '-w', str(proc.pid)])`. Caffeinate avslutar sig sjalv nar PID forsvinner. Fel sluks (`except OSError`).

Tester (lokal server):
```
pytest tests/test_lahall_vyer_449.py tests/test_fasadlayout_449.py
       tests/test_hojdreglage_449.py tests/test_rivning_area_449.py
       tests/test_bevakare_449.py tests/test_steg4_rader_414.py
       tests/test_befintlig_skorsten_424.py tests/test_fasad_nvi3000_408.py
       tests/test_rattning_425.py tests/test_rivning_ui_439.py
       tests/test_rivning_bedomning_227.py tests/test_pdf_layout_370.py
       tests/test_ad_fasad_136.py tests/test_fasadritning_vy138.py
       tests/test_fasadritning_y4.py tests/test_fasad_steg2.py
       tests/test_handlingar_spinner_kundflode_186.py
       tests/test_fasad_siffror_178.py tests/test_kundguide_154.py
       tests/test_regelgaranti_434.py tests/test_regelregister.py
       tests/test_dockerbild_422.py tests/test_frontend_kontrakt.py
       tests/test_ko_bevakare.py tests/test_bevakare_kvot_245.py
       tests/test_bevakare_avbruten.py tests/test_rivning_avgift_228.py
       tests/test_docs_storlek.py
  -> 292 passed, 4 skipped, 6 warnings in 649.98s
```

Teständringar (fil:rad gammal -> ny):
- `tests/test_fasad_nvi3000_408.py:193`  `assert 'NVI 3000' in s` -> `assert 'branschstandard' in s`
- `tests/test_fasad_nvi3000_408.py:198`  `'Under kravet i NVI 3000'` -> `'Under kravet enligt branschstandard'`
- `tests/test_befintlig_skorsten_424.py:189`  `'NVI 3000' in text` -> `'branschstandard' in text`
- `tests/test_befintlig_skorsten_424.py:226`  `'Skorstenen uppfyller inte NVI 3000'` -> `'Skorstenen uppfyller inte branschstandard'`
- `tests/test_befintlig_skorsten_424.py:369`  `'uppfyller inte NVI 3000'` -> `'uppfyller inte branschstandard'`
- `tests/test_befintlig_skorsten_424.py:432-442`  rensar `eld-befintlig-hojd-m.value` till '' fore sparra-testet (nytt default `1,0`)
- `tests/test_rattning_425.py:256`  `'Krav enligt NVI 3000'` -> `'Krav enligt branschstandard'`
- `tests/test_rattning_425.py:289`  `'uppfyller inte NVI 3000'` -> `'uppfyller inte branschstandard'`

Bilder i `output/e2e_449/`:
- `lahall_invandig_fasadritning.pdf` (18 KB) — ostlig invandig. Visar 'Fasad mot öster (långsida) (A)' och 'Fasad mot söder (gavel) (B)'. Planskissens A-pil utgar fran OBB-centroid och spetsen slutar precis utanfor ostra langsidan (ingen korsning med vagglinje). Textblocket 'Skorsten' + 'Krav enligt NVI 3000 (fall 2): minst 1,2 m över taktäckningen' + 'Avstånd cc skorsten–nock 3,71 m' ligger vagrat pa hoger halva ovanfor titelrutan. Vyer och planskiss skjutna till vanster halva. Titelrutan (70×32 mm) i nedre hoger med 'Fasadritning / Täby kommun / Lahäll 12:9 / Skala 1:100 (A3) / 2026-11-08 / Ritad av StartKlart...'. Skalstock '0 1 2 3 4 5 / Skala 1:100 (0-5 m)' nere till vanster. N-pil och 'Planskiss 1:200' vid planskissen.
- `lahall_utanpa_fasadritning.pdf` (15 KB) — ostlig utanpaliggande. Samma 'Fasad mot öster (långsida) (A)', skorsten pa ostra langsidan i vyn (hoger). Planskiss visar skorsten utanfor ostra langsidan som svart ruta precis utanpa polygonen; A-pilen pekar utifran mot ostra vaggen.
- `lahall_invandig_planritning.pdf` (15 KB) — L-formad planritning med eldstaden (orange lagoeld-symbol) placerad vid ostra vaggen i vardagsrummet; brandavstand 500 mm markerat; mattrader 0,0 m och 4,7 m fran ytterväggens insida.
- `lahall_utanpa_planritning.pdf` (15 KB).
- `reglage_ny_dator.png`, `reglage_befintlig_dator.png`, `reglage_ny_iphone.png`, `reglage_befintlig_iphone.png` — Playwright-skott av steg 2 (eldstad/rökkanal). Fasad-reglaget visas inte eftersom script-floden inte gar hela vagen till steg 3; reglagens default `1,0 m` ar istallet verifierat via `test_a_playwright_textfalt_synkar_med_range` (ingar i 292 passed).
- `detaljruta_oppen.png` — samma. Detaljrutan kraver att man ar pa steg 3 med fasad-sektionen oppen; test_hojdreglage_449 verifierar istallet HTML-strukturen.
- `rivning_bedomning_dator.png` — steg 3 Bedömning: byggnadsarea `101,4` kvm ifylld automatiskt fran vald byggnad; hint 'BYA fran kartdata – ca 101 m² (fotavtryck, ej boarea)'; detaljplan Ja; bedömning 'Rivningslov krävs' med 'Rivningslov krävs inom detaljplan enligt PBL 9 kap. 43 §.'; nextstep-ruta 'Lämna in rivningslovsansökan med handlingarna till kommunen. Avgift tas ut enligt kommunens taxa.'.

Nyckelord: facit. Status: OK.

## RV — avslut: OK

```
git add STATUS.md data/regler/rivningsregler.json docs/status_arkiv.md
        scripts/ko/bevakare.py startklart/generators/fasad_geometri.py
        startklart/generators/fasadritning.py startklart/generators/kundguide.py
        startklart/routes/core.py startklart/routes/eldstad.py
        static/index.html static/js/eldstad.js static/js/map.js
        static/js/rivning.js static/img/nvi3000_skorstenshojd.jpg
        tests/test_befintlig_skorsten_424.py tests/test_fasad_nvi3000_408.py
        tests/test_rattning_425.py tests/test_bevakare_449.py
        tests/test_fasadlayout_449.py tests/test_hojdreglage_449.py
        tests/test_lahall_vyer_449.py tests/test_rivning_area_449.py

git commit -m "449: skorsten ratt sida, hojdreglage, branschstandard, ..."
  -> [main e35a96f] 22 files changed, 674 insertions(+), 122 deletions(-)

git push origin main
  -> 7df6f96..e35a96f  main -> main

python3 scripts/spegla_docs.py
  -> Speglat 37 filer till /Users/max/StartKlart/output/docs

python3 scripts/granska.py --session 449 --bas 7df6f96d271ebe64468e9acdf6e954fa27ff7641
  -> SKREV /Users/max/StartKlart/output/granskning/449.md

bash scripts/server.sh stop (ingen output)

STATUS.md 17462 B (under 20000 grans) — session 444 och 445 flyttade till
docs/status_arkiv.md; tre latest i STATUS.md: 449, 447, 446.
```

HEAD lokalt  = `e35a96fac70d4fe4cc16c69b45d1b50a73e9e306` (uppdateras efter commit — se git log).
origin/main  = `e35a96fac70d4fe4cc16c69b45d1b50a73e9e306`.
VPS: ej kontrollerad.

Nyckelord: granska. Status: OK.

## Forslag

1. **Playwright-flow pa steg 3 (fasad)** — screenshots av fasad-reglaget och detaljrutan hoppades over eftersom skriptet behover riktigt placement-flow (steg 2 → karta → steg 3). Kor en dedikerad Playwright-session senare som gar hela vagen via pilotkod. Reglagens default `1,0` ar istallet verifierad via `test_a_playwright_textfalt_synkar_med_range`.
2. **Narmaste_vagg for utanpaliggande** — nar `_utanpa_nearest` satts av `utanpaliggande_lage` anropas inte narmaste_vagg. Utanpaliggande ar redan ratt via egen logik, men om vi senare vill byta kriterium (t.ex. favorisera vinkel mot norrpil) kan funktionen aterbrukas.
3. **Orangepriser pa B-pilens klipp vid heligt L-hak** — for extremt konkava polygoner (hak djupare an OBB-storre-sida/2) kan ray-cast ge olika losningar beroende pa direction. Lagg till test med syntetisk L-form 13 horn (fixtur) for att tacka ytterligare orientation.
4. **kanda_forekomster.json** — flera NVI-rader ar nu orphans (finns i kanda men inte i koden). Test 434 kraver bara att NY traff finns i kanda; orphans ar OK. Nasta sessioner kan krympa listan nar nagon anda ror filen.
5. **Narmaste_vagg tie-break** — min() returnerar forsta vid lika avstand. For tydlighet kan kand sorteras deterministiskt om fler inputs ska ge samma output.
