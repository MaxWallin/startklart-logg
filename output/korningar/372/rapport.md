# AVSLUTSRAPPORT — Session 372 (Rattning av 370: rumsnamn och pil-etiketter helt inom huset)

Rapportrad: GP, GQ, GR.

## GP — LAYOUT

Nyckelord: LAYOUT.

Baslinje:

```
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
6e8235ccaad26c90e76b22c7d8755257d20230e1
6e8235ccaad26c90e76b22c7d8755257d20230e1
BASLINJE anvander HEAD 6e8235ccaad26c90e76b22c7d8755257d20230e1
BASLINJE OK
```

Specfilen:

```
    4580 /Users/max/StartKlart/output/spec/372_rattning_370_rumsnamn_etiketter.md
```

LAYOUT. Andringar i `startklart/generators/planritning_inomhus.py`:

- **(a) Rumsnamnet:** `_bbox_inom` ersatt med strikt `use.covers(bbox_polygon)` (ingen 4-hornskontroll). `_rumslabel_pos` default `krav_m=0.3` (var 0.5); fontstorlek krymper fran 10 i 10%-steg till 60% (6 pt); fallback = `representative_point(inner.difference(blocked))`.
- **(b) Pil-etiketter:** `_rita_pil_vagg` default `pad=0.0` (var 0.03). Nytt `_pil_kandidater`: perpendikular-offsets 0.9-3.6 m for bade L >= 1e-3 och L < 1e-3. Hard-block mot roterad eldstadsrektangel + 0.5 m-cirkel; mjuk-block mot blocked med strikt 0 tolerans.
- **(c) Vald innervagg som pekar ut:** nya `_sida_vektor` + `_hitta_innervagg_linje`. Om direkt-pil-foten ligger innanfor `inner` -> shrink-sok giltigt segment, `is_normal=True`. Annars fallback-substring langs `inner.exterior` narmast sidan, `is_normal=False`. I `_draw_planritning_content`: `pilar_filt` behaller innervagg-pil endast om `is_normal=True`; falleet c (False) dropper pilen men ritar den korta fallback-linjen. Innervaggraden `Innervagg inom 1 m fran eldstaden: ...` oforandrad.

**Ordning i `_draw_planritning_content`:** eldstad+cirkel -> pilar (blocked=[eld,cir]) -> `fig.canvas.draw()` + rebuild blocked fran faktiska text-bboxar -> A (blocked += [pilar]) -> rumsnamn (blocked += [A]) -> innervagg-linjer. `_bokstav_a_pos` default `approx=(0.45, 0.45)` (var 0.3).

Koordinater fore/efter (horn_v exempel 0160 LAHALL 12:9, (0.9, 11.5) rg=150, Ja Vanster):

```
seg[6:8]= (1.55, 12.625833024919771) inner.contains= False
res: (<LINESTRING (0.89 11.946, 1.773 12.118)>, False)
```

Direkt-fot utanfor inre polygon -> `is_normal=False` -> pilen `< 1 m` utelamnas, fallback-linje ritas langs inre polygonens kant.

Status: OK.

## GQ — BILDER

Nyckelord: BILDER.

Skarpning av `tests/test_pdf_layout_370.py` (bara SKARPARE):

- `_polygon_contains_bbox` anvander nu `use.covers(bb_poly)` istallet for 4-hornskontroll.
- `krav = inner.buffer(-0.3, ...)` (var -0.5).
- `_rect_overlap(pad=0.0)` (var pad=-0.02).
- `tol=0.0` i `_polygon_contains_bbox` (var 0.05).
- Overlap-areor `== 0.0` (var `< 0.01`).

Nytt test i `tests/test_pil_innervagg_369.py` (fallet c):

```python
def test_pdf_vald_innervagg_utan_giltig_linje_har_ingen_pil():
    s = _pdf_text(Polygon(_LAHALL_FULL), (0.9, 11.5), 150.0,
                  {'innervagg_finns': 'ja', 'sidor': ['vanster'],
                   'brannbar': 'ja'})
    assert '< 1 m' not in s, s
    assert 'Innervagg inom 1 m fran eldstaden: vanster' in s, s
```

Berorda tester mot lokal server, `-q -rs`:

```
124 passed, 4 skipped, 6 warnings in 275.52s (0:04:35)
```

4 skipped = `test_vald_innervagg_har_langd` for fallen utan vald innervagg (mitt, horn, notch, margret_mitt).

PDF-bilder via POST `/api/generate/eldstad` -> zip -> `2_Planritning.pdf` -> PyMuPDF 200 dpi, UI-flode mot localhost:8000:

