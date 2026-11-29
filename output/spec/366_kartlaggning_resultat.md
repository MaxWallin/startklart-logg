# Session 366 — Kartlaggning (ingen andring): pilar, pil = rad, steg 3 pa dator, planritningens rester, natt-grenar

Underlag: session 365 (output/korningar/365/rapport.md, bilder i output/e2e_prod_365/extra/ och presentation/).

Alla observationer kommer fran grep + lasning av koden, kompletterad med Playwright-matningar mot lokal server (output/kartlaggning_366/steg3_*_info.txt) och Python-berakningar for samma placeringar (output/kartlaggning_366/berakning_punkt2.py).

KARTLAGGNING

---

## Punkt 1 — pil at innervagg nar framfor/bakom/vanster/hoger ar vald

**Orsak:** JS och Python mater och ritar pilarna mot *inre* polygonen (yttervaggens insida, 0,3 m in). Innerväggarna ritas separat som fasta 1,0 m langa streck fran eldstadens sidomittpunkt, utan att pafallet med pilen koordineras. Nar en innervagg ar vald i omrade A pekar pilen fortfarande forbi den — rakt till yttervaggen.

- JS: `_eldRitaPilarTvaNarmasta` kallar `eldTvaNarmastaVaggar(xm, ym, rg)` → `_eldRektTillSegment` itererar bara segment i `eldInnerCoords || eldLocalCoords` (yttervaggens insida), inte `_eldInnervInit().sidor`.
- Python: `_tva_narmasta_m(display_poly, ex, ey, riktning_grad)` i `startklart/rules/placering_zoner.py` ar strukturellt likadan — bara `_ring(inner)` ar input, aldrig innerväggsegmenten.
- Innerväggen ritas separat utan att samverka med pilen (`_eldRitaInnervaggarUrSvar` + `_rita_innervagg`): de placerar en 1,5 m lang streckad linje vid `cx + v * ELD_GRANS_M` oavsett var yttervaggen ligger.

| fil | rad | typ | vad som maste andras |
|---|---|---|---|
| static/js/eldstad.js | 1472-1490 | a (produktion) | `eldTvaNarmastaVaggar` behover tacka valda innervaggssidor (`_eldInnervInit().sidor`) och mater till ett syntetiskt vagsegment pa `cx + v * ELD_GRANS_M`, inte bara `eldInnerCoords` |
| static/js/eldstad.js | 1532-1540 | a | `_eldRitaPilarTvaNarmasta` ska kunna rita pilen till *innervagg* i stallet nar sidan ar vald, med samma text-funktion `_eldPilText` |
| static/js/eldstad.js | 1645-1686 | a | `_eldRitaInnervaggarUrSvar` far ersattas av, eller lagga till, en modell dar innerväggens position ar kand (sa pilen kan trade mot den) |
| startklart/rules/placering_zoner.py | 160-180 | a | `tva_narmasta_m` behover ett parallellt lage dar innervaggssegment (dvs. sidor + ELD_GRANS_M) laggs till ringens segmentlista |
| startklart/generators/planritning_inomhus.py | 426-459 | a | PDF-sidan ritar pil fran `_tva_narmasta_m` och innervagg fran separata `_rita_innervagg`-anrop; samma koordinering behovs — pilen ska landa pa innervaggen nar den ar vald |
| startklart/routes/eldstad.py | 1-200 | b | Routen skickar `innervagg_sidor` till PDF (vaggsvar['sidor']) — ingen andring, bara spara mellan skarm och PDF |
| tests/test_pilar_kant_363.py | 50-205 | b (vantar) | `test_tre_avstand_matchar_tva_narmasta_pa_samma_vagg` pavisar sidomitt↔horn-matchning for yttervagg; nytt test maste bevisa att pilen vid vald innervagg landar pa innervaggen, inte yttervaggen |
| tests/test_innervagg_etikett_361.py | 103-140 | b | Testar innerväggsetikettens placering ovan ritningen — inga pilen-mot-innervagg-asserteringar har |
| tests/test_planritning_pilar_355.py | 37-130 | b | Testar att PDF har tva pilar och text matchar server — fangar inte innervaggens roll |
| tests/test_steg3_355.py | 201-291 | b | Testar att UI har tva pilar med formatet `N,N m` — matar mot yttervagg, inte innervagg |
| tests/test_etiketter_overlapp_362.py | 112-166 | b | Testar overlapp mellan pil-/innervagg-/A-etiketter men inte pilens riktning |
| tests/test_innervagg_server_356.py | 35-144 | b | PDF-innervaggrad + 400-svar vid ogiltigt innervagg-falt; ingen pil-riktningstest |

