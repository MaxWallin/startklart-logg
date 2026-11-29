# AVSLUTSRAPPORT session 313

Nyckelord: nulage, skiss, granska.

## Fallna kommandon fran granska
- 2026-10-28T21:22:28Z `ls output/utredning_313/` exit=1 (mappen fanns inte an; skapades i nasta kommando med mkdir -p).
- 2026-10-28T21:23:54Z `python3 -c <geopandas>` exit=1 for MARGRETELUND 13:4 (fick AttributeError pa `MultiPolygon.exterior`; rattades i nasta prov med `p.geom_type`-check).
- 2026-10-28T21:25:32Z `python3 output/utredning_313/skiss.py` exit=1 (`ModuleNotFoundError: No module named 'startklart'`; rattades till `python3 -m output.utredning_313.skiss`).
- 2026-10-28T21:27:29Z `grep -n id="eld- static/eldstad.html` exit=2 (fel sokvag; filen heter `index.html`).
- 2026-10-28T21:34:08Z och 2026-10-28T21:34:13Z `git push origin natt/2026-10-28` exit=1 (`HTTP 400 ... Everything up-to-date`); rattades med `git config http.postBuffer 157286400` och tredje forsoket gick in `c9b7c46..b19a210`.

## YZ — nulage i koden

```
startklart/generators/planritning_inomhus.py:40-123  _draw_planritning_content
  :47  ax.fill(xs, ys, color='#F5F5DC', ...)      # ytterkonturen
  :48  ax.plot(xs, ys, 'k-', linewidth=2.5)
  :51-62  FancyBboxPatch '#FF6B00' + 'Eldstad'    # eldstad
  :63-68  Circle 0.5 m '#FF4444' streckad          # brandavstand
  :69-76  linje + markor + 'Skorsten'              # rokkanal/skorsten
  :86-100 pil '<->' + '%.2f m'                     # narmaste vagg
  :102-121 skala 1:100, titel, legend

startklart/generators/planritning_inomhus.py:126-165  generate_planritning_inomhus (PNG)
startklart/generators/planritning_inomhus.py:168-214  generate_planritning_inomhus_pdf (A4/A3)
startklart/api/lantmateriet.py:117,161-177           byggnadspolygon via GPKG find_byggnader_near
startklart/api/lantmateriet.py:45-50                 _to_poly: MultiPolygon -> storsta Polygon

static/index.html:923   <div class='wiz-panel' id='eldp3'>                # steg 3 Planritning
static/index.html:942-952  Rum-picker (Vardagsrum/Kok/Sovrum/Hall/Annat) + input 'eld-rum'
static/index.html:954-958  'Markera placering' + <canvas id='eld-canvas' 560x400>
static/index.html:960     'Byggnaden saknas i Lantmateriets data'
static/index.html:961     div id='eld-nara-vagg' (vaggvarning)

static/js/eldstad.js:439-456  click-handler: eldPlacement = {x,y}; eldNearestWall; 'Avstand till vagg: X.XX m'
static/js/eldstad.js:154-193  eldRumInit / eldRumValj / eldRumAnnatSync / eldRumReset
static/js/eldstad.js:640-661  _eldUppdateraNaraVagg: x_cm vs mod.avstand_bak/sida_brannbart_cm
static/js/eldstad.js:683-698  eldSegDist / eldNearestWall (point-to-segment i meter)
static/js/eldstad.js:700-759  eldDrawCanvas (ritar polygon pa canvas)
static/js/eldstad.js:861-910  POST /api/generate/eldstad: placement_x/y, rum, antal_vaningar, eldstad_vaning, polygon_json

Tester som berors av ritningsandring:
tests/test_placering.py:39-94      3 anrop av generate_planritning_inomhus (storlek > 5000)
tests/test_skala_pdf.py:113-139    generate_planritning_inomhus_pdf (A3-fall)
tests/test_max_justeringar_273.py:106   mock
tests/test_montor_tilluft.py:76         mock
tests/test_steg3_nara_yttervagg.py:44-96 _eldUppdateraNaraVagg i DOM

Skarmbilder:
output/utredning_313/steg3_dator.png     1366x900  127213 byte
output/utredning_313/steg3_iphone.png    390x844   108140 byte
```

Status: OK.

## ZA — skisser

