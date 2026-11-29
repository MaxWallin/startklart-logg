# Session 352 — kartläggning: Max tio justeringar i eldstadsflödet

Kartläggningen är genomförd på main vid HEAD `5c7e0439435b14d5280b4f57acacb3870799ad12` (= origin/main). Ingen kod har ändrats i denna session.

Tabeller nedan har kolumnerna **fil | rad | typ** (a=UI som flyttas eller försvinner, b=kontrollerar text/synlighet/ordning/antal, c=rör inte) **| vad som måste ändras**. Scripts/skarpa körningar listas efter varje punkt. Förslag på byggsessioner och tillåtna teständringar står sist.

---

## Punkt 1 — Val av byggnad: flytta från steg 3 (planritning) till steg 1 (fastighet), återanvänd rivningens karta

Dagens flöde: `eldGoToPlacering()` fyller selectlistan `#eld-cv-bldg` och rutgridden `#eld-byggval` i steg 3, byggvalet skickas via `cvSel.options[idx].dataset.lat/lon` → `fd.append('building_lat'/'building_lon')`. Rivningen initierar sin karta i steg 2 via `initMap()` + `_rvHamtaOrtofoto()` ur `static/js/map.js`.

### Berörda filer

| fil | rad | typ | vad som måste ändras |
|-----|-----|-----|----------------------|
| static/index.html | 921-925 | a | Ta bort `#eld-cv-bldg-row` (section-label, `#eld-byggval`, hidden select `#eld-cv-bldg`) ur eldp3. Lägg i stället till en `#eld-map`-liknande karta i eldp1 efter `#eld-btn-sok` (visar flygbild/grå, byggnader klickbara, vald i rött). |
| static/js/eldstad.js | 903-936 | a | `eldGoToPlacering()`: ta bort byggnadsselect-fyllningen (rader 906-932). Steg 2→3 anropet `eldInitCanvas(0)` ska nu använda redan vald byggnad från eldData (ny global `eldSelectedBldg`). |
| static/js/eldstad.js | 952-986 | a | `eldInitCanvas(idx)`: ersätt `onProp.sort/filter → onProp[idx||0]` med den valda byggnaden ur steg 1. |
| static/js/eldstad.js | 1438-1444, 1493-1496 | a | `eldGenerate`: läs `building_lat`/`building_lon` ur `eldSelectedBldg` istället för `#eld-cv-bldg`-select. `fd.append('building_lat', ...)` finns kvar. |
| static/js/eldstad.js | 1844-1860 | a | `eldKundflodeApplyFalt`/eldFasad: samma byggnadskälla. |
| static/js/eldstad.js | 2063-2080 (`fd.append('byggnadstyp_etjanst'...)`) | c | FormData oförändrad för backend. |
| static/js/map.js | 1-89 | b | Bryt ut `initMap` → generisk `initByggKarta(prefix, mapId, data, onSelect)` eller lägg till en parallell `eldInitMap()`; variabler `rvData`/`rvMap`/`rvMapInit`/`selectedBldg`/`rvLayers` måste prefixas eller delas med ny `eldMap`-triad. |
| static/js/map.js | 91-120 | a | `selectBuilding(b, idx, poly)` sätter `selectedBldg = {...}` + skriver till `#selected-bldg-card`, `#sbc-sub`, `#rv-area`, `#rv-area-hint`, `#btn-map-next` — behöver versioneras per flöde (prefix). |
| static/js/map.js | 173-215 | a | `_rvHamtaOrtofoto(karta)` läser `#rv-kommun`/`#rv-trakt`/`#rv-block`/`#rv-enhet` — gör den parameterdriven (`prefix`) så att eldstaden kan hämta flygbild med samma logik. |
| static/js/rivning.js | 44-50 | c | Rör inte: rivningens steg 2 fortsätter som idag. |
| static/js/rivning.js | 61-107 | c | `_rvRenderByggval`/`_rvSynkaByggval` oförändrade (ingen återanvändning i eldstadens UI). |
| startklart/routes/fastighet.py | / | b | `POST /fastighet/search` returnerar redan `coords`, `byggnader[*]`, `kartbakgrund` + `kommunnamn`. Ingen ändring krävs. |
| startklart/routes/eldstad.py | 450-451 | c | `building_lat`/`building_lon` är redan Form-parametrar på servern. Oförändrad kontrakt. |
| static/css/main.css | - | b | Återanvänd `.rv-map`/`.sbc-*`/`.byggval-*`-stilarna eller lägg till parallella `.eld-map`/`.eld-sbc`. |

**Hur rivningens karta initieras i dag:** `rvSearch()` i `static/js/rivning.js:23-58` POSTar till `/fastighet/search`, lägger svaret i `rvData` (`kartbakgrund`, `coords`, `byggnader[]`), sätter `rvMapInit=false` och går till wizStep(2). `wizard.js` kallar `initMap()` när `#wp2`/`wrs2` aktiveras. `initMap()` (`static/js/map.js:24-89`) läser `rvData.kartbakgrund` → väljer `RV_STIL` (flygbild) eller `RV_STIL_GRA` (grå), skapar Leaflet-kartan i `#rv-map`, hämtar ortofoto via `_rvHamtaOrtofoto` när `kartbakgrund === 'flygbild'`, ritar fastighetsgränsen (streckad röd) + byggnader (gult på tomt, vita grannar), vita halo-ringar på flygbild. `selectBuilding(b, idx, poly)` (map.js:91-120) sätter röd stil, uppdaterar `selectedBldg`-objektet och visar `#selected-bldg-card`.

