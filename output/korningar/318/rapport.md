# AVSLUTSRAPPORT \u2014 Session 318

STOPP efter ZU: punkt 5 i specen (`output/spec/318b_placering_vaggzoner.md`, 7255 B) kraver att den gamla vaggvarningsrutan `#eld-nara-vagg` goms i KUNDFLODE=1 nar den nya A/B/C-panelen finns. Tva befintliga tester bygger pa att rutan ar synlig under KUNDFLODE=1; andringen kraver nya forvantningar. Inga rader `Tillatna testandringar` finns i prompten -> STOPP efter ZU och ZY. Ingen produktkod andrad.

## ZU \u2014 baslinje och kartlaggning

Nyckelord: BASLINJE. Status: STOPP (punkt 5 kraver ny forvantan i tva befintliga tester).

```
7255 /Users/max/StartKlart/output/spec/318b_placering_vaggzoner.md
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
ba5abfd22075134e809bd9d83a4e53addc7000ea
ba5abfd22075134e809bd9d83a4e53addc7000ea
BASLINJE anvander HEAD ba5abfd22075134e809bd9d83a4e53addc7000ea
BASLINJE OK
DEPLOY_GODKAND.anvand
KLAR
KOR
PAGAR
fortsatt.md
prompt.md
```

Kartlaggning:
- Placeringsklicket: `static/js/eldstad.js:530-548` (`cv.addEventListener('click', ...)` -> `eldSnapTillInre` -> `eldPlacement` + `_eldUppdateraNaraVagg`).
- Gamla vaggvarningsrutan: `static/index.html:973` (`<div id='eld-nara-vagg' class='warn-box hidden'>`); JS `static/js/eldstad.js:733-754` `_eldUppdateraNaraVagg` visar/doljer rutan under KUNDFLODE=1.
- `eldNearestWall`: `static/js/eldstad.js:783-792` (matter mot `eldInnerCoords`).
- FormData `placement_x/y`: `static/js/eldstad.js:1033-1034, 1370, 1574`.
- Planritningens avstandspil: `startklart/generators/planritning_inomhus.py:106-120` (`ax.annotate('', xy=(near_x, near_y), xytext=(ex, ey), arrowprops=dict(arrowstyle='<->', color='#2244AA', lw=1.2), zorder=6)` + text `'%.2f m' % dist` i mitten).

Befintliga tester som skulle behova andras av punkterna 1-7:

```
tests/test_steg3_nara_yttervagg.py:85-97
  test_nara_vagg_visar_ruta (KUNDFLODE=1, placement=(5.0, 0.3))
  nuvarande forvantan:
    v['hidden'] is False
    '0 cm' in v['text']
    '50 cm' in v['text']
    'ar vaggen av brannbart material' in v['text'].lower()
  konflikt: punkt 5 kraver att #eld-nara-vagg ar hidden i KUNDFLODE=1
  nar nya A/B/C-panelen finns.

tests/test_planritning_rum_ui_316.py:111-139
  test_vaggvarning_matt_fran_inre_linjen (KUNDFLODE=1, placement=(5.0, 0.3))
  nuvarande forvantan:
    '0 cm' in document.getElementById('eld-nara-vagg').textContent
  konflikt: samma panel-regel som ovan \u2014 rutan ska vara hidden.
```

STOPP efter ZU. Max fragas om nya forvantningar till dessa tva tester (eller om ett `Tillatna testandringar`-tillagg i prompten).

## ZV \u2014 backend

Nyckelord: stralavstand. Status: EJ KORD (STOPP efter ZU).

Backend-andringar (nya FormData-falt `eld_riktning_grad`, `vagg_bak_finns/cm/brannbar`, `vagg_vanster_...`, `vagg_hoger_...`, `ytterv_material`; serverklamp av `object_pos` till inre polygonen; borttagning av avstandspilen i `_draw_planritning_content`; kontroll att rubriken inte klipps i A4-PDF; nya tester i `tests/test_placering_zoner_318.py` for stralavstand rak + vriden byggnad, kand yttervagg <=1 m, omradesklippning, textraden for tre fall, PDF A3/skala oforandrad): inte paborjad.

## ZW \u2014 frontend

