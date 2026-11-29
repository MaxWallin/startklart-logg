# Designsystem och canvas-ritningar i webbgränssnittet

> Flyttat ordagrant ur CLAUDE.md i session 100. Läses vid behov, se Referensfiler i CLAUDE.md.

## Designsystem (`static/css/main.css`)

Uppdaterat 2026-09-30. Palett: `--blue: #15527D`, `--blue-d: #0E3F63`, `--blue-light: #EEF3F8`. Komponenter: `.warn-box` (amber), `.danger-box` (röd), `.extra` (hopfällbar `<details>`-sektion med `<summary>` + `.extra-body`). HTML-filen är UTF-8 — använd faktiska å/ä/ö i visningstext (labels, rubriker, placeholders, option-texter). Rör inte klassnamn eller id:n i JS/HTML när du ändrar CSS.

**Segment-komponent** (`.seg` / `.seg-btn`): ersätter select/radio för flervalsfält med begränsad lista. HTML: `<div class='seg' id='<id>'>` med `<button class='seg-btn' type='button' data-value='<v>'>` — `type='button'` är obligatoriskt (implicit `type='submit'` triggar form-submit och blockerar click-handlers). JS: `segInit(id, onChange)` registrerar click-handlers och ArrowLeft/Right-tangentnavigering; `segGet(id)` returnerar `data-value` för aktiv knapp; `segSet(id, value)` sätter aktiv knapp programmatiskt (uppdaterar även `aria-pressed`); `segDisable(id, bool)` inaktiverar/aktiverar alla knappar. Guard (`c._segInit`) sätts per container i `segInit()` — anropa `segInit` för varje container utan globala guards. Alla funktioner i `static/js/ui.js`. Används för: åtgärd (`eld-atgard`), antal våningar (`eld-antal-van`), rökrörsdimension (`eld-rokror-seg`).

**Varumärkeskort** (`.brand-grid` / `.brand-card`): ersätter varumärkes-dropdown med klickbara kort. Populeras dynamiskt av `eldLaddaVarumarken()` i `eldstad.js`. Sista kortet är alltid "Annan tillverkare" (`.brand-card-annan`, klass `dashed`) som anropar `eldManualMode()`. Valt kort markeras med `.active`-klass. `eldBrandSelect(varumarke, btn)` hanterar val + laddar modeller.

## Canvas-arkitektur (interaktiva ritningar)

Två canvas-baserade verktyg i `static/index.html`:

**Eldstad (`#eld-canvas`)** — klick-placering:
- SWEREF-koordinater skickas från server som `coords_sweref` i search-svaret (per byggnad, bara `on_property`-byggnader)
- `eldLocalCoords`: polygon normaliserad till lokal origo (meter) via `sw[i] - bbox_min`
- Canvas Y är nedåt; `eldFromCanvas()` inverterar: `y_m = eldBH - (cy - eldOffY) / eldScale`
- Klick → `eldFromCanvas()` → lokala meter-koordinater (samma origo som bbox_min) → skickas som `placement_x/y` till `/api/generate/eldstad`
- Routen beräknar SWEREF: `dot_x = target_poly.bounds[0] + placement_x`, `dot_y = target_poly.bounds[1] + placement_y`
- `generate_situationsplan(..., placement_m=(placement_x, placement_y))` plottar röd punkt på korrekt SWEREF-position
- `generate_planritning_inomhus(..., object_pos_m=(placement_x, placement_y))` ritar eldstad i lokal coords (generator normaliserar polygon med samma `bounds[0/1]`)
- `placement_x/y` är **villkorligt obligatoriska** — routen returnerar 400 om de saknas *och* en byggnad hittades på fastigheten (`target_poly is not None`); om ingen byggnad finns i LM-data: placement ignoreras, planritning_inomhus hoppas över, warning + extra\_notes skickas; `eld-btn-gen` disabled tills canvas-klick sker *när byggnadsdata finns*; om ingen byggnadsdata → knapp enabled direkt + `#eld-no-bldg-hint` visas
- **Placement valideras serverside:** `dot = Point(target_poly.bounds[0]+x, target_poly.bounds[1]+y)`; om inte `target_poly.buffer(0.5).contains(dot)` → 400 "Placeringen ligger utanför byggnaden". Buffer 0.5 m tolererar GPS-/klick-avvikelse nära kanten. `building_lat/lon` skickas alltid i `fd.append` när en byggnad är vald (guard `cvSel.options[cvSel.selectedIndex]` istf `options.length > 0`).

