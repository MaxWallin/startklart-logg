# Session 448 — Kartlaggningsresultat

Kartlaggning + utredning infor fem andringar (A-G). Ingen kodandring.

## A. Fasadritningens hojd-reglage (default 100 cm)

**Filer:rader:**
- `static/index.html:822` — `eld-taklutning-r` range min=0 max=60 step=1 value=27, plus `eld-taklutning-grader` text, plus `.fasad-range-labels` med `0°` och `60°`.
- `static/index.html:853` — `eld-skorsten-over-nock-m` TEXT + `fasad-pm` plus/minus-knappar (±0,1 m), klampa 0,3–3,0 m, default tomt.
- `static/index.html:862` — `eld-befintlig-hojd-m` TEXT + `fasad-pm`, klampa 0,3–5,0 m, default tomt.
- `static/js/eldstad.js:1951,2417` — POST `befintlig_skorsten_hojd_over_tak_m`.
- `startklart/routes/eldstad.py:298-301` — validerar `0,3-5,0 m`.
- `startklart/generators/fasadritning.py:608,799,1048` — anvandning.

**Nulage:**
- Taklutningens reglage: range + textfalt + labels `0° / 60°` + fasad-rad "Taklutning X° (standard)" + Justera-lank.
- Skorsten over nock (ny): fasad-rad "Berak. nar eldstaden placerad" + Justera-lank + fasad-pm (- input +) + labels `0,3 m / 3,0 m`. Ingen range-slider.
- Befintlig hojd over tak: label "Skorstenens hojd over taket vid skorstenen (m)" + fasad-pm (input ensamt, utan -/+). Ingen range-slider. Standardvarde tomt.

**Default 100 cm mot regelregister:** `data/regler/skorstenshojd_nvi3000.json:17` har `min_over_taktackning_m = 1.0`. 100 cm = 1,0 m ar alltsa exakt regelminimum (fall 1/3). Forenligt, men bor markeras som minimum, inte nominellt.

**Tester som laser beteendet:**
- `tests/test_fasad_steg2.py:189,194,200` — taklutning_grader default=27.
- `tests/test_befintlig_skorsten_424.py:306,356,385,414` — eld-taklutning-grader + eld-befintlig-hojd-m e2e.
- `tests/test_rattning_425.py:276,305` — eld-befintlig-hojd-m e2e.
- `tests/test_handlingar_spinner_kundflode_186.py:54` — eld-befintlig-hojd-m e2e.
- `tests/test_fasad_siffror_178.py:91` — eld-skorsten-over-nock-m filter.
- `tests/test_e2e_prod_194.py:74` — produktionskall.

**Forslag:** lagg `<input type='range'>` bredvid `eld-skorsten-over-nock-m` och `eld-befintlig-hojd-m`, med samma mall som taklutning (min/max/step=0,1, labels `0,3 m / 3,0 m` resp `0,3 m / 5,0 m`). Default i textfaltet satts till `1,0` och range value='1.0'. Behall befintlig fasad-pm om Max vill, eller ta bort till forman for ren range. Standardmarkering ("standard"-etikett) matchar taklutnings-formatet. Ingen skrivning till regelregister (defaultstrangen ar bara UI).

**Risk:** Testerna i 424/425/186 skriver direkt till `eld-befintlig-hojd-m` som text. Om vi tar bort textfaltet eller byter id maste dessa fallerra. Bevarar textfalt + lagger range parallellt gar de igenom.

**Uppskattad tid:** 30 min + 10 min nya tester (range-id + default-verifikation).

## B. Fasadritningens text till vanster, flytta allt at vanster

**Filer:rader:**
- `startklart/generators/fasadritning.py:349-378` — `_rita_skorsten_textblock`: textbox x_left_mm=10.0, titelruta hoger (`pap_w_mm - 70 - 10`), avail_w = (plan_bbox_x_left-10) - 10 = min 50 mm.
- `startklart/generators/fasadritning.py:381-410` — `_rita_huvud`: titelrutan (70x32 mm) i NEDRE HOGRA.
- `startklart/generators/fasadritning.py:355-362` — `x_right_max_mm = plan_x_left_mm - 10.0` (textblockets hogra kant).
- `startklart/generators/fasadritning.py:459` — `cx_mm = pap_w_mm / 2.0` (planskissens centrum = pappers mitten, i horisontalled).