**Namn pa funktioner som berors:**
`static/js/eldstad.js`: `eldTvaNarmastaVaggar`, `_eldRektTillSegment`, `_eldHornpunkter`, `_eldRiktningForMatning`, `_eldRitaPilarTvaNarmasta`, `_eldRitaPilVagg`, `_eldRitaInnervaggarUrSvar`, `_eldInnervInit`, `_eldSetInnervFinns`, `_eldToggleInnervSida`.
`startklart/rules/placering_zoner.py`: `tva_narmasta_m`, `_rect_till_segment`, `hornpunkter`, `inre_poly`.
`startklart/generators/planritning_inomhus.py`: `_draw_planritning_content` (block 426-459), `_rita_pil_vagg`, `_rita_innervagg`.
`startklart/routes/eldstad.py`: `vaggsvar['sidor']` + `innervagg_sidor`-split.

---

## Punkt 2 — pil och raden `Yttervagg inom 1 m: ...` ska visa samma varde

**Observerat (session 365 steg3_dra_iphone, Lahall 10,6 x 13,7):** av4 = `{bakom: 0.055, framfor: 7.498, vanster: 0.285, hoger: 1.169}`, pil = ["0,0 m", "0,0 m"], rad = `bakom 5 cm; vanster 28 cm`.

**Observerat (session 365 pres_steg3_placering, iPhone):** pil `0,6 m` / `1,6 m`, rad `bakom 66 cm`.

**Orsak:** Pilen och raden anvander olika matmetoder *och* olika avrundning. Det ger samma varde nar eldstaden ar paralell med vaggen (sidomitt = horn), men olika varde nar hornet ligger narmare vaggen an sidomitten (snappad mot horn, roterad eldstad, lutad vagg) — och alltid olika avrundning (floor-till-dm vs round-till-cm).

- Pilen (JS och Python):
  - `eldTvaNarmastaVaggar` → `_eldRektTillSegment` returnerar `(d, foot, start)` dar `start` ar narmaste punkten pa eldstadens rektangel (`_eldHornpunkter`). Det ar oftast ett **horn**, inte sidomittpunkt.
  - `_eldPilText(d)` resp. `pil_text_m(d)` rundar **nedat** till hel decimeter: `floor(d * 10 + 1e-9) / 10`.
- Raden `Yttervagg inom 1 m: ...` (bara JS):
  - `eldFyraAvstand` + `eldStralavstand` matar fran **sidomittpunkt** rakt ut i resp. riktning (`bakom`, `framfor`, `vanster`, `hoger`).
  - `_eldByggKandText(av4)` formaterar `Math.round(d * 100) + ' cm'`.

Berakning for samma hornnara placering i Lahall (output/kartlaggning_366/berakning_punkt2.py):
```
cx,cy=(1.000, 12.500) rg-auto=180.0
tre_avstand (sidomitt): bak=0.450  vanster=0.600  hoger=11.900
tva_narmasta (horn):    bak=0.450  vanster=0.600  (dvs lika i rakt lage)
pil=0,4 m / 0,6 m     kand-cm=45 / 60
```
Och for ratt rundning:
```
pil_text_m(0.665) = 0,6 m   (floor nedat)
round(0.665*100) = 66       (round till narmast)
```

**Specen i 366 skriver "0,66 ska bli 0,7".** `pil_text_m` rundar nedat → `0,6 m`. Att gora `0,7 m` kraver att pilens avrundning byts till `round(d*10)/10`.

