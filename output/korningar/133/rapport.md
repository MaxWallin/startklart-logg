# AVSLUTSRAPPORT — Session 133

## AA1 — baslinje

```
BASLINJE OK
cf8c7b7 docs: uppdatera CLAUDE.md och STATUS.md
432f16f feat(fasadritning): tak i langsidan, skorsten ur takytan, riktiga mattlinjer
3f67404 docs: uppdatera CLAUDE.md och STATUS.md
```

Status: **OK**.

## AA2 — beteckningens skrivsätt

a) `startklart/utils/beteckning.py:full_beteckning(trakt, block, enhet, kommunnamn)` title-casar `trakt` (via `.title()` när t ej är kommunnamn) och bygger `'<kommun> <trakt> <block>:<enhet>'`. Kundguidens `_bet_utan_kommun` tar den strängen och strippar kommunprefixet. Situationsplanen får beteckningen färdigformaterad från `routes/eldstad.py:514` via `full_beteckning(trakt, block, enhet, _kommunnamn)`.

b) `fasadritning.py` importerar `full_beteckning` och ersätter `_bet_utan_kommun`:

```
delar = bet.rsplit(' ', 1)
...
full = full_beteckning(trakt, block, enhet, kn)
if kn and full.lower().startswith(kn.lower() + ' '):
    return full[len(kn) + 1:]
```

Tester:
```
tests/test_fasadritning_aa.py::test_aa2_bet_lahall PASSED
tests/test_fasadritning_aa.py::test_aa2_bet_med_kommunprefix PASSED
tests/test_fasadritning_aa.py::test_aa2_bet_menja PASSED
tests/test_fasadritning_aa.py::test_aa2_bet_utan_kommun PASSED
tests/test_fasadritning_aa.py::test_aa2_bet_i_pdf_versaler PASSED
```

c) pdftotext på `output/e2e_133/0160/fasadritning.pdf` innehåller `Täby kommun` och `Lahäll 12:9`:

```
Täby kommun
Lahäll 12:9
Skala 1:100 (A4)
```

Status: **OK**.

## AA3 — väderstreck

a) `byggnad_matt`-vinkeln: `math.degrees(math.atan2(lang_dy, lang_dx))` normaliserad till `[0, 180°)` — grader räknat från positiva x-axeln (öster), motsols. `fasad_vaderstreck(vinkel_grader, sida)` följer den: `lang_dir = (cos(v), sin(v))`, långsidans normaler är `(-lang_dy, lang_dx)` och `(lang_dy, -lang_dx)` (perpendicular), gavelns normaler är `±lang_dir`. Compass bearing `= 90 - degrees(atan2(dy, dx))`. Väljer normal med minst bearing-skillnad till 180° (söder) för långsida och 90° (öster) för gavel. Mappar bearing till åtta väderstreck med 45°-steg.

b) Vyernas rubriker: `_vy_rubrik('langsida', vaderstreck, med_planskiss)` → `'Fasad mot <v> (långsida)'` + optional `(A)` / `(B)`.

c) Tester vinklar 0, 45, 90, 135, 180:

```
tests/test_fasadritning_aa.py::test_aa3_vaderstreck_0 PASSED
tests/test_fasadritning_aa.py::test_aa3_vaderstreck_45 PASSED
tests/test_fasadritning_aa.py::test_aa3_vaderstreck_90 PASSED
tests/test_fasadritning_aa.py::test_aa3_vaderstreck_135 PASSED
tests/test_fasadritning_aa.py::test_aa3_vaderstreck_180 PASSED
tests/test_fasadritning_aa.py::test_aa3_vinkel_fran_byggnad_matt_0 PASSED
```

Status: **OK**.

## AA4 — planskiss

a) `_rita_planskiss(fig, pap_w_mm, pap_h_mm, polygon, skorsten_punkt, lang_normal, gavel_normal)` ritar polygonens riktiga hörn (SWEREF 99 TM, +Y upp = norr) i skala max 1:200, märkt `Planskiss 1:200`. En norrpil (`N`) i övre vänstra hörnet, skorstenens läge som fylld kvadrat, och A/B-pilar längs valda fasaders normalvektorer.

b) `rita_fasadritning(d)` tar valfria `d['polygon']` (lista av hörn) och `d['skorsten_punkt']` (x,y). `med_planskiss = bool(polygon) and skorsten_punkt is not None`. Saknas de ritas ingen planskiss och ingen väderstreck:

```
tests/test_fasadritning_aa.py::test_aa4_utan_polygon_ingen_planskiss PASSED
tests/test_fasadritning_aa.py::test_aa4_med_polygon_vaderstreck PASSED
tests/test_fasadritning_aa.py::test_aa4_planskiss_text PASSED
```

c) Alla fem fastigheter får plats på A4 (`sidformat=A4`, 841.9 × 595.3 pt per pdftotext mediabox).

Status: **OK**.

## AA5 — skorstenens beskrivning och formvarning

a) `d['skorsten_beskrivning']` (valfri sträng) skrivs i båda vyerna under `Skorsten` och som egen rad `Skorsten: <text>` i ritningshuvudet. PDF för 0160_beskrivning:

```
Skorsten
Stålskorsten, svart, Ø 150 mm
...
Skorsten: Stålskorsten, svart, Ø 150 mm
```

b) `meta['formavvikelse'] = round(1 - polygon.area / minimum_rotated_rectangle.area, 2)`; `meta['form_varning'] = formavvikelse > 0.15`. Ingen text på ritningen.

c) Tester:

```
tests/test_fasadritning_aa.py::test_aa5_formavvikelse_rektangel PASSED
tests/test_fasadritning_aa.py::test_aa5_formavvikelse_lform PASSED
tests/test_fasadritning_aa.py::test_aa5_skorsten_beskrivning_i_pdf PASSED
tests/test_fasadritning_aa.py::test_aa5_formvarning_lform PASSED
```