**Hur vald byggnad skickas i dag:** I eldstadsflödet via `#eld-cv-bldg`-select: `cvSel.options[cvSel.selectedIndex].dataset.lat/.lon` i `eldGenerate` (`static/js/eldstad.js:1438-1444`), sedan `fd.append('building_lat', ...)` + `fd.append('building_lon', ...)` (1493-1496).

### Tester som läser det gamla beteendet

| fil | rad | typ | vad som måste ändras |
|-----|-----|-----|----------------------|
| tests/test_ordning_steg3_284.py | 65-73 | a | `test_html_eldp3_ordning_byggnad_vaning_rum_canvas` kräver `#eld-cv-bldg-row` i eldp3 före `#eld-van-block`. Testet ska i stället kontrollera att **inget** byggvals-element finns i eldp3 och att byggvalet ligger i eldp1. |
| tests/test_ordning_steg3_284.py | 162-193 | a | `test_sektionsordning_steg3_visuellt` + `_oppna_steg3` tar bort `.hidden` från `#eld-cv-bldg-row`; måste bytas mot att testa ny steg 1-layout. |
| tests/test_byggval_272.py | 1-175 | c | Rör rivningens karta och `byggvalRubrik` i `#sbc-sub`. Om `_rvHamtaOrtofoto`/`initMap` byts till prefixad form behöver mocklogiken följa med (b). |
| tests/test_frontend_kontrakt.py | 96-108 | b | `test_alle_eldstad_params_i_js` kräver att alla eldstad-route-form-fält har `fd.append('<name>', ...)` i eldstad.js. `building_lat`/`building_lon` fortsätter finnas → oförändrat. |

### Scripts som måste följa med

- `scripts/e2e_prod.py:218-248` — steg 1 → steg 2 går via `page.click('#eld-btn-sok')` → `_wait(page, '#eldp2')`. Måste utökas: efter sökning väntas en karta i steg 1 där testfastighetens enda/största on_property-byggnad klickas, sedan Nästa → steg 2. Alternativt väljs byggnaden via JS-helper.
- `scripts/e2e_prod.py:287-320 (_klicka_canvas)` — oförändrad; placering i canvas sker fortfarande i steg 3.

---

## Punkt 2 — Nummerfältet: `,` visas som `:` direkt i fältet

Dagens kod: `nummerFiltrera(el)` (`static/js/ui.js:45-61`) tillåter siffror plus `:,.- ` men gör ingen omvandling. `nummerTolk` (`:63-71`) delar på `[:,.\- ]+` och accepterar högst två tal. Fältet har `inputmode='decimal'` (session 349) så iPhone visar `,` på svensk layout.

### Berörda filer

| fil | rad | typ | vad som måste ändras |
|-----|-----|-----|----------------------|
| static/js/ui.js | 45-61 | a | `nummerFiltrera`: när inkommande tecken är `,` eller `.` eller `-` eller mellanslag — ersätt det med `:` i strängen som skrivs tillbaka (men bara ett `:` tillåts). Behåll caret-positionen. |
| static/js/ui.js | 63-71 | b | `nummerTolk` kan behålla splitten på `[:,.\- ]+` (defensiv) men behöver inget nytt. |
| static/index.html | 455 (eld), 104 (rv), 311 (kb), 1160 (sol) | c | `inputmode='decimal'` oförändrat. `oninput='nummerFiltrera(this);nummerKoppla("eld")'` oförändrad. |

### Tester som läser det gamla beteendet

| fil | rad | typ | vad som måste ändras |
|-----|-----|-----|----------------------|
| tests/test_nummerfalt_347.py | hela (nummerTolk-fallen) | b | `test_nummertolk_decimaltecken_och_bindestreck` kontrollerar att `3,68`/`3.68`/`3-68` ger block=3 enhet=68. Logiken ligger i `nummerTolk`; oförändrad. Däremot behövs ett nytt test som verifierar att `nummerFiltrera` skriver `3:68` i fältet när användaren skriver `3,68`. Får läggas till. |
| tests/test_block_enhet_heltal_185.py | hela | c | `inputmode='decimal'` oförändrad. |
| tests/test_rivning_heltal_snurra_227.py | hela | c | `inputmode='decimal'` oförändrad. |

### Scripts som måste följa med

- `scripts/e2e_prod.py:219` skriver `((block or '') + ':' + enhet) if block else enhet`, dvs. redan `:`. Ingen ändring behövs.

---

## Punkt 3 — Fastighetstyp + Antal våningar flyttas till steg 1

Dagens kod: sektionen FASTIGHET i eldp2 (`static/index.html:487-523`) innehåller `#eld-bygg-grid` (segment Villa/Fritidshus/Flerbostadshus + länk till Två/Annat), hidden `#eld-byggnadstyp`, samt `#eld-antal-van` (segment 1 / 1½ / 2 / 3+).

### Berörda filer

