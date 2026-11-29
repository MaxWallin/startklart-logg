# Session 375 — Kartlaggning av Max fyra justeringar i eldstadsflodet

HEAD vid start: 7adba7c25ceedab0e0ef6df2d7131869be84d7d6 (origin/main). Lokal server
kord med KUNDFLODE=1. Bilder i output/kartlaggning_375/:
forstasida_dator_1280.png (fyra steg: Fastighet, Uppgifter, Planritning,
Handlingar — Fasadritning saknas), forstasida_iphone_390.png (samma fyra steg),
steg2_kundflode_fullpage.png (Fastighet-kort syns men innehaller inget synligt
innan steg 1 ar klart; eld-fastighet-summary ar en tom <p>), steg3_dator_1440_full.png
(560 px bred canvas, byggnad 10x8 m renderas smatt pa 560 pixlar; ingen zoom-in),
steg3_iphone_zoomad_full.png (mobilzoom in, A syns i overlay, 'Zooma ut'-knapp).

## Punkt 1 — Processoversikten saknar steget Fasadritning

Dagens stegmatare i `view-eldstad` har fyra permanenta steg (Fastighet,
Uppgifter, Planritning, Handlingar). Steget Fasad ar en femte wp-step med
`style='display:none'` som visas endast nar `eldFasadStegAktivt()` returnerar
true (kraver KUNDFLODE=1 **och** valfri eller kravd fasadritning for valt
rokkanalval i `fasadritning_niva_per_rokkanal`). Flodet ar: Fastighet,
Uppgifter, Planritning, Fasad(ritning), Handlingar. Fasad-steget maste synas i
oversikten redan fore ett eventuellt rokkanalval.

| fil | rad | typ | vad som maste andras |
|---|---|---|---|
| static/index.html | 429-439 | a | wiz-progress maste alltid ha 5 steg; `eld-step4-wrap` far inte `display:none`; `eldlinef` far inte `display:none`; `eldd4`-dotten ska stadigt vara `5`; `elddf` ska vara `4`. |
| static/js/wizard.js | 57-66 | a | `eldStegmatareSynka` ska inte doljasteget baserat pa `eldFasadStegAktivt()`; byt tolka att femte steget alltid finns pa oversikten; eventuellt flytta logik till `eldWizStep` om fasad-STEGET (eldp4f) ska hoppas over fast prickmataren syns. |
| static/js/wizard.js | 68-118 | a | `eldWizStep` bygger `handlStep = fasadVis ? 5 : 4` + styr vilka paneler som visas; `handlStep` ska alltid vara 5 nar prickmataren alltid visar 5. Hopp fran 3 till 5 nar fasad ej kravs. |
| static/js/eldstad.js | 2077, 2125 | a | `eldWizStep(eldFasadStegAktivt() ? 5 : 4)` och `if (eldFasadStegAktivt()) { eldWizStep(4); return; }` — maste behalla gaten pa om fasad-PANELEN (eldp4f) oppnas, men stegindexen i prickmataren ska alltid vara 5 for Handlingar. |
| static/js/eldstad.js | 2096-2103 | c | `eldFasadStegAktivt` far behallas som gate for fasad-PANELEN; den styr inte langre synligheten i stegmataren. |
| tests/test_stegmatare_rokkanal.py | 60-72, 83-113 | a | `_las_stegmatare` + bada testerna kraver `step4_syns == fasad_aktiv` + `dot4_text == '4'` nar fasad inte kravs. Maste skrivas om till att prickmataren alltid har 5 steg; test flyttas till att verifiera om fasad-PANELEN (eldp4f) hoppas over nar `eldFasadStegAktivt()` ar false. |
| tests/test_fasad_forhandsvisning.py | 125, 140-181 | a | `test_html_har_eldp4f_fasad_och_eldp4_handlingar` kraver `id='eld-step4-wrap'` (hornet far behallas men utan `display:none`-start). `test_kundflode_0_visar_fyra_steg_och_fasad_dolt` paverkas: stegmataren ska visa 5 steg aven vid KUNDFLODE=0 enligt Max' spec, eller sa behalls denna som c om Max menar att KUNDFLODE=0 fortsatt visar 4 steg. Bekrafta med Max; markera som a-andring tills vidare. |
| scripts/snapshot_161.py | 55-56 | a | snapshot-skriptet lasar `eld-step4-wrap`/`eldlinef` display-attribut; uppdatera forvantningarna. |
| scripts/e2e_prod.py | — | c | lasar inte stegindikatorn direkt. |