**Solceller (`#sol-canvas`)** — drag-and-drop:
- `solPanels[]`: array av `{id, x, y, w, h, sel}` i meter från lokal origo
- `solClamp()`: begränsar till byggnadsytan (hela, båda takhalvorna)
- `solSnapPos()`: 20mm gridsnap + panelkantsnap (tröskelvärde `SOL_SNAP_EDGE_T = 0.08 m`)
- `solAutoLayout()`: genererar initial grid per takfall/taktyp
- Panel-positioner skickas som `panel_positions` till `/api/generate/solceller`; servern kör `layout_panels()` som fallback om listan saknas
- Nocklinje visas som visuell referens men blockerar **inte** placering

## Pilotkod (admin-hash)

`startklart/config/pilotadmin.json` innehåller sha256-hashar för adminkoder. Hashen görs på den **normaliserade** koden (`pilotkod_store.normalisera`: gemener, utan mellanslag/bindestreck/understreck, å/ä/ö→a/o) eftersom `admin_cookie_varde_fran_kod` hashar den normaliserade koden vid inloggning. Generera en hash för en ny adminkod: `echo -n 'DIN-KOD' | python3 scripts/pilotkod.py admin-hash` — kommandot ekar aldrig koden, bara hashen skrivs ut.

## Pilotinformation i `view-cats`

Första vyn (`#view-cats`) i `static/index.html` visar en ruta `#pilot-info` överst, före `.hero` och kategorigriden. Bakgrund `var(--blue-light)`, kantlinje `var(--blue-mid)`, rubriktext `Pilot` i `var(--blue)`. Rubriken och brödtexten är ordagranna och ändras inte utan att testet i `tests/test_frontend_pilot_j4.py` justeras. Rutan ska rymmas utan att rulla i 1280×800 och 390×844 och går inte att stänga.

## Pilotrutan i kundflödet (session 140)

Under `KUNDFLODE=1` visas pilotrutan på alla fyra steg i kundflödet (`#view-eldstad`). HTML: `<div id='eld-pilot-info'>` ligger direkt efter `#eld-back-btn` i `view-eldstad` och är därmed synlig över samtliga `.wiz-panel`. Default: `class='hidden'`. Max godkända text (2026-10-12 20:55) står ordagrant i HTML:en i UTF-8 och får inte ändras med ett tecken: `Du är en del av piloten för StartKlart. Under piloten tar vi fram alla handlingar som behövs till din anmälan, och du skickar själv in den till kommunen. Efter piloten blir StartKlart ombud: din installatör skapar och följer då anmälan här åt dig.`. `eldKundflodeSidtexter()` tar bort `hidden` när `/api/mejl/status.kundflode=true` och kopierar texten även till `#pilot-info p` på `view-cats` (ersätter dagens pilotruta i kundflödet). Montörsflödet (`KUNDFLODE=0`) oförändrat: `eld-pilot-info` förblir dold och `#pilot-info` behåller `Under piloten skickar kunden själv in...`. Stil följer befintliga `#pilot-info`-rutans inline-stil (`var(--blue-light)` + `var(--blue-mid)`) — ingen ny färg. Rutan rymms utan sidledes rullning i 390 px. Tester: `tests/test_ag2_pilotrutan.py`.

## Installatör-kortet i steg 2 under KUNDFLODE=1 (session 151)

Vid `KUNDFLODE=1` byter kortet rubrik från `Entreprenör *` till `Installatör` och Kontaktperson/Telefon tappar sin asterisk och får placeholder `Valfritt`. Företagsnamnet är fortsatt obligatoriskt. HTML-labels har id (`eld-montor-section-label`, `eld-montor-namn-label`, `eld-montor-telefon-label`). JS-funktionen `_eldSetMontorValfria(aktiv)` i `static/js/eldstad.js` sätter texterna och placeholders och anropas från `eldKundflodeApplyFalt`. Serverns validering i `/api/generate/eldstad` (`startklart/routes/eldstad.py:582-589`) kräver bara `montor_firma` när `KUNDFLODE=1`; `KUNDFLODE=0` kräver fortsatt firma, namn och telefon. När kontaktperson och telefon saknas renderas kundguiden utan Frågor-rutan och fältet `Vem/vilket företag som installerar` innehåller bara firmanamnet (ingen `(None)`-parentes). Kundguidens Bra att veta säger då `Vänta med installationen tills du fått startbesked.` i stället för `Skicka startbeskedet vidare till <firma>.` och pillerraden `Du behöver eget BankID`. En ny ruta `Efter startbeskedet` med fem numrerade punkter läggs efter `Bra att veta` i KUNDFLODE=1. Tester: `tests/test_kundflode_installator.py`.