Status: **OK**.

## AA6 — riktiga byggnader

`scripts/e2e_131_fasad.py` skickar `polygon = list(poly.exterior.coords)` + `skorsten_punkt = (centroid.x, centroid.y)`. Resultat per fastighet (rubriker ur pdftotext, formavvikelse och form_varning ur meta, sidformat och PNG-storlek):

```
0160 LAHÄLL 12:9: 'Fasad mot väster (långsida) (A)', 'Fasad mot söder (gavel) (B)', formavvikelse=0.06, form_varning=False, A4, PNG 117 322
0188 MARUM 8:32:  'Fasad mot sydost (långsida) (A)',  'Fasad mot nordost (gavel) (B)', formavvikelse=0.00, form_varning=False, A4, PNG 122 522
0115 HACKSTA 1:14: 'Fasad mot sydväst (långsida) (A)', 'Fasad mot sydost (gavel) (B)',  formavvikelse=0.00, form_varning=False, A4, PNG 125 875
0117 MARGRETELUND 13:4: 'Fasad mot sydost (långsida) (A)', 'Fasad mot nordost (gavel) (B)', formavvikelse=0.00, form_varning=False, A4, PNG 123 847
0162 MENJA 6:    'Fasad mot söder (långsida) (A)',  'Fasad mot öster (gavel) (B)',   formavvikelse=0.06, form_varning=False, A4, PNG 122 006
0160 (beskrivning): 'Fasad mot väster (långsida) (A)', 'Fasad mot söder (gavel) (B)', skorsten_beskrivning='Stålskorsten, svart, Ø 150 mm', A4, PNG 131 461
```

Status: **OK**.

## AA7 — svit, dokument, commits, granskning

Hela sviten med server igång i standardmiljö:

```
2047 passed, 1 skipped, 38 warnings in 469.14s (0:07:49)
```

Neon-vakten (grep -c 'ANVAND INTE PRODUKTIONS-DB UNDER TESTER' logs/k.log) — grep returnerade `0`, exit 1 (ingen träff), redovisas som fallet kommando nedan:

```
0
```

pilotklart.py:

```
Totalt: 5/5 PASS
```

sok_personnummer.py:

```
Inga personnummer hittade.
```

kontrollera_integritet.py:

```
RESULTAT: OK
```

Server stoppad:

```
stoppad
```

Dokumenten: STATUS.md 17 160 B, CLAUDE.md 29 943 B (under 20 000 / 30 000 B). Session 130 flyttad till `docs/status_arkiv.md`, session 133 ligger överst i STATUS.md. `docs/ref/fasadritning_utredning.md` har nytt avsnitt 'Ritmotor, session 133'; `docs/ref/tester.md` har rad för `test_fasadritning_aa.py` (18 tester). docs-storlekstest:

```
5 passed in 0.06s
```

Commits:

```
38d4c13 feat(fasadritning): vaderstreck, planskiss, beteckning via full_beteckning, formavvikelse
f888a5f docs: uppdatera CLAUDE.md och STATUS.md
```

Push:

```
   cf8c7b7..38d4c13  main -> main
   38d4c13..f888a5f  main -> main
```

Spegling:

```
Speglat 26 filer till /Users/max/StartKlart/output/docs
```

Granska:

```
SKREV /Users/max/StartKlart/output/granskning/133.md
```

## FALLNA KOMMANDON

```
- 2026-10-13T07:54:22Z  exit=1
  cmd: grep -c ANVAND INTE PRODUKTIONS-DB UNDER TESTER logs/k.log
  sista: 0
- 2026-10-13T08:02:42Z  exit=1
  cmd: python3 -m pytest tests/test_docs_storlek.py -q
  sista: 1 failed, 4 passed in 0.10s
```

Kommentar: första är grep som returnerar 1 när inga träffar — värdet 0 är det förväntade (ingen produktions-DB-användning i loggen). Andra var CLAUDE.md 30 038 B vid första körningen; rättat genom att förkorta tillägg under 'Regler i produkten som inte får brytas' till 29 943 B, därefter `5 passed`.

## SKIPPADE

```
- 2026-10-13T07:46:27Z  1 skipped (hel svit)
- 2026-10-13T08:02:42Z  0 skipped
- 2026-10-13T08:02:57Z  0 skipped
```

Status: **OK**.

## HEAD lokalt / origin / VPS

```
HEAD lokalt: f888a5fbef6d75cec3831ff785a97b3451cbf468
origin/main: f888a5fbef6d75cec3831ff785a97b3451cbf468
VPS: e0afc27 (oförändrad, kontrolleras inte)
```

## Förslag

1. Full-beteckning blir ömtåligt när trakt innehåller flera ord (`'TÄBY LAHÄLL 12:9'` som trakt). Lägg en explicit `kort_beteckning(beteckning, kommunnamn)`-funktion i `utils/beteckning.py` som delar både kommunprefix och block/enhet säkert — importeras av både fasadritning och kundguide; en enda funktion för alla handlingar.
2. A/B-pilarna på planskissen pekar i fasaders normalvektors riktning men inte alltid mot närmaste polygon-sida (för L-formade hus kan de hamna vid utbyggnader). För en skarp koppling: projicera `v_lang_normal` och `v_gav_normal` på polygonens exterior för att hitta pilens landningspunkt.
3. `form_varning=True` är i meta men visas inte för granskaren. En notis i ritningshuvudet (`OBS: utbyggnader ritas som rektangel`) när formavvikelsen passerar tröskeln skulle hjälpa granskaren se att ritningen är approximativ innan vi är klara med L-stöd.