| fil | rad | typ | vad som måste ändras |
|-----|-----|-----|----------------------|
| static/index.html | 442-470 | a | eldp1: lägg till sektionen "Fastighetstyp" (bygg-grid + "Tvåbostadshus eller annat" + hidden `#eld-byggnadstyp`) och "Antal våningar" (`#eld-antal-van`) efter sökrutan. Antingen före eller efter nya kartan (p1 — se punkt 1). |
| static/index.html | 487-523 | a | Ta bort hela `<!-- FASTIGHET -->`-blocket ur eldp2. |
| static/js/eldstad.js | 83-93 | b | `segInit('eld-bygg-grid', ...)`, `segInit('eld-antal-van', ...)` initieras i init — flytt påverkar inte initieringen eftersom fälten finns kvar i DOM. |
| static/js/eldstad.js | 131, 1446-1447, 1520, 2077 | c | Läs `#eld-byggnadstyp.value`/`segGet('eld-antal-van')` oförändrat. |
| static/js/eldstad.js | 2600-2622 | c | `eldReset` nollställer segmenten — oförändrat. |
| startklart/routes/eldstad.py | - | c | `byggnadstyp_etjanst`/`antal_vaningar` Form-params oförändrade. |
| startklart/generators/planritning_inomhus.py | - | c | Inget skifte. |

### Tester som läser det gamla beteendet

| fil | rad | typ | vad som måste ändras |
|-----|-----|-----|----------------------|
| tests/test_frontend_sektioner.py | 42 `test_sektioner_fastighet_i_eldp2` | a | Måste kolla att FASTIGHET-sektion inte längre ligger i eldp2 (eller tas bort). |
| tests/test_frontend_sektioner.py | 178 `test_eld_antal_van_segment_finns` | b | Antal-van-segment finns kvar i HTML; oförändrat. |
| tests/test_frontend_sektioner.py | 192 `test_sektionsordning_atgard_fore_fastighet_fore_eldstad` | a | Ordningen "atgard < fastighet < eldstad" i eldp2 är inte längre giltig; byts eller tas bort. |
| tests/test_frontend_sektioner.py | 212 `test_byggnadstyp_i_fastighet_sektion` | a | Söker `#eld-bygg-grid` i FASTIGHET-sektionen i eldp2 — behöver sökas i eldp1 i stället. |
| tests/test_frontend_eldstad_behavior.py | 110,120 `test_seg_antal_van_klick_*` | b | Klickar på `#eld-antal-van` — fungerar oavsett om det ligger i steg 1 eller 2. |
| tests/test_planritning_rum_ui_316.py | 69,83,97 `test_overvaning_*` | b | Sätter `#eld-antal-van`-värde via JS; oberoende av placering. |

### Scripts som måste följa med

- `scripts/e2e_prod.py:223` `page.click('#eld-bygg-grid .seg-btn[data-value="enbostadshus"]')` sker direkt efter `_wait(page, '#eldp2', timeout=60000)`. Måste flyttas till före `page.click('#eld-btn-sok')` (eller till efter kartklick i steg 1).

---

## Punkt 4 — Norrtälje (0188) kräver inte rökrörsdiameter

Norrtälje svarade 2026-10-30: rökkanalsuppgifter krävs inte. Dagens kod kräver `rokror_diameter_mm` när produkt_id används och specs saknar det (`startklart/routes/eldstad.py:586-591`); UI validerar `#eld-rokror-wrap`-värde (`static/js/eldstad.js:882-890`); fältet visas enligt `eldKundflodeApplyRegister` (`static/js/eldstad.js:2307-2313`).

**Byggr-filer:** `grep -i diameter|rokror startklart/data/byggr/0188.json` ger 0 träffar — Norrtäljes PBL-formulär har inget rökrörsdiameter-fält. 0160, 0115, 0117 och 0162 har inte heller någon diameter i byggr-jsonerna. Rokrör är m.a.o. redan en intern StartKlart-regel, inte kommunens krav.

### Berörda filer

| fil | rad | typ | vad som måste ändras |
|-----|-----|-----|----------------------|
| static/js/eldstad.js | 2244-2247 | a | `_KUNDFLODE_OANVANDA`: lägg till nyckel `'rokror'` med `'0188': true, '0160': false, '0115': false, '0117': false, '0162': false`. |
| static/js/eldstad.js | 2307-2313 | a | `eldKundflodeApplyRegister`: visa `#eld-rokror-wrap` bara om kommun ≠ 0188 (lägg till check mot `_KUNDFLODE_OANVANDA['rokror'][kommun_kod]`). |
| static/js/eldstad.js | 882-890 | a | `eldValideraSteg2`: hoppa över rokror-krav om kommun = 0188. |
| static/js/eldstad.js | 1473, 2047 | b | `fd.append('rokror_diameter_mm', _eldRokrorDiam())` — får vara tom sträng när fältet är dolt; servern måste acceptera. |
| startklart/routes/eldstad.py | 586-591 | a | När kommun_kod = 0188: tillåt `rokror_diameter_mm = None` (hoppa över 400-felet). Produktregistrets `specs['rokror_diameter_mm']` ska också vara valfri. |
| startklart/routes/eldstad.py | 649 | b | `prod_data['rokror_diameter_mm'] = rokror_diameter_mm` oförändrad; `validate_produktdata` måste tillåta None. |
| startklart/rules/produktdata.py | 16 | b | `'rokror_diameter_mm': (80, 350)` räckvidd; ange att None är tillåtet för 0188 (eller gör range-check skip när None). |
| static/index.html | 609-627 | c | HTML för `#eld-rokror-wrap` + badge + err-element är kvar (döljs av JS). test_frontend_kontrakt.py kräver badge/err i HTML. |
| startklart/data/byggr/0188.json | - | c | Rör inte — rokrör nämns aldrig i Norrtäljes byggr. |