| fil | rad | typ | vad som maste andras |
|---|---|---|---|
| static/js/eldstad.js | 762-777 | a | `eldFyraAvstand` (sidomittsmatning) — om pilen *ska* matcha raden maste JS pekningen antingen (a) matta rakt ut som sidomitten eller (b) ersattas av `tva_narmasta` + round-till-cm (dvs. ta bort funktionen) |
| static/js/eldstad.js | 826-837 | a | `_eldByggKandText` (`Math.round(d*100) + ' cm'`) — eller rakna om till `Math.round(d*10)/10 + ' m'` sa samma format kan jamforas |
| static/js/eldstad.js | 1472-1490 | a | `eldTvaNarmastaVaggar` + `_eldRektTillSegment` ger hornpunkt-start — maste byta till sidomitten (eller samma matmetod som raden) |
| static/js/eldstad.js | 1492-1498 | a | `_eldPilText` (`floor` nedat till dm) — maste byta till `round` till narmaste dm om siffran ska vara samma |
| startklart/rules/placering_zoner.py | 160-180 | a | `tva_narmasta_m` likaledes — sidomitt eller horn, en metod maste galla bada |
| startklart/rules/placering_zoner.py | 183-190 | a | `pil_text_m` floor nedat — maste matcha JS och radens round |
| startklart/rules/placering_zoner.py | 103-116 | b | `tre_avstand_m` (sidomitt rakt ut) — anvands av PDF-raden; ar kallan till radens siffra |
| startklart/generators/planritning_inomhus.py | 433-436 | a | `_rita_pil_vagg` far pil_text_m — matas med annan funktion om beslut tas |
| tests/test_steg3_355.py | 272-291 | b | `test_avrunding_nedat_till_decimeter` + `test_ui_och_server_samma_tva_varden` — fryser nedat-rundning + overens UI/PDF; bada maste skrivas om nar formel andras |
| tests/test_planritning_pilar_355.py | 67-73 | b | `test_pil_text_avrundar_nedat` — fryser `pil_text_m(0.19)='0,1 m'`; andras |
| tests/test_placering_zoner_319.py | 24-130 | b | `test_stralavstand_*`, `test_kand_yttervagg_inom_1_m` — matcher radens matmetod; andras om raden byter metod |
| tests/test_pilar_kant_363.py | 50-205 | b | `test_pil_matar_fran_kant_vastra_vagg`, `test_tre_avstand_matchar_tva_narmasta_pa_samma_vagg`, `test_ui_och_pdf_samma_tva_varden_mitt` — asserteringar maste om pil-funktionen byter formel |
| tests/test_innervagg_etikett_361.py | 125-140 | b | `test_pilvarden_samma_skarm_och_pdf`, `test_pilvarden_kant_mot_vastra_vagg` — maste om pil-funktionen byter formel |

**Namn pa funktioner som berors:**
`static/js/eldstad.js`: `eldFyraAvstand`, `eldStralavstand`, `_eldByggKandText`, `eldTvaNarmastaVaggar`, `_eldRektTillSegment`, `_eldHornpunkter`, `_eldPilText`, `_eldRitaPilarTvaNarmasta`, `_eldRitaPilVagg`.
`startklart/rules/placering_zoner.py`: `tre_avstand_m`, `stralavstand_m`, `tva_narmasta_m`, `_rect_till_segment`, `hornpunkter`, `pil_text_m`.
`startklart/generators/planritning_inomhus.py`: block i `_draw_planritning_content` som anropar `_tva_narmasta_m` + `_pil_text_m`, dvs. rader 426-436.

---

## Punkt 3 — steg 3 pa dator: flamman bredvid, A fel plats, omradet syns knappt

**Observerat (output/kartlaggning_366/steg3_dator_1440_dsf2_info.txt):**
```
cv_native 560 x 400           cv_rect 560 x 400     (ingen CSS-skala)
ov_rect  630 x 400             (overlay 70 px bredare)
wrap_rect 632 x 402
flam.style.left=39.6%  →  flam_rect.l = 643.5 (relativ overlay)
scale 22.82, offX 158.9        → 50% av canvas = 280 px, flam borde ligga 280 px fran canvas-vanster
```
Faktiskt flam-centrum i canvas-koordinater: `(643.5 - cv.l) + 11 (halv) = 249.5` → **27.7 px for langt till hoger** i canvas-pixlar; motsvarar brevid eldstadens orange rektangel.