## KUNDFLODE i steg 2 (session 124)

`KUNDFLODE=1` döljer utvalda fält i steg 2. Fälten tas inte bort ur koden — de får bara `display:none` via JS-funktionerna `eldKundflodeApplyFalt(kommun_kod)` (kommunberoende) och `eldKundflodeApplyRegister(modelFranRegister, harRokrorIRegister)` (registerberoende). Hur `_KUNDFLODE` hämtas: `fetch('/api/mejl/status')` returnerar `kundflode:true` när `KUNDFLODE=1` i miljön.

Alltid dolda under KUNDFLODE=1: Org.nr, montörens e-post, Foton (`eld-ovrigt-wrap`). När modellen kommer ur registret: Typ av eldstad. När registret har rökrörsdiameter: Rökrörsdiameter.

### Tabell: användning av fält per kommun

| Fält | 0160 (Täby) | 0188 (Norrtälje) | 0115 (Vallentuna) | 0117 (Österåker) | 0162 (Danderyd) |
|------|-------------|-------------------|-------------------|-------------------|-------------------|
| Antal våningar | `startklart/generators/planritning_inomhus.py:42` + `startklart/generators/kontrollplan_eldstad.py:100` | samma | samma | samma | samma |
| Eldstaden placeras på (eldstad_vaning) | `planritning_inomhus.py:42` + `kontrollplan_eldstad.py:100` | samma | samma | samma | samma |
| Konstruktion (barande_konstruktion) | `data/byggr/0160.json` `konstruktion.falt_id = TAB-BYGG-PBL_484_field` | `0188.json` `PBL_484_field` | `0115.json` `VA-PBL_484_field` | `0117.json` `OST-BYGG-PBL_484_field` | **används inte** (saknas i `etjanst_falt`; `obs` i `0162.json:233`) |
| Förbränningsluft | `0160.json` `TAB-BYGG-PBL_486_field` | `0188.json` `PBL_486_field` | `0115.json` `VA-PBL_486_field` | `0117.json` `OST-BYGG-PBL_486_field` | **används inte** (saknas i `etjanst_falt`) |

Konstruktion/förbränningsluft döljs i steg 2 för 0162 under KUNDFLODE=1 eftersom kommunen inte efterfrågar dem i e-tjänsten.

### Du-texter under KUNDFLODE=1 (session 128–129)

`static/js/eldstad.js:eldKundflodeSidtexter()` kör på `DOMContentLoaded`, läser `/api/mejl/status.kundflode` och sätter `_KUNDFLODE` samt byter två texter på index.html: `#pilot-info` första `<p>` (`kunden` → `du`, `åt kunden` → `åt dig`) och `#eld-wiz-sub` (`kundens anmälan` → `din anmälan`). Doc-listan på sista sidan (`_eldRenderStep4` i samma fil) sätter `Steg för steg för dig` när `_KUNDFLODE === true`. Guiden får `d['texter'] = {'fatt': 'Det här finns i zip-filen du laddade ner', 'fragor': 'Frågor? Kontakta <firma>'}` via `generators/kundguide.py:generate_kundguide(kundflode=True)` som `routes/eldstad.py` sätter ur `config.KUNDFLODE`. **Session 129** utökar: `_ladda_upp_tabell` använder huvudet `'Fil i zip-filen'` och byter saknas-raden för rader med `'fasad'` i `logiska_nycklar` till `'Saknas \u2014 du beh\u00f6ver ta fram en fasadritning. Fr\u00e5ga <firma> om du beh\u00f6ver hj\u00e4lp.'`. `_bygg_noter(firma=…)` ändrar startbesked-noten till `'Skicka startbeskedet vidare till <firma>.'`. Tidslinjen byter `'Mont\u00f6ren installerar'` mot `'<firma> installerar'`. `firma = montor_firma or 'firman'`. `startklart/generators/kundguide_layout.py:42-43` har kvar default-strängarna för KUNDFLODE=0. Montörsflödet (KUNDFLODE=0) är oförändrat.