```
output/utredning_313/skiss.py                     14 kB
output/utredning_313/0117_MARGRETELUND_13_4_V1.png  258888  V1.pdf  22290
output/utredning_313/0117_MARGRETELUND_13_4_V2.png  256951  V2.pdf  21786
output/utredning_313/0117_MARGRETELUND_13_4_V3.png  257856  V3.pdf  22361
output/utredning_313/0160_LAHALL_12_9_V1.png        136738  V1.pdf  21657
output/utredning_313/0160_LAHALL_12_9_V2.png        135365  V2.pdf  20847
output/utredning_313/0160_LAHALL_12_9_V3.png        145423  V3.pdf  21730
output/utredning_313/ui_skiss.png                   36589
Alla PNG < 500 kB, alla PDF < 1 MB.

Beskrivning V1 (0117 MARGRETELUND 13:4):
  Rombisk ytterkontur 51 grader vriden, dubbla linjer 0,3 m ger synlig ytterv tjocklek.
  Rummet (VARDAGSRUM) som 5,0 x 4,0 m rektangel med 0,1 m innervaggar langs
  nedre langsidan, textraden '5.0 x 4.0 m' under rumsnamnet, eldstad orange
  mot ytterv och streckad brandcirkel + pil 0.XX m.

V2: samma som V1 men utan '5.0 x 4.0 m'.

V3: rummet som ljusgra skuggad yta (0.5 alpha) i stallet for innervaggar.

Beskrivning for LAHALL 12:9 (0160): 12-hornig oregelbunden byggnad, inga rata
vaggar. Rektangul\u00e4rt rum sticker synbart utanfor konturen vid 2 horn \u2014
illustrerar att UI-lage A behover en snap-kontroll som avbryter vid overskridande.

UI-skiss ui_skiss.png: tre kolumner A/B/C i perspektiv ovanifran med 'VARDAGSRUM'
+ orange E-prick och text under om antal klick och mobilbeteende.
```

Status: OK.

## ZB — forslag och avslut

```
output/utredning_313/forslag.md    5,5 kB
  Rekommendation: V2 + UI A (prim) + C (fallback).
  Berorda filer:
    startklart/generators/planritning_inomhus.py:40-123,126-165,168-214
    startklart/server.py (ellanroparen i /api/generate/eldstad)
    static/index.html:942-971
    static/js/eldstad.js:430-460, 700-760, 861-910
  Tester:
    tests/test_placering.py, tests/test_skala_pdf.py,
    tests/test_max_justeringar_273.py:106 mock, tests/test_montor_tilluft.py:76 mock
    + nytt tests/test_planritning_rum_314.py (~6 tester)
  Storlek: ~3 sessioner (backend / frontend / regressions).
  Max beslut: obligatoriskt rum? rumsnamn fritext eller lista? UI-C i forsta slappet?
              rum nar byggnad saknas i Lantmateriet?

STATUS.md:  18289 byte  'Senast uppdaterad 2026-10-28 (session 313)', 313 overst,
            310 flyttad till docs/status_arkiv.md.
output/natt/2026-10-28.md uppdaterad: session 313-stycke overst.
test_docs_storlek: 5 passed in 0.12s.

Commit b19a210 'feat(session313): utredning + skisser for planritning med namngivet rum, ytterv 0,3 m'
Push: c9b7c46..b19a210 natt/2026-10-28 -> natt/2026-10-28  (efter http.postBuffer=157286400)

main: 3a8d720 (origin/main: 3a8d720)  ORORD
HEAD natt/2026-10-28: b19a2107ff9252738379521e48119315414f6b37 (origin: samma)

Server: stoppad.
scripts/granska.py --session 313 --bas c9b7c46 -> output/granskning/313.md
VPS: ej kontrollerad.
```

Status: OK.

## HEAD

```
HEAD natt/2026-10-28  b19a2107ff9252738379521e48119315414f6b37
origin/natt/2026-10-28 b19a2107ff9252738379521e48119315414f6b37
main lokalt           3a8d720199e69366fa7049f5e2572fd0d2d40204
origin/main           3a8d720199e69366fa7049f5e2572fd0d2d40204
VPS                   ej kontrollerad
```

## Forslag

- Till session 314: en bakgrundsfarg skilld p\u00e5 ytterv\u00e4ggarnas spalt (dubbla linjer med fyllning) kan tydliggora att det \u00e4r en v\u00e4gg \u2014 nytta: handlaggare l\u00e4ser inte spalten som rum / risk: tar visuell plats pa redan sm\u00e5 villor.
- `startklart/generators/planritning_inomhus.py` har 7+ argument i generate-funktionerna; en dict-paramater `rum=dict(coords=..., namn=..., lage=...)` f\u00f6re V2-landning gor framtida UI-\u00e4ndringar enklare \u2014 nytta: enklare signatur / risk: tv\u00e5 st\u00e4llen att h\u00e5lla synkade.
- Spar en PNG-pixelkontroll av rumsnamnet i steg 3-tester (st\u00f6rre regressionsskydd \u00e4n filstorlek) \u2014 nytta: fangar att rumsnamnet forsvinner / risk: fler bilder i repot.