**iPhone 390 (output/kartlaggning_366/steg3_iphone_info.txt):** `cv_rect 390 x 278.56`, `ov_rect 390 x 278.56` → *samma* bredd. Overlay-elements `%` mappar 1:1 till canvas-pixlar → flamman landar ovanpa rektangeln.

**Orsak:** `#eld-canvas` i CSS har bara `max-width: 100%` i basen (static/css/main.css:247). Den media-regel som satter `width: 100%` finns bara under `@media (max-width: 767.98px)` (static/css/main.css:399). Pa dator (>= 768 px viewport) renderas canvasen i sin native-storlek 560x400 px. `.floorplan-wrap` ar en flex/block-container utan explicit max-width → den expanderar till kolumnens full bredd (632 px i vart test, kan vara mer). Overlayn (`.eld-overlay { position: absolute; left:0; top:0; width:100%; height:100% }`) stracker sig over hela wrap-ytan, inte over canvasens 560 px. `_eldOverlayAdd/_eldOverlayAddFlamma` satter `left: canvasX / cv.width * 100 + '%'` — procent-satsen tolkas av overlayn som procent av overlayns bredd (= wrap-bredden), inte canvasens bredd → systematisk offset.

**Observationer bekraftar att det INTE handlar om:** `devicePixelRatio` (samma symptom dsf 1 och 2), eller `viewBox` (canvas har ingen SVG viewBox).

| fil | rad | typ | vad som maste andras |
|---|---|---|---|
| static/css/main.css | 245-248 | a | `#eld-canvas` behover width/height som matchar overlayn pa dator (t.ex. `display:block; max-width:100%; height:auto` + `.floorplan-wrap { max-width: 560px }` eller `canvas { width: 100% }` for alla breakpoint) |
| static/css/main.css | 398-401 | a | mobil-regeln `#eld-canvas { width: 100% }` + `.floorplan-wrap { margin: 0 -16px; border-radius: 0 }` — pa dator maste wrap antingen vara 560 px bred eller canvas 100% av wrap |
| static/js/eldstad.js | 1208-1220 | a (alt.) | `_eldOverlayAdd` mappar via `canvasX / cv.width` — kan matcha overlayn via `cv.getBoundingClientRect()` i stallet for prosentuell position |
| static/js/eldstad.js | 1245-1258 | a (alt.) | `_eldOverlayAddFlamma` — samma orsak och losning |
| static/js/eldstad.js | 538-540 | b | `_eldMobil()` matchar media-fragan `(max-width: 767.98px)` — kan behova bli samma brytpunkt eller tas bort |
| static/js/eldstad.js | 1500-1530 | b | `_eldRitaPilVagg` placerar pil-labels via `_eldOverlayAdd` → samma felvag; rattning i overlay-mappningen fixar bada |
| static/js/eldstad.js | 1612-1618 | b | `_eldRitaAInsideOmrade` kallar `_eldOverlayAdd('eld-zbl', ...)` → berors |
| static/index.html | 989-992 | b | `.floorplan-wrap` → `<canvas id=eld-canvas>` + `<div id=eld-overlay>` — markup troligen ororlig |
| tests/test_iphone_steg3_329.py | 97-150 | b (test) | `test_zbl_ingen_overlapp_och_inom_polygon` + `test_zbl_transparent_bakgrund_ingen_ram` kor pa iPhone 390 → fangar aldrig datorbuggen |
| tests/test_frontend_kontrakt.py | 76-108 | b | HTML-kontrakt — fangar inte dator-vyn |
| tests/test_mobilzoom_331.py | 109-225 | b | Testar `_eldMobil()` + zoom — berors ej |
| tests/test_rattning_320.py | 120-150 | b | iPhone 390 — ger lagsta mobil-hojd men fangar inte dator-overlay |
| tests/test_eldstad_flamma_274.py | 39-53 | b | Testar att flam-SVG finns i HTML — fangar inte placering |
| tests/test_flamma_planritning_336.py | 32-76 | b | Testar flamma i PDF — berors ej |