## Punkt 2 — Sektionen 'Fastighet' i steg 2 tas bort

Dagens `wiz-card` med rubriken `FASTIGHET` innehaller endast en display-only
`<p id='eld-fastighet-summary'>` som ar tom tills `eldSteg1Nasta()` sat ter
texten `TRAKT bl:en — kommun` (static/js/eldstad.js:352-360). Ingen fieldDef
eller formfield posteras. Fastighetsbeteckningen (trakt/block/enhet/kommun)
samlas i steg 1 (`eld-trakt`/`eld-nummer`/`eld-kommun`) och skickas med i
FormData till `/api/generate/eldstad` oberoende av summary-elementet.
Fastighetsnamnet syns redan over kartan via `.selected-bldg-card` (index.html
rad 477). Inget i handlingar, mejl, guide eller kommunkrav kommer forsvinna
om detta kort tas bort.

| fil | rad | typ | vad som maste andras |
|---|---|---|---|
| static/index.html | 544-548 | a | Hela `<div class='wiz-card'>` med `section-label` 'Fastighet' och `<p id='eld-fastighet-summary'>` tas bort. |
| static/js/eldstad.js | 352-360 | a | Hela blocket som satter `sumEl.textContent` tas bort (saknar vardelement efter rad 548). |
| tests/test_nummerfalt_347.py | 190-209, 211-234 | a | `test_sok_lahall_12_9_hittar_fastighet` och `test_sok_menja_6_hittar_fastighet` lasar `eld-fastighet-summary.textContent`. Testerna maste leta efter trakt+nummer i annat element (t.ex. `.selected-bldg-card` i steg 1, eller `/api/.../fastighet` svaret) nar sektionen forsvunnit. |
| tests/test_frontend_kontrakt.py | — | c | Inga referenser hittades. |
| scripts/e2e_prod.py | 189-207 | c | `_lista_roda_falt_steg2` lasar bara `.field-err`/`.req` under `eldp2` — oberoende av Fastighet-kortet. |
| startklart/routes/*, startklart/generators/*, startklart/mejl/* | — | c | `eld-fastighet-summary` har inga referenser utanfor index.html/eldstad.js/tests. |

## Punkt 3 — Bokstaven 'A' i det markerade omradet tas bort; texter refererar till 'det markerade omradet'

Dagens A finns pa fem platser: (1) steg 3 UI-overlay (JS ritar `A` ovanpa
canvas via `_eldOverlayAdd('eld-zbl', ...)`), (2) planritningens PDF (`ax.text`
med `'A'` i generatorn), (3) stegets innervagg-ruta har en liten rund badge
med `A` + fragan 'Finns det en innervagg inom omrade A?' + undertext, (4) CSS-klassen
`.eld-zbl` stilsatter overlay-A:n, (5) tester som lasar `.eld-zbl` eller
texten 'omrade A'.

| fil | rad | typ | vad som maste andras |
|---|---|---|---|
| static/js/eldstad.js | 1748-1749 | a | `_eldAHornPos` + `_eldOverlayAdd('eld-zbl', ..., 'A')` tas bort. `_eldRitaZoner`-anropet behaller lila-fallet men ritar inte A. |
| static/js/eldstad.js | 1683 | c | query-selektorn `'.eld-pil-label, .eld-innerv-label, .eld-zbl'` kan behallas (ingen `.eld-zbl` finns efter andringen); eller tas `.eld-zbl` bort. |
| static/js/eldstad.js | 880-882 | a | zq-headen tar bort `<span class="zq-badge">A</span>`; fragan ska lyda 'Finns det en innervagg inom det markerade omradet?'; undertexten `Inom 1 m fran eldstaden.` behalls eller bakas in i fragan. |
| static/css/main.css | 249, 255 | a | `.eld-zbl`-regeln (och mobilregeln `@media (max-width: 390px) { .eld-zbl ... }`) tas bort nar klassen inte langre anvands. |
| static/css/main.css | — | c | `.zq-badge` kan behallas om badgen ersatts med annat innehall; annars tas den bort (grep-styr pa `.zq-badge` innan). |
| startklart/generators/planritning_inomhus.py | 707-717 | a | `_bokstav_a_pos` + `a_t = ax.text(... 'A' ...)` + `a_bbox`/`blocked.append(a_bbox)` tas bort. Rumsnamn-placering (719-723) ska inte langre skydda mot A-bboxen. |
| startklart/generators/planritning_inomhus.py | 519-547, 486-517 | b | `_bokstav_a_pos` kan behallas i filen men blir dod kod efter 707-717 — ta bort for att hallas rent. `_rita_omrade_runt_eldstad` paverkas inte. |
| tests/test_pdf_layout_370.py | 150-168 | a | `test_a_inom_inre_och_omrade` och `test_omrade_a_inom_inre` kraver att bbox for `'A'` finns i PDF:en. Testerna ska bort (eller skrivas om till att `'A'` **inte** finns i PDF:en). |
| tests/test_stavning_steg3_333.py | 103 | a | `assert 'Finns det en innervagg inom omrade A' in txt` byts till 'det markerade omradet'. |
| tests/test_innervagg_356.py | 1 (docstring), 75, 94 | a | docstring: 'ETT markerat omrade med bokstav A' uppdateras; test som laser `.eld-zbl` och fragar efter 'omrade A' flyttas till 'det markerade omradet' + ingen `.eld-zbl`. |
| tests/test_placering_zoner_ui_319.py | 3 (docstring), 117 | a | docstring + query mot `.eld-zbl` uppdateras. |
| tests/test_iphone_steg3_329.py | 4 (docstring), 103, 118 | a | docstring + alla `.eld-zbl`-queries uppdateras. |
| tests/test_rattning_320.py | 126, 156 | a | tva `.eld-zbl`-queries uppdateras (ingen bokstav A kvar). |
| tests/test_etiketter_overlapp_362.py | 86 | a | selektorn `#eld-overlay .eld-innerv-label, #eld-overlay .eld-zbl` byter till enbart `.eld-innerv-label` (eller behaller om `.eld-zbl` tas bort). |
| tests/test_steg3_dator_overlay_368.py | 102 | a | `pos('.eld-zbl')` — flytta till annan markor eller ta bort (steget innehaller inget A langre). |
| tests/test_mobilzoom_331.py | 118 (docstring 3) | a | docstringrad 3 'bokstav A ligger innanfor canvas' uppdateras; den playwrightfragan som laser `.eld-zbl` tas bort. |
| tests/test_innervagg_server_356.py | 3 (docstring) | c | docstringen namner nya raden om innervagg; ingen asert pa A. |
| startklart/generators/fasadritning.py | 411 | c | `('A', lang_normal, ...)` ar en tupel-nyckel for mattlinjer i fasadritningen — orelaterat till planritningens bokstav A. |

## Punkt 4 — Steg 3 pa dator ska ha samma inzoomning som pa iPhone

Dagens mobilzoom aktiveras av `_eldZoomVid(x, y)` som returnerar direkt om
`!_eldMobil()` (`static/js/eldstad.js:555-574`). `_eldMobil()` kollar
`matchMedia('(max-width: 767.98px)')`. Zoom-knappen `#eld-zoom-ut` har klassen
`hidden` som avlagsnas i `_eldZoomVid` och lagges tillbaka i `_eldHelaHusetVy`.
Klick-handlern (657-663) kraver ocksa `_eldMobil()` for att zooma in pa
klick-inom-markerat. Att ta bort mobil-gaten gor att zoomen (hus 10 m dia
+ 2 m halv) tar hela 560x400-canvasen aven pa dator; `.floorplan-wrap` har
`max-width: 560px` (css/main.css:246) — hela ritytan ar lika stor dar.

| fil | rad | typ | vad som maste andras |
|---|---|---|---|
| static/js/eldstad.js | 538-540 | a | `_eldMobil()` ska antingen tas bort som gate for zoom (behalls fortfarande for andra beslut, t.ex. att dolja pil-etiketter rad 1793), eller ersattas med `function _eldZoomAktivt() { return _KUNDFLODE === true; }`. |
| static/js/eldstad.js | 555-556 | a | `_eldZoomVid` tar bort `|| !_eldMobil()`-villkoret sa zoom sker aven pa dator. |
| static/js/eldstad.js | 657-658 | a | Klick-inom-markerat zoomar in aven pa dator (ta bort `_eldMobil()` fran if-satsen). |
| static/js/eldstad.js | 1793 | b | `if (_eldMobil() && !eldZoom) return;` ar hopp over innervagg-etiketten pa mobil utan zoom. Den ska **behallas** sa att etiketter visas lika pa dator och mobil i zoomat lage; verifiera att innervagg-etiketten syns bade med `eldZoom=true` och utan zoom pa dator. |
| static/css/main.css | 246 | b | `.floorplan-wrap { ... max-width: 560px; }` — bibehall for layouten; zoomen bygger pa canvasens egen upplosning 560x400. Om Max vill ha storre canvas pa dator maste `max-width` hojas och ELD_CV_W/H andras. Lamnas som c i forsta hand; byggsessionen far avgora. |
| static/js/eldstad.js | 526 | c | `var ELD_CV_W = 560, ELD_CV_H = 400` — om stor canvas behovs maste bada hojas; forst efter Max' beslut. |
| tests/test_mobilzoom_331.py | 35, 38-46, 83-224 | a | hela testet forutsatter att zoom bara aktiveras pa 390-vyn och **inte** pa 1280 (`def test_dator_zoomar_inte` finns inom fallet c i docstringen rad 6). Testerna maste skrivas om till att dator ocksa zoomar nar KUNDFLODE=1, eller delas i tva (en per viewport). |
| tests/test_steg3_355.py | 139 | b | `test_mobil_klick_pa_eldstad_zoomar_in_utan_att_flytta` kan behallas (mobilscenario) men skrivs ocksa for dator. |
| tests/test_steg1_353.py | 83-90 | c | kontrollerar bara att `Zooma ut`-knappen har ratt text (dold tills zoom); passar aven i det nya laget. |
| tests/test_etiketter_overlapp_362.py | 86 | c | selektor-overlap-kontrollen opaverkad av zoomens gate. |

## Forslag pa byggsessioner

Fem byggsessioner, hogst fem beteckningar per. Ordning foljer riskniva (lagsta
risk forst, UI-sammanhallet system sist).

### Byggsession 376 — Punkt 2 (Fastighet-kortet i steg 2 tas bort)
Minsta risken; ren borttagning av display-only element + ett JS-block + justering
av tva Playwright-tester. Ingen handlings-/mejl-/guide-foljd.

Tillatna testandringar: tests/test_nummerfalt_347.py

Beteckningar (fem max):
- JA — ta bort HTML-blocket + section-label 'Fastighet' + <p id='eld-fastighet-summary'>
- JB — ta bort JS-blocket som satter sumEl.textContent (eldstad.js:352-360)
- JC — uppdatera tva Playwright-tester i test_nummerfalt_347.py sa att de laser trakt+nummer ur `.selected-bldg-card` i steg 1 eller API-svaret
- JD — kor hela sviten + lokal server; bilder i steg 2 KUNDFLODE=1 visar att inget 'tomt' kort syns
- JE — STATUS/granska

### Byggsession 377 — Punkt 1 (Fasadritning med i processoversikten)
Berorde JS i wizard.js + eldstad.js + HTML. Behover sarskiljning mellan
'alla fem steg syns i prickmataren' och 'fasad-PANELEN hoppas over nar
rokkanalvalet inte kraver fasad'. Flera tester maste skrivas om.

Tillatna testandringar: tests/test_stegmatare_rokkanal.py, tests/test_fasad_forhandsvisning.py, scripts/snapshot_161.py

Beteckningar:
- KA — HTML: `eld-step4-wrap` + `eldlinef` far ingen `display:none`; `elddf`=4, `eldd4`=5
- KB — JS `eldStegmatareSynka` + `eldWizStep`: prickmataren alltid 5 steg; `handlStep=5`; fasad-PANELEN hoppas over nar `eldFasadStegAktivt()==false`
- KC — testomskrivning: nytt kontrakt 'alltid 5 steg i prickmataren', test for 'hopp till eldp4 nar fasad ej aktiv'
- KD — kor sviten + Playwright-bilder (dator + iPhone) + bekrafta nya 5-steg-raden
- KE — STATUS/granska

### Byggsession 378 — Punkt 3 (A tas bort, texter till 'det markerade omradet')
Berorde JS + CSS + planritningsgeneratorn + manga Playwright-tester. Storst
test-paverkan. Krav att PDF-tester som bevisar A inom inre polygonen tas bort.

Tillatna testandringar: tests/test_pdf_layout_370.py, tests/test_stavning_steg3_333.py, tests/test_innervagg_356.py, tests/test_placering_zoner_ui_319.py, tests/test_iphone_steg3_329.py

Beteckningar:
- LA — JS: ta bort A-overlay (_eldOverlayAdd), uppdatera innervagg-rutans text, ta bort zq-badge 'A'
- LB — PDF: ta bort a_t + _bokstav_a_pos-anropet; rumsnamn-placering frikopplas fran A-bbox
- LC — CSS: ta bort `.eld-zbl`-regler
- LD — uppdatera och ta bort A-relaterade tester; lagg till test som bevisar att 'A' inte finns pa canvas eller i PDF-texten; lagg till test for ny fragetext 'det markerade omradet'
- LE — kor sviten + Playwright-bilder (dator + iPhone) + planritning PDF; STATUS/granska

### Byggsession 379 — Punkt 3 fortsattning (resterande tester + e2e)
Vid behov; delas av fran 378 om beteckningsgransen (5) nas. Ta hand om
resterande tester: test_rattning_320.py, test_etiketter_overlapp_362.py,
test_steg3_dator_overlay_368.py, test_mobilzoom_331.py (docstring + overlay-query),
test_innervagg_server_356.py (docstring).

Tillatna testandringar: tests/test_rattning_320.py, tests/test_etiketter_overlapp_362.py, tests/test_steg3_dator_overlay_368.py, tests/test_mobilzoom_331.py, tests/test_innervagg_server_356.py

Beteckningar:
- MA — tester A-relaterad borttagning
- MB — kor sviten
- MC — STATUS/granska

### Byggsession 380 — Punkt 4 (mobilzoom aven pa dator)
Berorde JS. Kraver att test_mobilzoom_331.py skrivs om helt (nytt kontrakt
for dator-zoom); eventuellt att test_steg3_355.py utokas.

Tillatna testandringar: tests/test_mobilzoom_331.py, tests/test_steg3_355.py

Beteckningar:
- NA — JS: _eldZoomVid-gate blir `_KUNDFLODE === true` (inte `_eldMobil()`); klick-handler ser dator ocksa
- NB — valbart: oka ELD_CV_W/H + `.floorplan-wrap max-width` om Max vill ha storre canvas pa dator (bekrafta forst)
- NC — testomskrivning + nya tester for dator-zoom
- ND — kor sviten + Playwright-bilder dator (zoomat) + iPhone (zoomat)
- NE — STATUS/granska

## KARTLAGGNING