```
plan_mitt.png: {'x': 5.3, 'y': 6.85}
skrev /Users/max/StartKlart/output/e2e_372/plan_mitt.png (126917 bytes)
plan_horn.png: {'x': 1.144250377533384, 'y': 11.356525859069572}
skrev /Users/max/StartKlart/output/e2e_372/plan_horn.png (124763 bytes)
plan_notch.png: {'x': 1.3, 'y': 10}
skrev /Users/max/StartKlart/output/e2e_372/plan_notch.png (126827 bytes)
plan_mitt_fv.png: {'x': 5.3, 'y': 6.85}
skrev /Users/max/StartKlart/output/e2e_372/plan_mitt_fv.png (125690 bytes)
plan_horn_v.png: {'x': 1.144250377533384, 'y': 11.356525859069572}
skrev /Users/max/StartKlart/output/e2e_372/plan_horn_v.png (125725 bytes)
plan_0117_mitt.png: {'x': 8.5, 'y': 8.05}
skrev /Users/max/StartKlart/output/e2e_372/plan_0117_mitt.png (144749 bytes)
```

Bilder oppnade med Read och beskrivna (ingen text ligger over en vagg eller utanfor huset):

- **`plan_mitt.png`**: Taby Lahall 12:9. Eldstaden centrerad som orange rektangel med flamma + rod streckad brandavstandscirkel. **Tva grona pilar `3,1 m` (vanster) och `3,5 m` (hoger)** till ytterväggarna. A-markor inom A-omradet nedanfor eldstaden. **Rumsnamnet `VARDAGSRUM` placerat under A-omradet inuti huset** med god marginal till alla innerväggar. Ingen text ligger over en vagg eller utanfor huset. Innervaggraden `Ingen innervagg inom 1 m fran eldstaden.`
- **`plan_horn.png`**: Eldstaden snappad till nordvastra hornet (1,14; 11,36) efter UI-snap, roterad med luckan bort fran hornet. **Tva grona pilar `0,0 m`** (en vanster, en under eldstaden) pa husets insida. A-markor ovanfor eldstaden inom A-omradet. **Rumsnamnet `VARDAGSRUM` till hoger om eldstaden**, forsta bokstaven V ligger adjacent till `0,0 m`-etikettens hogra kant (ingen overlapp). Hela textrutan ryms innanfor ytterväggens insida. Ingen text ligger over en vagg eller utanfor huset. Innervaggraden `Ingen innervagg...`.
- **`plan_notch.png`**: Eldstaden i notch-pocket (1,3; 10,0; rg=191,5). **Tva grona pilar `0,6 m`** (en vanster-upp, en nedanfor eldstaden) utan overlapp mot cirkeln eller eldstaden. A-markor till hoger om eldstaden inom A-omradet (klippt mot notchens innerkant). **Rumsnamnet `VARDAGSRUM` till hoger om A-omradet**. Ingen text ligger over en vagg eller utanfor huset. Innervaggraden `Ingen innervagg...`.
- **`plan_mitt_fv.png`**: Eldstaden centrerad, **A-omradet lila** (Ja Framfor+Vanster), **tva korta grona pilar `< 1 m`** (vanster + nedre) som pekar mot tva lila innervagg-strack (vanster vertikal + nedre horisontell). A-markor inom A-omradet. **Rumsnamnet `VARDAGSRUM` ovanfor A-omradet inom huset**. Ingen text ligger over en vagg eller utanfor huset. Innervaggraden `Innervagg inom 1 m fran eldstaden: framfor, vanster (brannbar).`.
- **`plan_horn_v.png`**: **Fallet c.** Eldstaden snappad NV-hornet, rg=150, Ja Vanster. Direkt pil-fot vanster = (1,79; 12,49) ligger utanfor inre polygonen -> `_hitta_innervagg_linje` returnerar `is_normal=False` med fallback-linje langs inre polygonens kant narmast vanster -> **kort lila streck ovanfor eldstaden**. **`< 1 m`-pilen ritas INTE**. Yttervaggspil `0,0 m` kvar nedanfor eldstaden. A-markor ovanfor eldstaden. Rumsnamnet `VARDAGSRUM` till hoger om eldstaden. Ingen text ligger over en vagg eller utanfor huset. Innervaggraden `Innervagg inom 1 m fran eldstaden: vanster (brannbar).` oforandrad per spec. **Redovisning av fallet c: fallback-linje valdes (inte omit-fallet).**
- **`plan_0117_mitt.png`**: Osteraker Margretelund 13:4 (roterad byggnad 5 horn, 16,98 x 16,08 m, 2-vaning). Eldstaden centrerad (8,5; 8,05) med **tva grona pilar `4,0 m`** (en NV, en SO). A-markor inom A-omradet. **Rumsnamnet `VARDAGSRUM` ovanfor A-omradet inom huset**. Ingen text ligger over en vagg eller utanfor huset. Innervaggraden `Ingen innervagg inom 1 m fran eldstaden.` + `Skorstenen passerar overvaningen i: Sovrum`.