**Namn pa funktioner som berors:**
`static/js/eldstad.js`: `_eldOverlayAdd`, `_eldOverlayAddFlamma`, `_eldOverlayClear`, `_eldRitaPilVagg`, `_eldRitaInnervaggarUrSvar`, `_eldRitaAInsideOmrade`, `_eldZonLabelPos`, `_eldMobil`, `_eldHelaHusetVy`.
CSS: `.floorplan-wrap`, `#eld-canvas`, `.eld-overlay`, `.eld-pil-label`, `.eld-innerv-label`, `.eld-zbl`, `.eld-eldbl`.

---

## Punkt 4 — planritningens PDF rester

**(a) Rumsnamnet ritas over yttervaggen vid notch.** (0160 Lahall 12:9 nara vastra vaggen.)

- `_rumslabel_pos` (startklart/generators/planritning_inomhus.py:332-376) raknar en offset-riktning fran feet (pilarnas fotpunkter) och gar 10 iterationer med `off *= 0.8` tills `inner.contains(Point)` ar sann. Villkoret `inner.contains` kraver att punkten ligger innanfor den inre polygonen (0,3 m fran yttervaggen). Nar byggnaden har en notch (hus med L-form) kan `inner.contains` vara sann *vid* yttervaggens kant pa notchens motsatta sida — i den riktningen traffar labeln valvet strax innanfor yttervaggen. Marginal till yttervagg ar inte sakerstalld (bara 0,3 m fran insidan).
- Specen kallar det "over yttervaggen vid notch" — observerat i presentation/pres_planritning.png nar byggnaden ar ratt mot sydvast.

**(b) En vald innervagg som klipps helt syns inte.**

- `_rita_innervagg(ax, cx, cy, dvec, bran, clip_poly=inner_poly)` (planritning_inomhus.py:257-284) klipper streck 1,5 m langt mot inner_poly med Shapely `LineString.intersection`. Nar innervaggens punkt `(px, py) = cx + dvec * 1.0` ligger utanfor `inner_poly` (hornnara placering) blir hela segmentet utanfor → `seg.is_empty = True` och return utan att rita.
- Bevis: `_eldSnapRektTillInre` snappar eldstadens *hornpunkter* till insidan av inre polygonen — vid snappad position ar sidomitten i vissa fall utanfor eller mycket nara inre polygonens kant, och `_eldInnervInit` ger `(ex + v * halv, ey + v * halv)` + 1,0 m utat. For hornnara placering ligger den punkten utanfor inner_poly, och alla kandidat-linjer klipps bort.

**(c) Etiketten `0,6 m` ligger over pilens start och eldstaden.**

- `_rita_pil_vagg(ax, cx, cy, foot, label, lab_idx, start)` placerar labeln pa `mx, my = (sx+fx)/2.0, (sy+fy)/2.0` med `off = max(0.18, L * 0.08) * sign`. Nar `L` (pilens langd) ar liten blir `off` fast 0.18 m — mindre an eldstadens djup (0.5 m) + extra marginal. Labeln hamnar da pa pilens mittpunkt vilket overlappar eldstaden/startpunkten vid korta pilar.
- iPhone-bilden pres_planritning har 0,6 m som pilen gar 0,6 m fran eldstadens kant — mittpunkten ligger pa cx+0.3 m rakt bakom eldstaden som ar 0.5 m djup.