### Tester som läser det gamla beteendet

| fil | rad | typ | vad som måste ändras |
|-----|-----|-----|----------------------|
| tests/test_frontend_kontrakt.py | 48,54 | c | `#eld-rokror-diam-badge` och `#eld-rokror-diam-err` finns kvar i HTML; passerar som förut. |
| tests/test_ordning_steg3_284.py | 42-57 | b | `#eld-rok-hint` i rokror-wrap: HTML-strukturen är kvar; synlighet styrs av JS. |
| tests/test_hamta_rokror_215.py, 217, nobb, 211, 282 | - | c | Testar hämtning av rokror ur register — oförändrat. |
| tests/test_skriv_rokror_210/214/225/234/296.py | - | c | Testar skrivning till register — oförändrat. |
| tests/test_rokror_alternativ_297.py, test_rokror_forifyllning_211.py, test_rokror_jotulgroup_232.py, test_rokror_stos150_282.py | - | c | Testar registerlogik — oförändrat. |
| tests/test_stosledtext_219.py | - | c | Ledtext för rokror-fältet (när synligt) — oförändrat. |

### Scripts som måste följa med

- `scripts/e2e_prod.py:226-234` (klickar `#eld-rokror-seg .seg-btn[data-value=150]`). Måste hoppas över när kommun = 0188 (`if kommun_kod != '0188': page.evaluate(...)` eller testa med `_if_syn_fill`).

---

## Punkt 5 — "Ny utanpåliggande skorsten" → "Kommer snart" (synlig, ej valbar)

Dagens kod: tre radioknappar i rökkanal-kortet (`static/index.html:661-672`): befintlig/invandig/utanpaliggande. Utanpåliggande ger `#eld-utanpa-falt` fält, påverkar fasadritning och konstruktionshandling. Startsidans "Kommer snart"-kort finns för andra åtgärder — leta i `index.html` efter `kommer-snart` eller liknande klass.

### Berörda filer

| fil | rad | typ | vad som måste ändras |
|-----|-----|-----|----------------------|
| static/index.html | 669-672 | a | Byt label för `value='utanpaliggande'` till "Kommer snart"-stil: radio `disabled`, undertext "Snart tillgänglig", gråad bakgrund. Alternativt wrap i egen klass. |
| static/index.html | ca 44-66 (startsidans kort) | b | Kolla stilen `kommer-snart`/`soon-badge` som startsidan använder för inaktiva kort — återanvänd. |
| static/js/eldstad.js | 327,332 | b | `eldUpdateRokkanal` visar `#eld-utanpa-falt` när valet är `utanpaliggande`. När valet är disabled aktiveras aldrig — koden kan vara kvar men gör ingen skillnad. |
| static/js/eldstad.js | 345, 381, 1488, 1649, 2061, 2631 | b | Alla villkor `rokkanal_typ === 'utanpaliggande'` finns kvar men nås ej från UI. |
| startklart/routes/eldstad.py | - | c | Servern accepterar fortfarande utanpaliggande; blocka inte från server (CLI/robot kan testa). |
| startklart/rules/fasad.py | 45-80 | c | `fasadritning_niva` + per_rokkanal oförändrad. |

### Tester som läser det gamla beteendet

| fil | rad | typ | vad som måste ändras |
|-----|-----|-----|----------------------|
| tests/test_frontend_eldstad_behavior.py | 249 `test_c3_0115_utanpaliggande_fasad_synlig_och_kommunen_begar` | a | Klickar på utanpåliggande-radion → vänder på fasadsynlighet. Behövs ersättas / markeras skippad (eller gör klicket via JS-event i stället för UI). |
| tests/test_frontend_eldstad_behavior.py | 420 `test_c3_0162_utanpaliggande_fasad_synlig_och_kommunen_begar` | a | Samma. |
| tests/test_frontend_eldstad_behavior.py | 468 `test_c3_0117_utanpaliggande_fasad_synlig` | a | Samma. |
| tests/test_frontend_eldstad_behavior.py | 242, 256 (invandig/byte tillbaka) | c | Rör inte utanpåliggande. |
| tests/test_fasad_steg2.py, test_fasad_niva.py, test_fasad_forhandsvisning.py, test_fasad_takbelaggning_326.py, test_resolver.py, test_etjanst.py, test_konstruktionshandling_regel.py, test_fasadritning_vy138.py, test_ad_fasad_136.py | - | c | Enhetstester för fasad- och konstruktionsregler där `utanpaliggande` ges som parameter i Python — rör inte UI, påverkas ej. |
| tests/test_ag3_pulpettak_gavel.py, test_ag2_pilotrutan.py, test_takform_mobil.py | - | c | Fasadritningstester (sidokällor). |
| tests/test_frontend_sektioner.py | 100 `test_konstruktionshandling_visas_vid_utanpaliggande` | a | Testet klickar utanpåliggande och förväntar att konstruktionshandling-sec visas. Behöver utföras via JS (sätt radio.checked direkt + fira change) eftersom disabled-radio inte går att klicka. |
| tests/test_kh_en15250_201.py, test_eldstad_bristlista.py, test_stegmatare_rokkanal.py | - | c | Olika regelbaserade tester som skickar utanpaliggande som parameter till regler/API. |
| tests/test_saknade_handlingar_h3.py, test_observera_vs_mejl.py, test_observera_ordning.py, test_saknade_per_handling.py, test_kommunkrav.py | - | c | Serverkontraktstester som använder `utanpaliggande` som indata. |