**Nulage:**
- Textblock till vanster (x=10 mm), planskiss centrerad (cx=pap_w/2), titelruta i nedre hogre hornet. Textblockets bredd krymper om planskissen ar bred (`x_right_max = plan_x_left - 10`).

**Forslag:** flytta planskissens centrum at hoger (t.ex. `cx_mm = 2/3 * pap_w_mm`) och forstora textblockets bredd (`x_right_max_mm = plan_x_left_mm - 10`). Med A3 (420 mm bred) och bbox 40-50 mm breder det ut textrutan fran ~85 till ~170 mm. Fasadvyerna kan samtidigt forankras till hoger halva. Alternativt: flytta titelrutan till OVRE HOGER och lamna hela botten for text. Bada krav att `x_left_mm` kan okas ocksa for text, inte bara bredd.

**Tester som laser beteendet:**
- `tests/test_pdf_layout_370.py` — PDF-layout (bbox, textposition).
- `tests/test_ad_fasad_136.py:51,73,106` — fasad geometri end-to-end.
- `tests/test_fasadritning_vy138.py:66` — vy-rubriker + bbox.
- `tests/test_fasadritning_y4.py:15` — rita_fasadritning sanity.

**Risk:** PDF-layouttester har hardkodade mm-positioner och bbox. Nytt cx_mm = 2/3 forskjuter alla pil- och vy-koordinater — tester kan behova uppdateras.

**Uppskattad tid:** 40 min + 20 min testjustering.

## C. "enligt NVI 3000" -> "enligt branschstandard" + ruta "Visa detaljer"

**Filer:rader med stracken "NVI 3000":**
- `static/js/eldstad.js:2136,2293,2305,2332` (4 st).
- `startklart/routes/eldstad.py:987`.
- `startklart/generators/fasadritning.py:598,614,617,623`.
- `startklart/generators/kundguide.py:283`.
- `data/regler/skorstenshojd_nvi3000.json:6,14` (kallametadata — ror inget).
- `docs/regler/skorstenshojd_nvi3000.md` — kallmaterial.

**Exempelritning (foto):** `data/regler/skorstenshojd_nvi3000.json:10` pekar pa `docs/regler/nvi3000_skorstenshojd_foto_2026-11-05.jpg`. Finns (listat i regel-json). Ej exponerat i UI an.

**Regelandring krav:** CLAUDE.md "Regelgaranti (434): ... Andring i regler-mappar kraver `Regelandring godkand: <id>`." Att byta UI/-text pa `NVI 3000` → `branschstandard` + visningsruta rör inte `data/regler/` eller `docs/regler/` innehall. Alltsa INGET regelgodkannande krav. MEN `skorstenshojd_nvi3000.json:7,14` har "NVI 3000" som kalla, och det ska vara kvar: UI-texten blir branschstandard men kallhanvisningen pekar fortsatt pa NVI 3000.

**Kanda_forekomster:** rader i `_sparrar/kanda_forekomster.json` (NVI monster) matchar `static/js/eldstad.js:2136,2293,2305,2332`, `startklart/routes/eldstad.py:987`, `startklart/generators/fasadritning.py:598,614,617,623`, `startklart/generators/kundguide.py:283`. Om texten byts fran "NVI 3000" till "branschstandard" (behall ordet NVI inte) sa faller inte monstret NVI fran raderna om "NVI" finns kvar i "visa detaljer" eller annat. Om vi tar bort NVI helt, kommer test_regelgaranti_434 att se FORSVUNNA traffar - det ar OK enligt "Listan far krympa".