| fil | rad | typ | vad som maste andras |
|---|---|---|---|
| startklart/generators/planritning_inomhus.py | 332-376 | a | `_rumslabel_pos` behover kriterium "inner.contains" + mimmum avstand (t.ex. 0,5 m) fran yttervagg. Testa med flera kandidater och falla tillbaka pa centroid av inre polygonen |
| startklart/generators/planritning_inomhus.py | 257-284 | a | `_rita_innervagg` tyngdpunkten ska flyttas inat polygonen om `seg.is_empty`: antingen minska langden `L` tills intersection blir icke-tom, eller falla tillbaka pa fas i yttervaggens riktning med samma `GRANS_KAND_M` |
| startklart/generators/planritning_inomhus.py | 224-254 | a | `_rita_pil_vagg` offset-formeln `off = max(0.18, L * 0.08)` ar for liten; byt till `max(0.4, L * 0.15)` eller lagg labeln ortogonalt mot pilen *bortom* eldstadens kant |
| startklart/generators/planritning_inomhus.py | 320-329 | b | `_bokstav_a_pos` samverkar med rumslabelns `avoid_pt` — om rumsnamnet flyttas kan A behova rakna sig |
| startklart/generators/planritning_inomhus.py | 379-480 | b | `_draw_planritning_content` kallar alla ovanstaende — ingen direkt andring |
| startklart/rules/placering_zoner.py | 160-180 | b | `tva_narmasta_m` returnerar `(d, foot, start)` som pilen anvander — berors inte om bara layout flyttas |
| tests/test_planritning_rum_316.py | 64-100 | b | `test_rumsnamn_text_med` / `_utan` / `_overvaning` + `_pdf_a3` — kontrollerar att rumsnamnet finns, inte var |
| tests/test_planritning_rum_ui_316.py | 69-199 | b | UI-tester for rum — overvaning synliga / dolda; berors inte |
| tests/test_innervagg_server_356.py | 59-104 | b | `test_pdf_innehaller_innervaggrad_ja`, `test_pdf_text_ingen_overlapp_via_window_extent` — kontrollerar overlapp mellan text och legend, inte rumsnamn mot yttervagg eller innervaggens synlighet |
| tests/test_innervagg_etikett_361.py | 47-100 | b | `test_pdf_innervaggrad_ingen_overlapp_med_legend`, `test_pdf_a_och_rumsnamn_ingen_overlapp` — bekraftar overlapp A↔rumsnamn, inte vagg↔rumsnamn |
| tests/test_planritning_pilar_355.py | 75-130 | b | `test_pdf_text_ingen_overlapp_via_window_extent` + ui/server-matchning — fangar inte pil-label-overlapp mot eldstad |
| tests/test_etiketter_overlapp_362.py | 112-166 | b | UI-overlapp iPhone / dator — PDF berors inte |
| tests/test_pilar_kant_363.py | 139-165 | b | `test_ui_och_pdf_samma_tva_varden_mitt` — kontrollerar varden, inte layout |

**Namn pa funktioner som berors:**
`startklart/generators/planritning_inomhus.py`: `_rumslabel_pos`, `_rita_innervagg`, `_rita_pil_vagg`, `_bokstav_a_pos`, `_rita_omrade_runt_eldstad`, `_draw_planritning_content`.

---

## Punkt 5 — natt-grenar 2026-10-27, 2026-10-28, 2026-10-29

Alla tre grenar finns bade lokalt och pa origin, SHA matchar; alla ar helt ihopslagna i main (git log main..<gren> ar tomt). Kan raderas utan risk — gors i separat byggsession.

```
natt/2026-10-27  → 5183a388c89a24e47022c2827fcc342cb0306b91   origin: samma   merged in main: ja
natt/2026-10-28  → b19a2107ff9252738379521e48119315414f6b37   origin: samma   merged in main: ja
natt/2026-10-29  → d21df4d4ffca02da39c558132fd7358f1017aa1d   origin: samma   merged in main: ja
```

Overriga grenar (ej i scope): `gra/2026-10-24`, `natt/2026-10-19`, `natt/2026-10-19b`, `natt/2026-10-19c`, `natt/2026-10-20`, `natt/2026-10-22` — alla ocksa listade under `git branch --merged main` men berors inte.

| fil | rad | typ | vad som maste andras |
|---|---|---|---|
| — | — | c | Inga filer berors. Radering sker med `git branch -d` + `git push origin --delete`. Byggsession ska skrivas som ren shell + commit i STATUS |

---

## Forslag pa byggsessioner (hogst 5 beteckningar per session, ordning med beroenden)

### Session 367 — Pil och raden ger samma varde (Punkt 2)

Beslut: pilen och raden ska matta **sidomittpunkt rakt ut** (samma som dagens `tre_avstand_m`/`eldFyraAvstand`) och visa samma avrundning **till narmaste cm**, formaterade som `N,N m` nar labeln sitter i ritningen och `X cm` i raden. Materialfragan (brannbar) behalls.