### Scripts som måste följa med

- `scripts/e2e_prod.py:542-543` tillåter `--rokkanal utanpaliggande`. Produktionstestkörningar som använder det här valet kommer att gå igenom servern men UI-klicket faller. Kör bara med `befintlig`/`invandig` tills vidare.

---

## Punkt 6 — Eldstaden kan inte dras förbi den streckade innerlinjen

Dagens kod: `_placeAt` (`static/js/eldstad.js:584-602`) tillåter klick inuti ytterpolygonen och snappar till inre; dra-handlern (`:627-640`) tillåter däremot `eldPtInPoly(nx,ny)` (ytterpolygonen), snappar bara om utanför. Innerlinjen (`eldInnerCoords`, 0,3 m in) används av `eldSnapTillInre`/`eldPtInInner`.

### Berörda filer

| fil | rad | typ | vad som måste ändras |
|-----|-----|-----|----------------------|
| static/js/eldstad.js | 627-640 | a | Dra-handlern: byt `if (!eldPtInPoly(nx, ny))` → `if (!eldPtInInner(nx, ny))` och snappa med `eldSnapTillInre` (= till närmaste punkt på inre polygonen). Detta hindrar att eldstaden dras förbi innerlinjen. |
| static/js/eldstad.js | 584-602 | b | `_placeAt` använder redan `eldSnapTillInre` efter `eldPtInPoly`-check — oförändrat men bekräfta: dubbelsäkra att även klick snappar till inre. |
| static/js/eldstad.js | 1033-1072 | b | `eldPtInPoly`/`eldPtInInner`/`eldSnapTillInre` oförändrade. |
| startklart/rules/placering_zoner.py | `klampa_till_inre` (119-) | b | Serverns klamp mot inre polygon finns redan; används av `_bygg_fasad_dict`. Oförändrat. |

### Tester som läser det gamla beteendet

| fil | rad | typ | vad som måste ändras |
|-----|-----|-----|----------------------|
| tests/test_inre_linje_ui_339.py | 106 `test_avstand_ui_lika_som_server_inom_1cm` | b | Testet jämför UI vs server; bör passera även efter stramare drag-check. |
| tests/test_inre_linje_server_339.py | - | c | Servertester för inre linje — oförändrade. |
| tests/test_placering_zoner_ui_319.py | 237 `test_drag_fungerar_och_nollstaller_svar` | b | Testar att drag fungerar; när vi strammar till måste dragets slutpunkt fortfarande hamna i inre polygonen. |
| tests/test_mobilzoom_331.py | 215 `test_drag_i_zoom_flyttar_eldplacering` | b | Dragar 50 px, kräver `|dx| >= 0,1 m, |dy| < 0,3 m`. Måste startpositionen justeras så målet ligger inom inre polygon. |

### Scripts som måste följa med

- `scripts/e2e_prod.py:287-320` (`_klicka_canvas`) klickar mittpunkten (bygger via `eldInnerCoords`-centroid) — oförändrat.

---

## Punkt 7 — Avstånd till vägg: ta bort textraden, lägg till pilar till två närmaste väggar

Dagens kod:
- JS: `_placeAt` skriver "Avstånd till vägg: <span class=fp-dist>X m</span>" i `#eld-cv-hint` (`static/js/eldstad.js:594-596`).
- PDF: `_bygg_textrad` genererar textraden "Avstånd till vägg: bak yttervägg Y cm; vänster …" (`startklart/generators/planritning_inomhus.py:119-146`). `_rita_kand_vagg` ritar linje + "N cm" bara för vägg inom 1 m (`:176-186`).

### Berörda filer

| fil | rad | typ | vad som måste ändras |
|-----|-----|-----|----------------------|
| static/js/eldstad.js | 594-596 | a | Ta bort `innerHTML = 'Avstånd till vägg: …'` på `#eld-cv-hint`. Behåll elementet (används som placeringsinstruktion). |
| static/js/eldstad.js | 1304-1326 (`_eldRitaKandaVaggar`) | a | Byt logik: visa alltid pilar till de **TVÅ närmaste** väggarna, inte bara de kända inom 1 m. Formatera som "0,5 m" (hela decimeter). |
| static/js/eldstad.js | 1052-1061 (`eldNearestWall`) | b | Behövs utökas till `eldTvaNarmastaVaggar(x,y)` som returnerar två kortaste avstånd + fotpunkter (segment-vis). |
| static/css/main.css | - | b | Ev. ny klass `.fp-pil-label` som ersätter `.fp-dist`-stilen. |
| startklart/generators/planritning_inomhus.py | 119-146 (`_bygg_textrad`) | a | Ta bort hela textraden från PDF. |
| startklart/generators/planritning_inomhus.py | 206-302 | a | I `_draw_planritning_content`: byt ut `_rita_kand_vagg(bak/vanster/hoger)` + `_bygg_textrad` mot ny funktion som ritar pilar till de två närmaste segmenten (via `_tre_avstand_m` eller ny `tva_narmasta_m`), format "0,5 m" (en decimal). |
| startklart/generators/planritning_inomhus.py | 176-186 (`_rita_kand_vagg`) | a | Ändra format från "%d cm" till "%.1f m" i hela decimeter. |
| startklart/rules/placering_zoner.py | - | b | Lägg ev. till en hjälpare `tva_narmasta_m(poly, cx, cy)` som returnerar två korta avstånd + mittpunkter. |