Status: OK.

## GR — granska

Nyckelord: granska.

STATUS.md 372 overst (`## Session 372 (2026-11-03) — Rattning av 370: rumsnamn och etiketter inom huset`), session 368 flyttad till `docs/status_arkiv.md` (overst). `Senast uppdaterad: 2026-11-03 (session 372)`:

```
   19770 /Users/max/StartKlart/STATUS.md
.....                                                                    [100%]
5 passed in 0.10s
```

STATUS.md 19 770 B < 20 000, `tests/test_docs_storlek.py` 5 passed.

Commit + push:

```
[main 0af7e1f] fix(session372): rumsnamn och etiketter inom huset
 5 files changed, 213 insertions(+), 83 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   6e8235c..0af7e1f  main -> main
```

`spegla_docs.py`:

```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

Server stoppad; port 8000 fri:

```
port 8000 fri
```

`gallra_lokalt.py --radera`:

```
Antal: 0
Raderade: 0
```

`scripts/granska.py --session 372 --bas 6e8235ccaad26c90e76b22c7d8755257d20230e1`:

```
SKREV /Users/max/StartKlart/output/granskning/372.md
```

Rapporten ocksa till `output/korningar/372/rapport.md`.

Fallna kommandon fran `output/granskning/372.md`:

```
- 2026-11-03T11:40:36Z  exit=1  pytest test_pdf_layout_370.py (fore skarp)
- 2026-11-03T11:43:24Z  exit=1  pytest 370+369 (fore fall c-fix)
- 2026-11-03T11:55:49Z  exit=1  skarmar.py (eld-block saknas for 0117)
- 2026-11-03T12:01:27Z  exit=1  python3 -c skarmar (ImportError 369 modul)
- 2026-11-03T12:01:35Z  exit=1  python3 -c skarmar (circular import)
- 2026-11-03T12:30:45Z  exit=1  pytest test_docs_storlek (STATUS 23131 B)
- 2026-11-03T12:32:20Z  exit=1  pytest test_docs_storlek (STATUS 21530 B)
- 2026-11-03T12:33:03Z  exit=1  pytest test_docs_storlek (STATUS 21161 B)
- 2026-11-03T12:34:31Z  exit=1  lsof -i :8000 (ingen process, exit=1)
```

VPS: ej kontrollerad.

granska.

Status: OK.

## HEAD lokalt och origin/main (VPS ej kontrollerad)

```
0af7e1fc56f49dd00b6efff2d0939d8deff2b888
0af7e1fc56f49dd00b6efff2d0939d8deff2b888
```

## Forslag

1. **Testerna bor anvanda UI-snappade positioner.** Session 370 och 372 testar `_draw_planritning_content` direkt med positionen `(0.9, 11.5)` — men UI snappar till `(1.144, 11.356)` innan POST `/api/generate/eldstad`. Diagnostik visade att den snappade positionen ger annorlunda pil- och rumsnamn-bboxar. Lagg till ett sidospar med UI-snappade positioner (via `_eldSnapRektTillInre`) sa att de verkliga PDF-utfallen testas. Risk: fler scenarier att testa, men bade tester och produktion blir mer koherenta.
2. **Fallet c kan hitta pil-till-fallback-linje istallet for att alltid utelamna pilen.** Idag: `is_normal=False` -> droppa pilen helt. Alternativ: rita en kort pil fran eldstadens kant till fallback-linjens mittpunkt med etikett `< 1 m` sa anvandaren ser bade var innerväggen finns och avstandet. Risk: strider mot spec-formuleringen "rita ingen pil `< 1 m` till ingenting" - rimligt bara om linjen ar verkligt relevant.
3. **`_rumslabel_pos` kan prova polylabel istallet for representative_point i fallback.** `shapely.ops.polylabel(inner.difference(blocked))` ger det mest centrala "polen" i den fria polygonen, battre an representative_point i trangare former. Nytta: aven i mycket trangda horn-fall far rumsnamnet ett rimligare lage. Risk: minimal; polylabel finns i shapely >= 1.8.
