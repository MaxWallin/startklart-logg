# AVSLUTSRAPPORT — Session 331

Spec: `output/spec/331_mobilzoom_steg3.md` (4705 bytes).

## BK — ändring

Nyckelord: BASLINJE. Status: OK.

Spec-storlek + baslinje:
```
    4705 /Users/max/StartKlart/output/spec/331_mobilzoom_steg3.md
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
922e2692d265c591b2a01cd7285fc2d053858eec
922e2692d265c591b2a01cd7285fc2d053858eec
BASLINJE OK
```

Krav `output/ko/330/KLAR`:
```
KLAR
KOR
PAGAR
fortsatt.md
prompt.md
```

Kartläggning av eldScale/eldOffX/Y/eldToCanvas/klick (319): canvas-ritningen i `static/js/eldstad.js` räknar om i `eldSetBuilding` (nu via `_eldHelaHusetVy()`): `scaleX = (560-88)/eldBW`, `scaleY = (400-88)/eldBH`, `eldScale = min(scaleX, scaleY)`, offsets centrerar byggnaden. `eldToCanvas(xm, ym) = [eldOffX + xm*eldScale, eldOffY + (eldBH - ym)*eldScale]`. `eldFromCanvas` inverterar. Klick-handler (sedan 319) kallar `_placeAt(cx, cy) -> eldFromCanvas -> eldPtInPoly -> eldSnapTillInre -> eldPlacement`. Pointer-drag använder samma transform.

Ändringar (bara `static/js/eldstad.js` + `static/index.html` + ett nytt test + ett e2e-skript):

1. **Zoomläge** (`static/js/eldstad.js`): ny `eldZoom`-flagga + konstanter `ELD_ZOOM_HALV_M=2.0`/`ELD_ZOOM_MARG_M=1.0`. Ny `_eldMobil()` returnerar `window.matchMedia('(max-width: 767.98px)').matches`. Ny `_eldHelaHusetVy()` räknar om `eldScale/eldOffX/eldOffY` för hela byggnaden, sätter `eldZoom=false` och döljer knappen. Ny `_eldZoomVid(x, y)` sätter `eldScale` enligt en 4,0×4,0 m ruta centrerad på (x, y) klampad mot `[-1, eldBW+1] × [-1, eldBH+1]`, flyttar offsets så (x, y) hamnar i canvasens mitt, sätter `eldZoom=true` och visar `#eld-zoom-ut`. Bara aktiv när `_KUNDFLODE && _eldMobil()`. Ny `eldAterstallVy()` = `_eldHelaHusetVy() + eldDrawCanvas()`.

2. **Hook i placering**: `_placeAt` kallar `_eldZoomVid(snap[0], snap[1])` efter att `eldPlacement` satts, före `eldDrawCanvas`. Pointerup efter drag kallar `_eldZoomVid(eldPlacement.x, eldPlacement.y)` + `eldDrawCanvas` när `eldZoom===true`. `eldSetBuilding` byter inline-skala mot `_eldHelaHusetVy()` + nollställer `eldPlacement`.

3. **Dim-labels döljs i zoom**: `eldDrawCanvas` ritar byggnadens 10,0 m / 14,0 m-mått bara när `!eldZoom`. Skalstock och N-pil ritas som förut.

4. **HTML-knapp** (`static/index.html`): `<button type='button' id='eld-zoom-ut' class='btn-ghost hidden' style='margin-bottom:8px' onclick='eldAterstallVy()'>Visa hela huset</button>` direkt efter `.floorplan-wrap`, före `.floorplan-hint`.

5. **Begränsning**: zoomläget slås bara på av riktiga pointer-events (`_placeAt` + `pointerup`). Testers `evaluate`-anrop som sätter `eldPlacement/eldScale/eldOffX/eldOffY` direkt (session 329:s `_satt_canvas`) rör inte `eldZoom` — befintliga tester (329 m.fl.) är opåverkade.

Nytt test `tests/test_mobilzoom_331.py` (4 Playwright, viewport 390x844 + 1280x800, kräver localhost:8000):
- `test_mobil_klick_aktiverar_zoom`: 390x844, 10x14 m-byggnad, dispatcha `MouseEvent('click', ...)` motsvarande meter (5, 7) → `eldZoom===true`, `eldScale >= 50` (observerat ca 78), `#eld-zoom-ut` ej `.hidden`, tre `.eld-zbl` finns; för varje label beräknas zonens 4 hörn i meter (samma formel som `_eldRitaZoner`) och label-position via `_eldZonLabelPos`; punkt-i-polygon på label-meter mot zonhörn passerar för A/B/C; ingen `.eld-zbl`-rect överlappar `.eld-eldbl`-rect.
- `test_visa_hela_huset_atersaller_vyn`: samma setup + klick, sedan klick på `#eld-zoom-ut` → `eldZoom===false`, knapp dold, alla fyra byggnadshörn ligger i canvasens 0..560 × 0..400.
- `test_dator_ingen_zoom`: 1280x800, samma 10x14 m + klick (5, 7) → `eldZoom===false`, knapp dold.
- `test_drag_i_zoom_flyttar_eldplacering`: 390x844, 10x14 m + klick (5, 7) sätter zoom; sedan `PointerEvent('pointerdown'/'pointermove'/'pointerup')` på eldstadens canvas-position + 50 CSS-px höger → `eldPlacement.x` ökar med minst 0,1 m, `|dy| < 0,3 m`.