### Tester som läser det gamla beteendet

| fil | rad | typ | vad som måste ändras |
|-----|-----|-----|----------------------|
| tests/test_placering_zoner_319.py | 69 `test_textrad_tre_fall` | a | Testar `_bygg_textrad` — funktionen försvinner; testet byts eller tas bort. |
| tests/test_placering_zoner_319.py | 51 `test_kand_yttervagg_inom_1_m`, 60 `test_omradesklippning_ingen_omrade_mot_kand_vagg`, 24,34 (stralavstand) | b | Räkneregler kvar; oförändrade om `_tre_avstand_m` finns kvar. |
| tests/test_placering_zoner_ui_319.py | - | c | Testar zonsvar + fd.append; textraden rör ej detta. |
| tests/test_steg3_nara_yttervagg.py | - | b | Rör rutan `#eld-nara-vagg` (ingen förändring här). |
| tests/test_iphone_steg3_329.py | 162 `test_hint_anvander_decimalkomma` | a | Kräver `fp-dist`-span med `,` i `#eld-cv-hint`. När raden tas bort måste testet bytas eller tas bort. |

### Scripts som måste följa med

- Inga specifika körskript ändras.

---

## Punkt 8 — ETT markerat område (1 m åt alla håll) + EN innerväggsfråga

Dagens kod:
- **JS:** `_ELD_ZON_META` (`static/js/eldstad.js:674-678`) har bak/vanster/hoger med label A/B/C. `eldZonerSvar` struct `{bak:{finns/cm/brannbar}, vanster:…, hoger:…}` + `eldYttervMaterial`. `eldZonerRender` (`:731-815`) ritar tre separata frågor och vid "ja" även cm-fält + brännbar-fråga. Materialfrågan visas när något område är nära en yttervägg. `_eldRitaZoner` (`:1350-1392`) ritar tre skuggade områden med bokstäver A/B/C, `_eldRitaInnervaggarUrSvar` (`:1328-1348`) ritar valda innerväggar.
- **Fd.append (eldstad.js:1503-1515, 2047 x3):** `vagg_bak_finns/cm/brannbar`, `vagg_vanster_*`, `vagg_hoger_*`, `ytterv_material`.
- **Server:** `startklart/routes/eldstad.py:440-449` Form-parametrar; `:864-872` byggs `_vaggsvar` till `generate_planritning_inomhus`.
- **Planritning:** `_rita_innervagg` x3 i `startklart/generators/planritning_inomhus.py:260-282`. `_bygg_textrad` beskriver bak/vanster/hoger separat.
- **Handlingarnas text:** `_bygg_textrad` är det enda stället där texten "bak/vänster/höger innervägg …" sätts.

### Berörda filer

| fil | rad | typ | vad som måste ändras |
|-----|-----|-----|----------------------|
| static/js/eldstad.js | 490, 674-678, 680-710 | a | Byt `eldZonerSvar = {bak:…, vanster:…, hoger:…}` + `_ELD_ZON_META` A/B/C mot ny struct `{innervagg_finns: 'ja'/'nej'/''; sidor: Set<'framfor'/'vanster'/'hoger'/'bakom'>}`. Behåll `eldYttervMaterial` som fråga när eldstaden står invid yttervägg (punkt 7 ersätter inte materialfrågan). |
| static/js/eldstad.js | 712-815 (`eldZonerUppdateraGenKnapp`, `eldZonerRender`) | a | Rendrera **en** fråga: "Finns det en innervägg inom det markerade området?" Vid Ja: fyrknappsgrid Framför / Vänster / Höger / Bakom (flera valbara, toggle). Vid Nej: hoppa över. Gen-knappen aktiveras när `innervagg_finns` har värde. |
| static/js/eldstad.js | 1304-1326 (`_eldRitaKandaVaggar`) | b | Flyttas till punkt 7 (pilar). |
| static/js/eldstad.js | 1328-1348 (`_eldRitaInnervaggarUrSvar`) | a | Rita innervägg per vald sida (framfor/vanster/hoger/bakom) i det markerade området, inte per känd zon. |
| static/js/eldstad.js | 1350-1392 (`_eldRitaZoner`) | a | Ersätt tre skuggade områden med ETT markerat område (1 m åt alla håll från eldstaden, klippt mot innerpolygonen). Rita en bokstav (ex. "A" eller inget — spec säger "en bokstav"). |
| static/js/eldstad.js | 1503-1515, 2047 (fd.append) | a | Byt `fd.append('vagg_bak_finns/cm/brannbar', …)` x3 + `ytterv_material` mot `fd.append('innervagg_finns', 'ja'/'nej')` + `fd.append('innervagg_sidor', 'framfor,vanster,...')` (eller flera `fd.append('innervagg_sidor', s)`). `ytterv_material` behålls om materialfrågan är kvar. |
| static/css/main.css | - | b | Städa `.zq`-stilar; en zon-ruta i stället för tre. |
| startklart/routes/eldstad.py | 440-449 | a | Ta bort `vagg_bak_finns/cm/brannbar`, `vagg_vanster_*`, `vagg_hoger_*`. Lägg till `innervagg_finns: Optional[str] = Form(None)` + `innervagg_sidor: Optional[List[str]] = Form(default=None)`. |
| startklart/routes/eldstad.py | 864-872 (`_vaggsvar`) | a | Bygg `_vaggsvar = {'innervagg_finns': …, 'sidor': [...], 'ytterv_material': …}`. |
| startklart/generators/planritning_inomhus.py | 114-146 (`_HNAMN`, `_MAT_TXT`, `_bygg_textrad`) | a | `_HNAMN` byts ut mot `_SIDO_NAMN = {'framfor', 'vanster', 'hoger', 'bakom'}`. `_bygg_textrad` ersätts (punkt 7 tar bort den helt — behåll endast en kort rad om innerväggarna om det behövs i handlingen). |
| startklart/generators/planritning_inomhus.py | 189-203 (`_rita_innervagg`), 254-282 | a | Rita innervägg per vald sida (framfor/vanster/hoger/bakom) ur `vaggsvar['sidor']` i stället för per bak/vanster/hoger-objekt. |
| startklart/rules/placering_zoner.py | 103-117 (`tre_avstand_m`) | c | Behövs fortfarande för att veta om eldstaden är invid yttervägg (för frågan om materialet). |
| startklart/generators/kontrollplan_eldstad.py, teknisk_beskrivning.py | - | c | Innerväggsfrågan skickas inte till kontrollplan/teknisk beskrivning idag; endast planritningen använder `_vaggsvar`. Bekräfta med grep (gjort: enda användaren är `planritning_inomhus.py`). |