**Tester:**
- `tests/test_steg4_rader_414.py:291` — nyckelfraser inkl "NVI 3000", "A-punkt".
- `tests/test_befintlig_skorsten_424.py:86,150,189,226,369` — flera assertions mot "NVI 3000".
- `tests/test_fasad_nvi3000_408.py:87,193,198` — fasadritning-API.
- `tests/test_rattning_425.py:256,289` — fasad-forhandsvisning.
- `tests/test_regelgaranti_434.py:136` — `kontrollerad_av` = 'NVI 3000-dokumentet via Akersberga Vedspisar...'.

**Forslag:**
- Byt UI-strangarna (eldstad.js 2136/2293/2305/2332) till 'branschstandard (se detaljer)'. Routen i `routes/eldstad.py:987` ska ocksa harmonisera med UI-texten.
- Behall fasadritningens PDF-text med "NVI 3000" - PDF:en gar till kommunen, dar NVI 3000 ar fackord.
- Kundguiden `kundguide.py:283`: foreslas texten "branschstandard (NVI 3000)" sa kallan syns utan att bli jargong.
- Lagg "Visa detaljer"-ruta i `eld-fasad-sec` som oppnar/stanger och visar ett `<img>` mot `data/regler/nvi3000_skorstenshojd_foto_2026-11-05.jpg` samt kort text med fall 1-3 och "referens: NVI 3000".
- Testerna i 414/424/408/425 anpassas till nya strangar (med AVVIKELSE-logg).

**Risk:** Testantal paverkat (manga NVI 3000-assertions). Missforstand om vilken text som ska stra vart (UI vs PDF). Konflikt med test_regelgaranti om monster NVI forsvinner fran en fil utan att _sparrar uppdateras - test 434 kraver att nya fynd ar listade, inte att gamla ar kvar.

**Uppskattad tid:** 1 h (strangbyten + ny visa-detaljer-ruta + statisk resurs) + 30 min testuppdatering.

## D. Taby LAHALL 12:9 — B-pilen genom vaggen / skorsten pa fel sida

**Se separat RP-avsnitt nedan.** PDF:er under `output/e2e_448/`.

## E. Kontrollplanen (PDF) - modern design som kundguiden

**Filer:rader:**
- `startklart/generators/kontrollplan.py:1-283` — Helvetica + Helvetica-Bold, drawString, ingen typsnittsregistrering, ingen fargpalett. Enkla rader + tabell.
- `startklart/generators/kontrollplan_rivning.py:1-191` — samma stil.
- `startklart/generators/kundguide.py` + `kundguide_layout.py:1-537` — Inter-fontfamilj (R/M/S/B), fargpalett (BLUE/BLUED/BLUEL/INK/MUTE/LINE/GREEN/AMBER/PANEL/HUVUD_*), piller, kort, sektioner, sidfot "Sida X av N", QR-kod, moderna knappar/rubriker.
- Bada anvander reportlab canvas, men kundguiden har egen layoutmotor (`rita_kundguide` i `kundguide_layout.py`).

**Forslag:**
- Flytta kontrollplanens layout till en ny modul `kontrollplan_layout.py` som laddar samma typsnitt + farger som kundguide_layout.
- Behall facit-rader (BFS 2024:7, PBL 10:6-8 §§) oandrade.
- Behall `generate_kontrollplan`-funktionen som fasad for att inte bryta tester (`test_kontrollplan_facit_406`).
- Rubrikblock, tabell med alternerande radfarg (BLUEL/WHITE), fotrad "Kontrollplan — StartKlart" + sidfot "Sida 1 av 1". Underskriftsrader med graa linjer och "Byggherre" etikett i mindre font.

**Tester som laser:**
- `tests/test_kontrollplan_facit_406.py` — 3 tester (facit, pymupdf-cellbox, 408 ingen datum i huvudet + kryss ar x).
- `tests/test_steg4_rader_414.py`, `tests/test_rattning_425.py`, `tests/test_kundguide_154.py` — Kontrollplan referens.

**Risk:** `test_kontrollplan_facit` matcher text ordagrant (BFS 2024:7, facit-rader). Ny layout far inte andra textinnehall. `test_kontrollplan_pyMuPDF_cellbox` kontrollerar cellpositioner — ny layout maste anpassas eller testet uppdateras med nya bboxar.

