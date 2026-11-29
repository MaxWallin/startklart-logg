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