### Tester som läser det gamla beteendet

| fil | rad | typ | vad som måste ändras |
|-----|-----|-----|----------------------|
| tests/test_placering_zoner_ui_319.py | 71-266 | a | Alla tester som använder bak/vanster/hoger-struct, data-attribut `data-zja="bak"`, `vagg_bak_finns` i FormData måste skrivas om mot ny struktur. |
| tests/test_iphone_steg3_329.py | 80-221 | a | `.eld-zbl` A/B/C-overlays, `data-zja="bak"/"vanster"/"hoger"`-klick, "pa_bak/pa_vanster/pa_hoger" — måste bytas mot ETT område + fyrknappar. |
| tests/test_mobilzoom_331.py | 128-213 | a | Testar att "A/B/C-centrer ligger i respektive zonpolygon" — faller när vi har en zon. Skriv om mot nya zonen. |
| tests/test_rattning_320.py | 116,146 | a | Zonbokstavshöjd + fyllfärg för A/B/C — anpassas till en bokstav (eller tas bort). |
| tests/test_ingen_fraga_vid_yttervagg_332.py | 34-93 (bak/sidovagg/horn) | b | Reglerna i `tre_avstand_m` är kvar; testerna kan behöva uppdateras om de kräver "inget område A/B/C" (byt till "inget markerat område" / "ingen innerväggsfråga"). |
| tests/test_ingen_fraga_vid_yttervagg_ui_332.py | 85-221 | a | Omfattande UI-tester för "inget område A/B/C" — måste anpassas till en zon. |
| tests/test_stavning_steg3_333.py | 68-99 | a | "Område A/B/C … yttervägg N cm" — texten försvinner (punkt 7 tar bort textraden). |
| tests/test_dolj_vaggruta_324.py | 71-100 | b | `#eld-nara-vagg`-rutan är dold i KUNDFLODE=1 — oförändrat. |
| tests/test_placering_zoner_319.py | 51,60,69 | a | `test_kand_yttervagg_inom_1_m`, `test_omradesklippning_ingen_omrade_mot_kand_vagg`, `test_textrad_tre_fall` — reglerna kring A/B/C-klippning och textrad försvinner. |
| tests/test_luckans_riktning_337.py | - | c | `_eldRiktNamn`-tester, påverkas ej. |
| tests/test_frontend_kontrakt.py | 96 `test_alle_eldstad_params_i_js` | a | **Viktigt:** Testet kräver att varje Form-parameter i route finns som `fd.append('<name>', …)` i JS. När vi tar bort `vagg_bak_*` m.m. ur routen måste JS-koden också sluta skicka dem (annars faller nothing — det är routen-centrisk, så bara route-param-listan styr). Om vi lägger till `innervagg_finns`/`innervagg_sidor` måste JS skicka dem. |

### Scripts som måste följa med

- `scripts/e2e_prod.py:258-266` sätter `eldZonerSvar = {bak:{finns:"nej"}, vanster:{finns:"nej"}, hoger:{finns:"nej"}}` manuellt via `evaluate`. Byts till `eldInnervaggSvar = {innervagg_finns:'nej', sidor:[]}` eller motsvarande.

---

## Punkt 9 — "Visa hela huset" → "Zooma ut"

Dagens kod: knappen `#eld-zoom-ut` i `static/index.html:969` har texten "Visa hela huset".

### Berörda filer

| fil | rad | typ | vad som måste ändras |
|-----|-----|-----|----------------------|
| static/index.html | 969 | a | `onclick='eldAterstallVy()'>Zooma ut</button>`. |
| static/js/eldstad.js | 509-510, 530-531 | c | Visa/dölj-logiken för `#eld-zoom-ut` oförändrad. |

### Tester som läser det gamla beteendet