### Tilluftsintag på grannhus

Värdet räknas ut i `startklart/routes/eldstad.py:548` via `berakna_narmaste_bostad_m(target_poly, byggnader, within_byggnader)`. När avståndet ≥ `GRANNHUS_TILLUFT_M` (10 m) skrivs auto-nej-texten i `routes/eldstad.py:812-817`; när avståndet < 10 m är fältet obligatoriskt (rad 550–552). Fältet visas som i dag i steg 2 (avståndet är inte känt förrän efter fastighetssökning).

## Steg 4 Fasad i kundflödet (session 150, utökad 152, KUNDFLODE=1)

När `KUNDFLODE=1` och `fasadritning_niva_per_rokkanal[rokkanal] in ('kravs', 'valfri')`: stegmätaren får fem steg Fastighet, Uppgifter, Planritning, Fasad, Handlingar. Panel-id:n: `eldp1`, `eldp2`, `eldp3`, `eldp4f` (Fasad, nytt), `eldp4` (Handlingar, oförändrat). Stegmätarens dot-id:n: `eldd1`, `eldd2`, `eldd3`, `elddf` (Fasad, under `#eld-step4-wrap`), `eldd4` (Handlingar — texten växlas mellan "4" och "5" av `eldWizStep` i `static/js/wizard.js`). Nav-funktioner: `eldStep3Next()` väljer fasad-steg eller `eldGenerate()`; `eldFasadStegNext()` i steg 4 anropar `eldGenerate()` som avslutar på handlingar.

När steg 4 öppnas flyttar JS (`eldFasadStegOppnas` i `static/js/eldstad.js`) `#eld-fasad-sec` och `#eld-fasad-upload-sec` från steg 2 till `#eld-fasad-container` via `appendChild`. Samma id:n → submit-vägen i `eldGenerate()` är oförändrad. Montörsflödet (KUNDFLODE=0) rör aldrig flytten; `eldUpdateRokkanal` tittar på `parentElement.id === 'eld-fasad-container'` och hoppar över display-sättningar i det läget. Takformskortet Sadeltak förväljs av `eldFasadStegOppnas` första gången kunden öppnar steget. Grön ruta `#eld-fv-gron` visar rum + våning från steg 3 (inget avstånd till fasad).

**Bred layout (session 152):** `eldWizStep` i `static/js/wizard.js` sätter `document.body.classList.toggle('fasad-steg-aktiv', fasadVis && n === 4)`. CSS: `@media (min-width: 1024px) { body.fasad-steg-aktiv main { max-width: 1200px } .fasad-grid { grid-template-columns: minmax(0, 2fr) minmax(0, 3fr) } }`. Så stegmätaren, Tillbaka/Handlingar-knapparna och fasad-grid följer samma bredd på 1200 px från 1024 px. Under 1024 px: `.fasad-grid` är en kolumn → förhandsvisningen hamnar under fälten; 390 px: inget sidledes rullande. Alla andra steg oförändrade (main stannar på 680 px).

**Reglage (session 152):** Vägghöjd, taklutning och nockhöjd har `<input type='range'>` + sifferfält kopplade åt båda hållen via `eldFasadRangeTillText(rid, tid, dec)` och `eldFasadTextTillRange(tid, rid, min, max)`. Gränser ur serverns (vägg 2,0–8,0 steg 0,1; lutning 0–60° steg 1; nock 2,1–15,0 steg 0,1). Min/max syns under reglaget i `.fasad-range-labels`. Skorstenens höjd över nock har `−`/`+` runt sifferfältet (`eldFasadSkorstenPM(delta)`, steg 0,1, klampas 0,3–3,0). Komma som decimaltecken fungerar överallt. Ingen BBR-text. `_eldFasadSyncRangeFranText()` kallas i `eldFasadStegOppnas` så reglagen matchar sifferfältens värden när kunden kommer tillbaka till steget.