Beroenden: ingen. Maste komma fore 368/370 for att resterande sessioner ska kunna sta pa stabilt mattalt.

Beteckningar: GA (JS matning), GB (JS text), GC (Python matning + pil_text), GD (PDF rendering), GE (tester).

Tillatna testandringar: tests/test_pilar_kant_363.py, tests/test_steg3_355.py, tests/test_planritning_pilar_355.py, tests/test_innervagg_etikett_361.py, tests/test_placering_zoner_319.py

### Session 368 — Pil at innervagg nar den ar vald (Punkt 1)

Beslut: nar `innervagg_sidor` innehaller framfor/bakom/vanster/hoger ska pilen pa den sidan peka mot innervaggens linje (vid `cx + v * ELD_GRANS_M`) i stallet for yttervaggens insida. Innerväggens linje maste da ha en kand position som pilen kan hamta.

Beroenden: 367 maste vara klar (matmetoden som andras i 367 anvands har).

Beteckningar: HA (innervagg-pos som funktion), HB (eldTvaNarmastaVaggar inkluderar innervaggar), HC (PDF tva_narmasta_m same), HD (`_rita_innervagg` koordineras med `_rita_pil_vagg`), HE (tester).

Tillatna testandringar: tests/test_pilar_kant_363.py, tests/test_innervagg_etikett_361.py, tests/test_steg3_355.py, tests/test_planritning_pilar_355.py

### Session 369 — Steg 3 pa dator: canvas = overlay-bredd (Punkt 3)

Beslut: pa dator ska canvasens visade bredd matcha overlayns bredd (eller tvartom). Enklaste losningen ar att satta `.floorplan-wrap { max-width: 560px; margin: 0 auto }` + `#eld-canvas { width: 100%; height: auto }` pa alla brytpunkter, sa procentkoordinaterna i overlayn alltid matchar canvasens visade pixlar. Vrida eller skala i matning behovs inte.

Beroenden: ingen. Kan koras parallellt med 367/368 om de inte rorer samma CSS.

Beteckningar: KA (CSS), KB (JS `_eldMobil` kontroll), KC (tester).

Tillatna testandringar: tests/test_etiketter_overlapp_362.py, tests/test_iphone_steg3_329.py, tests/test_frontend_kontrakt.py, tests/test_rattning_320.py

### Session 370 — Planritningens PDF: rumsnamn, innervagg, pil-label (Punkt 4)

Beslut: (a) `_rumslabel_pos` far minimum 0,5 m avstand till yttervagg; (b) `_rita_innervagg` krymp `L` tills intersection blir icke-tom (alt. flyttar in startpunkten); (c) `_rita_pil_vagg` okar label-offset och undviker eldstadens bounding box.

Beroenden: 367 maste vara klar (`_rita_pil_vagg` fallet baseras pa den avrundning som bestams i 367).

Beteckningar: LA (rumslabel-flyttning), LB (innervagg-fallback), LC (pil-label-offset), LD (tester).

Tillatna testandringar: tests/test_planritning_rum_316.py, tests/test_innervagg_etikett_361.py, tests/test_innervagg_server_356.py, tests/test_planritning_pilar_355.py, tests/test_pilar_kant_363.py

### Session 371 — Radera natt-grenar 2026-10-27, 2026-10-28, 2026-10-29 (Punkt 5)

Beslut: tre grenar raderas lokalt och pa origin. Ingen kodandring.

Beroenden: ingen.

Beteckningar: MA (lokalt), MB (origin), MC (verifiering), MD (STATUS-notering).

Tillatna testandringar: (inga)

---

## Sammanfattning

- Punkt 1-4 ar koncentrerade till `static/js/eldstad.js`, `static/css/main.css`, `startklart/rules/placering_zoner.py` och `startklart/generators/planritning_inomhus.py`.
- Punkt 5 ar bara `git`-operationer, inga filer.
- Testerna ar strukturerade sa att 367 (pil=rad) maste komma forst — annars faller tester i 368 och 370.
- Session 369 (steg 3 dator) ar helt separat (CSS/overlay) och kan koras parallellt.