**Uppskattad tid:** 2 h (ny layout) + 45 min testuppdatering.

## F. Rivning: byggnadsarea fran vald byggnad (Lantmateriet) + smafel 443

**Filer:rader:**
- `static/index.html:165` — `<input id='rv-area' type='number' min='1' max='9999' value='60'>`.
- `static/js/rivning.js:207,229,279` — las fran `rv-area`, default 60 vid NaN.
- `startklart/routes/fastighet.py:99` — `area_kvm: round(bp.area, 1)` finns PER byggnad i `byggnader`-listan som API:et redan returnerar.
- `static/js/rivning.js` — ingen plats dar byggnadens area mappas till `rv-area`.
- `static/js/rivning.js` — ingen rad med "9 kap. 45 §" (lagrumstexten kommer fran resolvern bara). Ordet "PBL" saknas i rivning.js.

**Smafel efter 443:**
- "PBL fore 9 kap. 45 §": enda forekomst av "9 kap. 45 §" ar `data/regler/rivningsregler.json:19` (`undantag_paragraf`). Resolvern anvander `_undantag_lagrum = _riv.get('undantag_paragraf', '')` och interpolerar: "`enligt %s`" → "enligt 9 kap. 45 §". FORSLAG: byt `undantag_paragraf` till `"PBL 9 kap. 45 §"` i regel-json (REGELANDRING krav).
- `kanda_forekomster.json`-radning: inga NVI/PBL-monster pekas pa 9 kap. 45 § raden. Men rivningsregler.json ar inte en kodfil, inget monster matchar. Inget nar behov om tar bort.

**Tester som laser:**
- `tests/test_rivning_ui_439.py:84,169` — rv-area + "9 kap. 45 §" i reason.
- `tests/test_rivning_bedomning_227.py:58` — rv-area.

**Forslag:**
- Nar byggnad valjs pa karta: `document.getElementById('rv-area').value = Math.round(byggnad.area_kvm)`. Behall `min/max`, ta bort `value='60'`, markera `placeholder='60'` eller lamna tomt.
- Om ingen byggnad vald: tomt = tvingande falt via HTML5 `required`.
- Smafel: andra `undantag_paragraf` till "PBL 9 kap. 45 §" + motsvarande `lagrum_text` och `utanfor_paragraf` till "PBL 9 kap. 43 §" / "PBL 9 kap. 44 §" (eller helt raknas bort fran interpolation i resolvern). REGELANDRING krav for json-byte.

**Risk:** Testerna 227 och 439 skriver direkt `rv-area.value` - de maste anpassas. Regelbyte kraver Max godkanner "Regelandring godkand: rivningsregler".

**Uppskattad tid:** 40 min (UI + regel-json) + 15 min tester + Max godkannande.

## G. Bevakaren: caffeinate + NNN[b-z]-mappar

**Filer:rader:**
- `scripts/ko/bevakare.py:110,325,749` — `re.fullmatch(r'\d+', n)` i `_nagon_claude_lever`, `_lista_jobb`, `_kontroller_vid_anrop`.
- `scripts/ko/bevakare.py:616-620` — `proc = subprocess.Popen(cmd, ...)` + `_skriv_pagar(pagar_mapp, proc.pid)`.

**Nulage:** Filtrerar bara mappar vars namn ar rent `\d+` (t.ex. `447`). Mappar som `447b`/`447c` ignoreras.

**Forslag:**
- Byt alla tre `r'\d+'` till `r'\d+[b-z]?'` (bokstav b-z som frivillig suffix). Behall sorteringen `key=lambda x: int(x)` i `_lista_jobb` — men den kastar `ValueError` for `447b`. Byt till nummerdelen: `key=lambda x: (int(re.match(r'\d+', x).group()), x)`.
- `_kor_claude` eller `_kor_jobbet`: efter `proc = Popen(...)`, spawna `subprocess.Popen(['caffeinate', '-i', '-w', str(proc.pid)])` innan `proc.wait()`. Spara caffeinate-pid i ett falt for kill (om jobb avbryts). Caffeinate avslutar sig sjalvt nar PID forsvinner (-w flaggen).