**Reglagens spår (session 156):** `.fasad-row input[type='range']` har `-webkit-appearance: none`, ingen ram, höjd 20 px. Spåret ritas av `::-webkit-slider-runnable-track` (Chrome/Safari) och `::-moz-range-track` (Firefox) som 6 px rundat band. Fylld del fram till reglaget: Chrome/Safari via `background: linear-gradient(to right, var(--blue) 0 calc(var(--p,0) * 1%), #E2E8F0 calc(var(--p,0) * 1%) 100%)` där CSS-variabeln `--p` sätts av `_eldFasadSattSpar(r)` som räknar `(value - min) / (max - min) * 100`. Firefox använder `::-moz-range-progress` direkt. Reglagets puck (`::-webkit-slider-thumb` / `::-moz-range-thumb`) är 18 px blå med vit ring. `eldFasadInitRanges()` kallas i `eldFasadStegOppnas` så alla tre reglagen får rätt spår när steget öppnas; `eldFasadRangeTillText` och `eldFasadTextTillRange` uppdaterar `--p` vid varje ändring.

**Förstorad förhandsvisning (session 156):** Knappen `#eld-fv-forstora-knapp` (Förstora) sitter uppe i höger hörn av förhandsvisningskortet; bilden `#eld-fv-img` har `cursor: zoom-in` och samma onclick. `eldFasadForstora()` kopierar `#eld-fv-img.src` till `#eld-fv-lager-img.src` och sätter `#eld-fv-lager.style.display = 'flex'` — inget nytt serveranrop. Lagret är `position: fixed; inset: 0; background: rgba(22,34,46,0.9); z-index: 10000` och innehåller stängknappen `#eld-fv-stang` (×, uppe till höger) + bilden (`max-width: 100%; max-height: 100%; object-fit: contain; touch-action: pinch-zoom`). `eldFasadStangLager()` döljer lagret och klick på själva bilden fångas (via onclick-event.target.id) så bara klick vid sidan av stänger. Esc-tangenten stänger via en global `keydown`-lyssnare (bunden en gång via `window._eldFvEscBunden`). På 390 px: `@media (max-width: 480px) { .fasad-fv-lager img { width: 100%; max-height: none; height: auto; } }` så bilden visas i full bredd och lagret rullar (`overflow: auto; -webkit-overflow-scrolling: touch`), fingrarna kan panorera/zooma via `touch-action: pinch-zoom`.

**Takformskort (session 152):** `.fasad-col-left .takform-card img { width: 100px; height: 60px }` (var 56×36), `min-height: 108px`. Fyra kort i rad från 1024 px, två och två under (`@media (max-width: 520px) { .takform-grid { grid-template-columns: repeat(2, 1fr) } }` från session 135). Platt tak-kortets överlapp på 1280 px (session 150) är rättat genom att hela steg 4 breddas till 1200 px — vänstra kolumnen får 460 px (var 310 px) så korten ligger på en kolumn med rejält utrymme och `document.elementFromPoint` i kortets mitt returnerar `IMG` inuti kortet (inget interceptar klicket).

Förhandsvisningen (`POST /api/eldstad/fasad_forhandsvisning`) debouncas 300 ms via `eldFasadForhandsvisaDebounce()` och `_eldFvGen`-räknaren så bara det senaste svaret visas. Form-data: `kommun_kod`, `beteckning`, `rokkanal_typ`, `polygon_json` (byggnadens SWEREF-koord från `eldData.byggnader[idx].coords_sweref`), `placement_x/y` (från `eldPlacement`), plus de redan existerande fasadfälten. Svaret är `{png_base64, meta}` — frontend sätter `#eld-fv-img.src = 'data:image/png;base64,...'`. Rimlighetsspärrar via `_validera_fasad_falt` i `startklart/routes/eldstad.py` — ingen separat regelkälla. Länken `#eld-fasad-egen-lank` sätter `_eldFasadEgen=true` och gömmer förhandsvisningen; då skickas uppladdad fasad till `/api/generate/eldstad`, inte fälten.