Första körningen av berörda tester (med `KUNDFLODE=1` i server-env) gav 9 failed i `test_frontend_eldstad_behavior.py` (fasadsektionen flyttas till steg 4 under KUNDFLODE=1, så `_fasad_synlig` i de 9 testerna returnerade false). Bekräftat att samma 9 fel finns på main (`git stash` + ny körning gav `9 failed, 23 passed in 57.82s`). Server startades om utan env-flagga och berörda tester gick då alla:
```
73 passed, 5 warnings in 348.74s (0:05:48)
```
0 failed, 0 skipped.

Fyra skärmbilder i `output/e2e_331/` (iPhone 390x844):
```
        7439  horn_12x9.png
        8001  liten_skala_10x14_efter_atersall.png
        9315  liten_skala_10x14_nara_vagg.png
        8452  mitt_rum_12x9.png
```

Visuell kontroll (Read):
- `mitt_rum_12x9.png`: zoom aktivt, flamman i orange ruta mitt i canvasen. A över, B höger, C vänster — alla står inuti sina skuggade områden med god läsbarhet.
- `liten_skala_10x14_nara_vagg.png`: zoom aktivt, flamma + luckpil, A hamnar en bit utanför byggnadspolygonen till vänster (djupet mot väggen är ~0,2 m, under minOffset 0,9 m — samma beteende som 329 vid liten skala), B och C syns tydligt. Skalstock "1 m" synlig.
- `liten_skala_10x14_efter_atersall.png`: hela 10×14 m-byggnaden syns med dim-labels "10,0 m" och "14,0 m". Zoom-knapp dold.
- `horn_12x9.png`: hörnplacering (0.6, 0.6), eldstaden snappad till inre linjen. A och C blir "kända väggar" (< 1 m), bara B visas som fråga med texten "2 cm" för väggen bakom.

## BL — avslut

Nyckelord: granska. Status: OK.

STATUS.md 331 överst (`Senast uppdaterad: 2026-10-30 (session 331)`), session 326 flyttad till `docs/status_arkiv.md` (överst):
```
   17835 STATUS.md
```
`test_docs_storlek`:
```
5 passed in 0.10s
```

Commit och push:
```
[main f6eb5e7] feat(session331): mobilzoom runt eldstaden i steg 3
 6 files changed, 416 insertions(+), 34 deletions(-)
 create mode 100644 scripts/e2e_331.py
 create mode 100644 tests/test_mobilzoom_331.py
To https://github.com/MaxWallin/StartKlart.git
   922e269..f6eb5e7  main -> main
```

`spegla_docs.py`:
```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

Server stoppad; port 8000 fri:
```
stoppad
```
(`lsof -i:8000` returnerar exit 1 utan träffar — porten är fri.)

`granska.py --session 331 --bas 922e269`:
```
SKREV /Users/max/StartKlart/output/granskning/331.md
```

Rapport också skriven till `output/korningar/331/rapport.md`. VPS: ej kontrollerad.

Fallna kommandon (ur `output/granskning/331.md`):
- 2026-10-30T13:21:45Z — pytest-berörda med `KUNDFLODE=1` i server-env (9 failed i test_frontend_eldstad_behavior; pre-existerande, bekräftat via git stash).
- 2026-10-30T13:28:19Z — pytest `test_frontend_eldstad_behavior` på main utan ändringar (9 failed, 23 passed) — bekräftar att felen är pre-existerande.
- 2026-10-30T13:36:29Z — `python3 scripts/e2e_331.py` med `wait_until='networkidle'` timeout; bytt till `load`.
- 2026-10-30T13:37:32Z — samma skript med `wait_until='load'` timeout; bytt till `domcontentloaded` + 60s timeout + 800 ms vänta.
- 2026-10-30T13:41:56Z — `lsof -i:8000` exit 1 (porten fri; normalt beteende).
- 2026-10-30T13:42:02Z — `lsof -i:8000` exit 1 (porten fri; normalt beteende).

```
f6eb5e7105f7d17365629e26b78a312595e8fc6b  HEAD lokalt
f6eb5e7105f7d17365629e26b78a312595e8fc6b  origin/main
```

VPS: ej kontrollerad.

## Förslag

1. Flytta pre-existerande fallet i `test_frontend_eldstad_behavior.py` (9 tester som bygger på att fasadsektionen ligger i steg 2) till en skip under `KUNDFLODE=1`, eller kör dem alltid utan env-flaggan; i dag är testfilen känslig för hur lokal server startats och det ger risk för falska positiva fel vid framtida sessioner som startar servern med `KUNDFLODE=1`.
2. Lägg till en Playwright-fixture som delar en `page` mellan testerna i `tests/test_mobilzoom_331.py` (var sin `with sync_playwright()` idag) så suiten går fortare och Chromium-starten återanvänds — samma mönster rekommenderades i session 329 förslaget men gäller fortfarande.
3. Zoomläget använder ett hårdkodat `window.matchMedia('(max-width: 767.98px)')`. En gemensam konstant `MOBILGRANS_PX = 768` eller `startklart/config.js` skulle göra breakpoint synkroniserad med CSS-breakpointen `@media (max-width: 390px)` i `main.css` (där eldbl/zbl-storlekar byts). I dag ligger de olika gränserna på två ställen.
