# AVSLUTSRAPPORT — Session 480

Spec: `output/spec/480_innervagg_genom_yttervagg.md` (3512 B).
HEAD vid start: `240dd2170e4746be31f4f0f4992712ee96ac39fe` = origin/main.
Dagsession pa main, ingen deploy. KUNDFLODE=1 i tester.

## WD (baslinje)

Status: OK. Nyckelord: BASLINJE.

HEAD + storleksverifiering:

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/480_innervagg_genom_yttervagg.md
    3512 /Users/max/StartKlart/output/spec/480_innervagg_genom_yttervagg.md
$ bash scripts/k.sh git rev-parse HEAD && bash scripts/k.sh git rev-parse origin/main
240dd2170e4746be31f4f0f4992712ee96ac39fe
240dd2170e4746be31f4f0f4992712ee96ac39fe
```

Kartlaggning: steg 3 har INGEN separat 'rita egna innerväggar'-funktion med endpoints/drag. Innervagglinjen i canvas kommer ur `eldZonerSvar.sidor` + `_eldInnervaggSegment` (eldstad.js:1592) som ger en fast perpendikular linje med halv_langd=`ELD_INNERVAGG_HALV_LANGD_M=0.75` m centrerad `ELD_GRANS_M=1.0` m fran eldstadens sida. `_eldRitaInnervaggarUrSvar` (eldstad.js:1794) ritade hela segmentet utan klippning mot `eldInnerCoords`. Serversidan: `_hitta_innervagg_linje` (planritning_inomhus.py:438) klipper redan mot `inner`, men ingen defensiv dubbelklippning i ritningsloopen (planritning_inomhus.py:685-688).

Reproduktion via Playwright/riktiga flodet (0160 LAHALL 12:9 rektangel 10.6x13.7; inre y-min=0.3, x-min=0.3) — eldstad (3.0, 0.9) + sida='vanster' + rg=0:

```
$ bash scripts/k.sh python3 output/korningar/480/baslinje_pw.py
{
  "rapport": [
    {
      "sida": "vanster",
      "e0": [ 2.25, -0.3999999999999999 ],
      "in0": false,
      "e1": [ 3.75, -0.3999999999999999 ],
      "in1": false
    }
  ],
  "inner_bbox_y": [ 0.3, 13.399999999999999 ]
}
```

Nominellt segment `(2.25, -0.4)-(3.75, -0.4)` — helt utanfor inre polygonen (y_min=0.3). Baslinjebild `output/e2e_480/fore_dator.png` simulerad: `eldInnerCoords=eldLocalCoords.slice()` sa klippningen inte triggas -> lila innervagg-linje ritas genom vanstra ytterväggen vid (0.9, 7.0) (0,6 m-piltext + 'Innervagg'-etikett), eldstad sitter i nedre vanstra hornet.

## WE (rattning)

Status: OK. Nyckelord: innervagg.

Klient — `static/js/eldstad.js`:
- Ny `_eldKlippSegmentTillInre(x0,y0,x1,y1)`: samlar alla edge-korsningar (t-varde 0-1) mot `eldInnerCoords`, sorterar, splittar i delintervall vars mittpunkt kollas med `eldPtInInner`; returnerar lista `[[x,y,x,y], ...]`. Inga `eldInnerCoords` -> originalsegment.
- `_eldRitaInnervaggarUrSvar`: kor det nominella segmentet genom hjalparen och ritar varje delsegment separat. Tom lista -> ingen ritning for sidan.

Server — `startklart/rules/placering_zoner.py`:
- Ny `klipp_segment_till_inre(x0,y0,x1,y1,inner)`: `shapely.LineString.intersection(inner)` -> lista av (x0,y0,x1,y1)-tuples (hanterar LineString + MultiLineString + tom + exception).

Server — `startklart/generators/planritning_inomhus.py`:
- Importerar `klipp_segment_till_inre`.
- Forsvar-i-djupet runt `inner_wall_lines`-ritningen i `_draw_planritning_content`: varje linje intersectas mot `inner_poly.buffer(1e-7)` fore `ax.plot`, sa boundary-fallback ur `_hitta_innervagg_linje` inte ryker; varje LineString/MultiLineString-del ritas separat.

Ingen placerings- eller regelandring. Payload och e-tjanstfalt oforandrade.

Verifiering efter fix (partiell + helt utanfor samt PDF-klippning):

```
$ bash scripts/k.sh bash -c "PYTHONPATH=. python3 output/korningar/480/pdf_och_partial.py"
{
  "pw_extrem_dator": [ { "sida": "vanster", "nominal": [2.25, -0.4, 3.75, -0.4],
                         "subs": [], "alla_inne": true } ],
  "pw_partiell_dator": [ { "sida": "vanster", "nominal": [0.15, 5.7, 1.65, 5.7],
                           "subs": [ [0.3, 5.7, 1.65, 5.7] ], "alla_inne": false } ],
  "pdf": { "pdf": ".../planritning.pdf", "linje_langd": 0.9, "is_normal": false,
           "inner_covers": true },
  "server_klipp_partiell": { "nominal": [0.15, 5.7, 1.65, 5.7],
                             "klipp": [ [0.3, 5.7, 1.65, 5.7] ], "alla_inne": true }
}
```

(pw_partiell `alla_inne=false` kommer av att `eldPtInInner` ray-casts exakt pa boundary ger ambiguous — server-raden `alla_inne=true` ar den auktoritativa; shapely.covers tol 1e-7.)

Montorsflodet (KUNDFLODE=0): samma kodvag anvands (`_eldRitaInnervaggarUrSvar` + serverns planritning); ingen gren-logik pa innervagg. Montorsflodet far alltsa samma rattning (redovisat).

## WF (tester, bilder, avslut)

Status: OK. Nyckelord: granska.

Nytt `tests/test_innervagg_klipp_480.py` (11 tester): 5 enhet pa `klipp_segment_till_inre` (helt inne, korsar, helt utanfor, andpunkt pa inre linjen, L-form) + 1 pa `innervagg_segment` i LAHALL-horn + 1 pa `_hitta_innervagg_linje` over flera placeringar — alla med `inner.buffer(1e-7).covers(line)`, tolerans 1e-6. Playwright dator 1440 + iPhone 390 (2 scenarier x 2 viewports = 4 tester): helt utanfor-fallet (eldstad (3.0, 0.9) sida='vanster') -> subs tom; partiellt fall (eldstad (0.9, 7.0) sida='vanster') -> alla delsegment inne i inre polygonen.

Testkorning (lokal server KUNDFLODE=1, filer som ror innervagg + planritning + frontend_kontrakt + docs_storlek):

```
$ bash scripts/k.sh bash -c "PYTHONPATH=. python3 -m pytest tests/test_innervagg_klipp_480.py tests/test_innervagg_356.py tests/test_innervagg_etikett_361.py tests/test_innervagg_server_356.py tests/test_pil_innervagg_369.py tests/test_planritning_pilar_355.py tests/test_planritning_rum_316.py tests/test_planritning_rum_ui_316.py tests/test_pdf_layout_370.py tests/test_frontend_kontrakt.py tests/test_docs_storlek.py"
...
============ 125 passed, 4 skipped, 6 warnings in 379.79s (0:06:19) ============
```

(De 4 skipped ar sedan tidigare i `test_pdf_layout_370.py` — inte infort av 480.)

Bilder via riktiga flodet i `output/e2e_480/`:
- `fore_dator.png` (1440 viewport, bugg simulerad): lila innervagg-linje med etiketten 'Innervägg' och 0,6 m-pil gar genom vanstra yttervaggen; eldstad i nedre vanstra hornet; stracka-prickad inre linje syns innanfor ytterväggen men lilja korsar den.
- `efter_dator.png` (1440): eldstad pa samma plats (0.9, 7.0), lila linje stannar vid den stracka-prickade inre linjen (0,3 m-pil syns); innervagg inte langre genom ytterväggen.
- `efter_iphone.png` (390): samma som efter_dator pa iPhone.
- `planritning.png` (120 dpi ur generators-API): 'Planritning – Eldstad (skala 1:100) LAHALL 12:9', legend 'Ytterväggens insida' + 'Brandavstand 500 mm', 'VARDAGSRUM'-etikett, eldstad i nedre vanstra hornet med brandavstandsring 0,5 m och 0,3 m-pil nerat, texten under: 'Innervägg inom 1 m fran eldstaden: vanster'.

Alla bilder oppnades med Read och verifierats visuellt.

Commit + push:

```
$ bash scripts/k.sh git commit -m "480: ... "
[main 25bad2c] 480: innervagg i steg 3 klipps mot inre polygonen pa klient och i planritningens generator
 6 files changed, 317 insertions(+), 16 deletions(-)
 create mode 100644 tests/test_innervagg_klipp_480.py