| fil | rad | typ | vad som måste ändras |
|-----|-----|-----|----------------------|
| tests/test_mobilzoom_331.py | 3, 5, 167 `test_visa_hela_huset_atersaller_vyn` | b | Testets docstring och innehåll söker "Visa hela huset" — byt till "Zooma ut". |

### Scripts som måste följa med

- Inga.

---

## Punkt 10 — Klick på eldstaden eller det markerade området zoomar in (mobilzoom 331)

Dagens kod: canvas-klick (`static/js/eldstad.js:608-613`) kallar `_placeAt`, som vid lyckad placering kör `_eldZoomVid(x,y)` (på mobil). Klick på eldstaden när den redan finns = pointerdown i drag-handlern (`:614-626`), som bara aktiverar drag — zoom utlöses inte igen.

### Berörda filer

| fil | rad | typ | vad som måste ändras |
|-----|-----|-----|----------------------|
| static/js/eldstad.js | 603-668 (setup-closure) | a | Lägg till separat klick-handler på eldstadens hitbox (dvs. inom halv eldstad + marg eller inom markerat område) som — när `_eldMobil()` och eldPlacement finns och `!eldZoom` — kallar `_eldZoomVid(eldPlacement.x, eldPlacement.y)`. Troligen räcker att i canvas-klick-handlern (`:608-613`) kontrollera: om klickpunkten ligger innanför det markerade området (eller på eldstadens hitbox) och eldPlacement finns och `!eldZoom` → `_eldZoomVid(...)` + `eldDrawCanvas()` + return (ingen ny placering). |
| static/js/eldstad.js | 513-532 (`_eldZoomVid`) | b | Oförändrad. |

### Tester som läser det gamla beteendet

| fil | rad | typ | vad som måste ändras |
|-----|-----|-----|----------------------|
| tests/test_mobilzoom_331.py | 128 `test_mobil_klick_aktiverar_zoom` | b | Första klick aktiverar zoom (passerar). Lägg till ett nytt scenario: andra klick när redan zoomat → ingen förändring. |

### Scripts som måste följa med

- Inga.

---

## Förslag på byggsessioner (max 5 beteckningar per session)

**Beroenden & ordning:**

- Punkterna 2 (nummerfält), 9 (knapptext), 5 (utanpåliggande kommer snart), 4 (0188 ingen rokror), 3 (Fastighetstyp/våningar till steg 1) är små, oberoende och kan göras tillsammans.
- Punkt 1 (byggnadsval till steg 1) kräver omflytt av kartlogik från rivningen; stor och fristående.
- Punkterna 6 (dra inte förbi innerlinjen), 7 (avståndspilar), 10 (klick-zoom) hör alla ihop med canvasen och är små. 6+7+10 görs tillsammans.
- Punkt 8 (ETT område + innerväggsfråga) är den största. Den river stora delar av `vagg_*`-logiken; görs sist eftersom punkt 7 redan ändrar `_rita_kand_vagg`/`_bygg_textrad`.

### Session A — snabbfixar (punkterna 2, 3, 4, 5, 9)
**Tillåtna teständringar:** tests/test_nummerfalt_347.py, tests/test_frontend_sektioner.py, tests/test_frontend_eldstad_behavior.py, tests/test_planritning_rum_ui_316.py, tests/test_mobilzoom_331.py, tests/test_frontend_kontrakt.py, tests/test_ordning_steg3_284.py

### Session B — byggnadsval till steg 1 (punkt 1)
Kräver nya tester (ny karta i eldstadens steg 1). Avslutar med en skarp e2e-körning i produktion via `scripts/e2e_prod.py` efter justering av scripts/e2e_prod.py:218-248.
**Tillåtna teständringar:** tests/test_ordning_steg3_284.py, tests/test_byggval_272.py, tests/test_frontend_kontrakt.py, tests/test_frontend_sektioner.py

### Session C — canvas-interaktioner (punkterna 6, 7, 10)
Pilar+klickzoom+innerlinjen i drag. Beroende: punkt 7 modifierar `_rita_kand_vagg`/`_bygg_textrad`, vilket också påverkas av punkt 8 — gör alltså C före D.
**Tillåtna teständringar:** tests/test_inre_linje_ui_339.py, tests/test_mobilzoom_331.py, tests/test_placering_zoner_319.py, tests/test_placering_zoner_ui_319.py, tests/test_iphone_steg3_329.py, tests/test_steg3_nara_yttervagg.py

### Session D — ETT markerat område + innerväggsfråga (punkt 8)
Den tyngsta. Ersätter bak/vanster/hoger-arkitekturen i JS (data-attribut, FormData, rendering) och på servern (route-params, planritningens inner-väggsritning, handlingarnas text). Beror på att Session C har tagit bort textraden och A/B/C-kända-väggarnas pilritning.
**Tillåtna teständringar:** tests/test_placering_zoner_ui_319.py, tests/test_placering_zoner_319.py, tests/test_iphone_steg3_329.py, tests/test_mobilzoom_331.py, tests/test_rattning_320.py, tests/test_ingen_fraga_vid_yttervagg_332.py, tests/test_ingen_fraga_vid_yttervagg_ui_332.py, tests/test_stavning_steg3_333.py, tests/test_dolj_vaggruta_324.py, tests/test_frontend_kontrakt.py, tests/test_steg3_nara_yttervagg.py

KARTLAGGNING