Nyckelord: omrade. Status: EJ KORD (STOPP efter ZU).

Frontend-andringar (pointer-events-drag av eldstaden, touch-action:none, automatisk riktning av baksidan mot narmaste inre kant, Vrid 90° relativt den kanten, A/B/C-omraden 1 m ut klippta mot inre polygonen, kort-fragor med Ja/Nej (obligatorisk) + avstand 0-100 cm + brannbar Ja/Nej/Vet ej, ytterv_material-fragan nar minst en kand yttervagg, nollstallning vid flytt/vrid, FormData-falten, iPhone 390 utan sidrullning, nya Playwright-tester i `tests/test_placering_zoner_ui_318.py`): inte paborjad.

## ZX \u2014 bevis

Nyckelord: e2e_318. Status: EJ KORD (STOPP efter ZU).

Lokal server, 0117 MARGRETELUND 13:4 (vriden) och 0160 LAHALL 12:9 \u2014 tre fall vardera (horn mot tva ytterv, mot en yttervagg, mitt i rummet med A Ja 30 cm brannbar + B Nej + C Nej), skarmbilder av steg 3 dator och iPhone + planritnings-PNG i `output/e2e_318/`: inte paborjad.

## ZY \u2014 avslut

Nyckelord: granska. Status: OK.

- STATUS.md: ny session 318 overst, `Senast uppdaterad: 2026-10-29 (session 318)`, session 315 flyttad till `docs/status_arkiv.md`. STATUS.md 19 924 B (<20 000). `test_docs_storlek` passerar (`5 passed in 0.09s`).
- Commit `docs: STOPP session 318 (punkt 5 kraver andrade testforvantningar)` med STATUS.md + `docs/status_arkiv.md` + `output/korningar/318/rapport.md`. Push main.
- `python3 scripts/spegla_docs.py`.
- Server orord i hela sessionen (ingen uppstart). Port 8000: fri.
- `python3 scripts/granska.py --session 318 --bas ba5abfd` sist. VPS: ej kontrollerad.

```
.....                                                                    [100%]
5 passed in 0.09s
```

```
To https://github.com/MaxWallin/StartKlart.git
   ba5abfd..9d77f18  main -> main
Speglat 36 filer till /Users/max/StartKlart/output/docs
SKREV /Users/max/StartKlart/output/granskning/318.md
```

Fallna kommandon (fran `output/granskning/318.md`):

```
2026-10-29T17:48:00Z  exit=1  lsof -i:8000
```

Orsak: `lsof -i:8000` utan traffar har exit 1 (ingen server pa 8000; forvantat under STOPP-session utan uppstart).

HEAD lokalt: `9d77f18dcd7d81f6f49ad2ae6a6c5dee4cbdf604`.
origin/main: `9d77f18dcd7d81f6f49ad2ae6a6c5dee4cbdf604`.
VPS: ej kontrollerad.

## Forslag

1. **Hook som flaggar when kundflodesregel i spec kolliderar med befintligt test under KUNDFLODE=1** (nytta: fanga stopp som 315 och 318 tidigare \u2014 bade har en spec-regel om kundflode och ett test under KUNDFLODE=1; risk: liten) \u2014 enkel grep i `scripts/hooks` som kor nar en ny spec laggs i `output/spec/` och letar efter `KUNDFLODE=1` i tester som ror samma UI-id (`eld-nara-vagg`, `eld-rum-ov` osv). Flagga som paminnelse i prompten innan Claude startar sessionen.
2. **`Tillatna testandringar`-rad som pekar pa testets exakta rad + nya forvantan** (nytta: STOPP-sessioner som 315 och 318 kan undvikas nar beslutet redan ar taget; risk: ingen) \u2014 Max lagger raden direkt i prompten innan start, Claude kor direkt. Komplement till dagens strikta regel.
3. **Prototyp-HTML laddas som fixture i Playwright-testet** (nytta: `output/spec/318_prototyp_placering.html` ar en referens for utseende och logik; en Playwright-fixture kan jamfora omraden/text med prototypen for att fanga drift under implementationen; risk: liten) \u2014 bygger inte in prototypen i produktionskoden; bara test-sida.