$ bash scripts/k.sh git push origin main
To https://github.com/MaxWallin/StartKlart.git
   240dd21..25bad2c  main -> main
```

STATUS.md uppdaterat (session 480 overst, session 476 flyttad till `docs/status_arkiv.md`; 17 261 B / 20 000 B; 3 sessionsrubriker). spegla_docs kor OK (37 filer). Servern stoppad. `scripts/granska.py --session 480 --bas 240dd2170e4746be31f4f0f4992712ee96ac39fe` sparat i `output/granskning/480.md`.

## Forslag

- Lagg `logs/server.pid` i `.gitignore` (dyker upp som untracked efter `server.sh start`).
- UPGMA — om den verkliga avsikten med Max meddelande om "egna innervaggar" ar en interaktiv ritnings/drag-funktion for anvandaren, maste den implementeras separat (existerar inte i dag). Nuvarande rattning sakrar att den auto-ritade segmentlinjen fran `sidor`-valet aldrig gar genom ytterväggen; samma klippnings-hjalpare kan aterbrukas nar en interaktiv funktion byggs.

HEAD lokalt / origin / VPS:
- HEAD lokalt: `25bad2c00176ca4f7567ed1ca565bd6934e6b6ee`
- origin/main: `25bad2c00176ca4f7567ed1ca565bd6934e6b6ee`
- VPS: ej kontrollerad.