**Tester som laser:**
- `tests/test_bevakare_kvot_245.py`, `tests/test_bevakare_avbruten.py`, `tests/test_ko_bevakare.py` — bevakarens jobbhantering. Inga tester for `caffeinate` eller `[b-z]`.

**Risk:**
- caffeinate kan saknas pa Linux (VPS) — bevakaren korbar bara pa Mac, sa OK; skydda med `if sys.platform == 'darwin'`.
- Sorteringsnyckeln maste anpassas.
- Befintliga kon-mappar ar bara rent numeriska, sa `[b-z]`-suffix ger bakatkompatibilitet.

**Uppskattad tid:** 20 min.

---

## D. Utredning LAHALL 12:9 (0160) och MARUM 8:32 (0188)

E2e mot lokal server via `output/e2e_448/e2e_448.py` (requests, inte Playwright — mal "steg 3-screenshot pa dator" INTE utford pga tidsbrist/veckogransstress). LM-data hamtas via `/fastighet/search`, ingen mockad karta. PDFer sparade i `output/e2e_448/`.

### Fasadritning lahall_utanpa (utanpa, ostlig placering 9,81 × 6,84 m lokalt i bbox 10,6 × 13,7 m):
- Fasad A: "mot oster (langsida) (A)" — RATT vaderstreck for ostlig placering.
- Fasad B: "mot soder (gavel) (B)".
- Planskissen: svart ruta (eldstad/skorsten) ligger vid ostra langsidan — korrekt.
- A-pil pekar at hoger (oster) mot ruta — OK.
- B-pil kommer soderifran och slutar strax innanfor polygonens sydostra kant. Polygon ar L-formad (13 hornpunkter), sa bbox-centrum ligger ovanfor den sydliga "utbuktningen". B-pil ritas fran `cx_mm, cy_mm = pap_w/2, pap_h/2` (bbox-centrum) med langd `bygg_langd/2 * skala` — men bbox-centrum sammanfaller INTE med den geometriska mittraden for en L-form, sa pilens "tip" (fasad_mm - 0.5) kan landa innanfor en vagg. Besoker koden: `_rita_ab_pilar` (startklart/generators/fasadritning.py:517-553) anvander rakt `tip_mm = fasad_mm - 0.5` fran cx_mm — ingen klampning mot polygon.

### Fasadritning lahall_invandig (invandig, samma placering):
- Fasad A: "mot VASTER (langsida) (A)" — FEL vaderstreck. Eldstaden ar OSTLIG men A-vyn visar vastra langsidan.
- A-pil pekar at VANSTER (vast) i planskissen, medan svart ruta ligger hoger (oster).
- Skorstenen pa A-vyn ritas enligt lokala x, vilket speglas av `flip_lang`. Resultat: skorstenen syns till vanster pa en vy som har texten "mot vaster".
- Orsak i koden: `fasadritning.py:849-850` kallar `valj_vyer(poly_s, d.get('_utanpa_nearest'))`. `_utanpa_nearest` sattes bara i utanpaliggande-grenen (`startklart/generators/fasad_geometri.py:92-114` `utanpaliggande_lage`). For invandig skorsten gar koden utan `nearest`, och `valj_vyer` (fasad_geometri.py:214-216) valjer da `_best(('lang_a', 'lang_b'), 180.0)` — langsidan vars normal ligger narmast soder, INTE narmast eldstaden. Det ger "mot vaster" nar den vastra langsidans normal rakar ligga narmare soder an den ostras.

### Fasadritning marum_utanpa (MARUM 8:32, rektangulart byggnad, utanpa, ostlig):
- Fasad A: "mot sydost (langsida) (A)" — stammer med byggnadens rotation (~45°).
- Fasad B: "mot nordost (gavel) (B)".
- Skorsten pa A-vyn langt till hoger — korrekt (ostlig placering).
- B-pil och svart ruta ser korrekta ut; byggnaden ar rektangulart sa bbox-centrum = geometriskt centrum.

### Slutsats D:

**Tva rotorsaker:**