**Läsbar förhandsvisning (session 152):** `/api/eldstad/fasad_forhandsvisning` sätter `_d_fasad['_forhandsvisning']=True` innan `rita_fasadritning(d)` anropas. `rita_fasadritning` läser flaggan och: (a) hoppar över `_rita_huvud` (ingen textruta med Kommunnamn/Beteckning/Datum uppe till höger); (b) sparar PNG med `bbox_inches=Bbox.from_bounds(2mm, 2mm, min(pap_w−4, x2+gavel+20)mm, (y_bot+axes_h+4)mm)` vid `dpi=300`. Resultatet är tight-cropped till fasadvyerna + planskissen + skalstocken. PDF-pathen (`fig.savefig(pdf_buf, format='pdf', bbox_inches=None)`) är orörd — PDF:en i zip är byte-identisk med session 150 för samma indata (via pdftotext).

## Fasadritning i steg 2 (session 135, KUNDFLODE=1)

`static/index.html` har `<div id='eld-fasad-sec'>` före `#eld-fasad-upload-sec` i wiz-steg 2. Sektionen innehåller fyra `.takform-card`-knappar (`type='button'`, `aria-pressed`, `data-value` sadeltak/pulpettak/valmat/platt) med SVG-bilder ur `/static/img/takform/`, sifferfältet `#eld-vagghojd-m`, segment-val `#eld-tak-val` (lutning/nock), fälten `#eld-taklutning-grader` och `#eld-nockhojd-m`, förifyllt `#eld-skorsten-over-nock-m` med `1,0` och länken `#eld-fasad-egen-lank`. CSS: `.takform-grid { grid-template-columns: repeat(4, 1fr) }` med breakpoint `@media (max-width: 520px) { repeat(2, 1fr) }`.

JS (`static/js/eldstad.js`): `eldTakformSelect(value, btn)` sätter `aria-pressed='true'` på vald knapp (false på de andra), togglar `eld-tak-lutning-sec` när Platt väljs. `eldTakValjVal('lutning'|'nock')` växlar mellan `#eld-lutning-wrap` och `#eld-nock-wrap`. `eldFasadVisaUpload()` sätter `_eldFasadEgen = true` och kallar `eldUpdateRokkanal()`. `eldUpdateRokkanal` visar `#eld-fasad-sec` när `_KUNDFLODE === true` och serverns `fasadritning_niva_per_rokkanal[val] === 'kravs' || 'valfri'`; `#eld-fasad-upload-sec` döljs i det läget utom när `_eldFasadEgen`. Montörsflödet (KUNDFLODE=0): `eld-fasad-sec` döljs och upload-sec visas som tidigare.

Submit-vägen i `static/js/eldstad.js` fyller `fd.append('takform', ...)`, `fd.append('vagghojd_m', ...)`, `fd.append('taklutning_grader', ...)` eller `fd.append('nockhojd_m', ...)`, `fd.append('skorsten_over_nock_m', ...)` och `fd.append('skorsten_beskrivning', ...)` endast när `#eld-fasad-sec` är synlig och ingen fil är uppladdad. Platt tak skickar `taklutning_grader=0`. Komma som decimaltecken accepteras eftersom serverns `_normalisera_tal` byter `,` → `.`.

API: fälten är `Form(None)`-parametrar på `/api/generate/eldstad` (session 135 ersätter session 134:s `request._form`-läsning). `_validera_fasad_falt` kastar 400 med svensk text och fältets namn.

**Session 136-fixar:** `/static/img/takform/*.svg` serverades inte tidigare — endast `/img/takform/...` matchade StaticFiles-mountet `app.mount('/', ...)`. Nytt mount `app.mount('/static', StaticFiles(directory=_STATIC_DIR), name='static_prefix')` i `startklart/server.py` före catch-all-mountet. Mobil (≤390 px): `.seg` (rökrördiametern) har nu `flex-wrap:wrap; gap:6px; border:none; overflow:visible` och `.seg-btn { flex: 0 0 calc((100% - 24px) / 5) }` i `@media (max-width: 390px)` — fem knappar per rad över två rader, `Annat` syns.

## Eldstadsflödets underrubrik och villkorstext (session 117)

Wiz-headern i `#view-eldstad` har texten `Handlingar till kundens anmälan om installation av eldstad eller rökkanal.`. Villkorsstycket står nu bara i `#eld-mejl-bekr` intill `Skicka`-knappen; raden under `#eld-btn-mejl` är borttagen. Mejlknappen (`#eld-btn-mejl`) och `#eld-mejl-igen` är oförändrade.