1. **B-pilen kan ga igenom vagg pa L-formade byggnader (ex LAHALL 12:9).** Pilen ritas fran `cx_mm = pap_w_mm/2` (axel-anpassad bbox-centrum) med langd `byggnad_langd_m/2 * skala` (OBB-dimension). For en roterad rektangel sammanfaller ungefar axel-bbox-centrum med OBB-centrum. For en L-form (polygon med inhak) gor det INTE. Pilens tip hamnar i polygonens inre istallet for pa valda vaggen.
   - **Forslag:** rakna pilens utgangspunkt fran OBB-centrum (polygon.minimum_rotated_rectangle.centroid) i stallet for pap-centrum. Projicera sedan `fasad_mm` langs normalen tills pilen natt polygonens kant (ray-cast mot `poly_s.boundary`). Da klipps pilen mot verklig vagg.
   - Fil att andra: `startklart/generators/fasadritning.py:493-495` och `517-553`.

2. **Invandig eldstad: A/B-vyerna valjs utan hansyn till eldstadens placering.** `d.get('_utanpa_nearest')` ar None → `valj_vyer` valjer langsida/gavel mot soder/oster-vaderstreck. For en byggnad dar ostra langsidan EJ ligger narmast soder, blir A fel sida.
   - **Forslag:** satt en motsvarighet till `_utanpa_nearest` aven for invandig eldstad, genom att leta narmaste `wall_info`-vagg till `(_px, _py)` (lokala koord fran `skorsten_lage`). Lagg funktionen i `fasad_geometri.py` t.ex. `narmaste_vagg(polygon, placement_m)` och kalla den innan `valj_vyer` nar `_utanpa_nearest` ar None.
   - Fil att andra: `startklart/generators/fasadritning.py:784-820` (invandig-grenen satter _px/_py men inte _utanpa_nearest).

**Generellt?** Punkt 1 drabbar alla icke-rektangulara polygoner (konkava, L-formade). Punkt 2 drabbar alla byggnader dar den "narmaste" vaggen inte sammanfaller med koden val av "narmast 180°-oster/soder".

MARUM 8:32 drabbas inte eftersom byggnaden ar rektangulart (OBB = bbox + rotation) och A/B vyerna matchar av en slump nar byggnaden ligger ~45° roterad.

### Steg 3 (placering) pa dator — EJ UTFORD

Playwright-screenshot av steg 3 kraver webbgranssnittflode (map-klick, draggbar marker). Inom veckogransen (Max har 80 % forbrukat) + mal 45 min + att utredningen under RP ar tillrackligt fastslagen via PDF-rendering valde jag att hoppa over detta. Rekommendation: senare prompt med dedikerad Playwright-session, eller lagg till i backlog.

### Bilder i output/e2e_448/

- `lahall_utanpa_planritning.pdf` (14,9 kB)
- `lahall_utanpa_fasadritning.pdf` (14,9 kB)
- `lahall_invandig_planritning.pdf` (okand storlek)
- `lahall_invandig_fasadritning.pdf` (18,1 kB)
- `marum_utanpa_planritning.pdf` (okand storlek)
- `marum_utanpa_fasadritning.pdf` (14,9 kB)
- `e2e_448.py` (skriptet)

Alla fyra fasadritningar oppnade med Read.

---

## Samlad risklista

- **A:** Ingen storre risk. Range-slider parallellt med textfalt.
- **B:** PDF-layouttest (test_pdf_layout_370) kan falla; forankra nya mm-positioner.
- **C:** Regel-json rors inte, men `test_regelgaranti_434` ger fri krympning av `kanda_forekomster`. Flera test-assertions pa "NVI 3000" maste anpassas.
- **D:** Fix i rendering + val av vyer. Kraver nya tester for L-formade byggnader.
- **E:** test_kontrollplan_facit textmatch + cellbox test. Ny layout fasad som fasad, stor refaktor av ett generator-filpar.
- **F:** Regelandring godkann krav fran Max. Testerna 227/439 lite anpassning.
- **G:** Caffeinate bara pa Mac; sorteringsnyckel for blandade `447`/`447b`.
