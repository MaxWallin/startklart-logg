# 562 — Kartlaggning: hur skorstenens lage satts i dag

## Dagens flode (eldstad = skorsten rakt ovanfor)

### Indata
- Frontend `static/index.html:1027-1052` + `static/js/eldstad.js:566-763`: anvandaren klickar/drar `eld-canvas` och satter `eldPlacement = {x, y}` i lokala byggnadskoordinater (sweref minus minx/miny, m).
- Formulardata skickas som `placement_x`, `placement_y` till `/api/generate/eldstad` och `/api/eldstad/fasad_forhandsvisning`.

### Backend-mappning
- `startklart/routes/eldstad.py:1511-1517` klampar `placement_x/_y` till inre polygon via `_klampa_placement_till_inre`.
- `startklart/routes/eldstad.py:326-370` `_bygg_fasad_dict`: `_tpx, _tpy = polygon.bounds[0] + placement_x, bounds[1] + placement_y` (varldskoord). `fasad_geometri.skorsten_lage(target_poly, (_tpx, _tpy))` projicerar pa OBB-axlar och ger `skorsten_x_m, skorsten_y_m` (OBB-lokalt). Klampas till `0 <= s <= byggnads_bb_langd`.
- Resultat: `d['skorsten_x_m']`, `d['skorsten_y_m']` = eldstadens placering i OBB-koord (dagens antagande: skorsten over eldstad).

### Ritningar
- `startklart/generators/fasadritning.py:1648-1670` `rita_fasadritning`:
  - `befintlig`: `d['_px'] = d['skorsten_x_m']`, `d['_py'] = d['skorsten_y_m']`, `_a_punkt_m = 0`, `_genomforing_orsak = None`, `_genomforing_text = None`.
  - `invandig`: anropar `startklart.rules.skorsten_genomforing.genomforing(takform, bredd, langd, sx, sy)` → p.g.a. sparr 3 (utkast) returneras `px=sx, py=sy, a_punkt_m=0, orsak=None` → samma som befintlig.
  - `_px, _py` anvands i `_rita_vy_langsida` (`fasadritning.py:1294-1295`), `_rita_vy_gavel` (`:1440-1441`), `_berakna_nvi_info` (`:137-138`) och meta-output (`:1824-1825, :1898-1903`).
- `startklart/generators/planritning_inomhus.py:805-812` `_draw_planritning_content`: tar `skorsten_pos_m` som optional, ritar streckad rokkanal + skorstens-marker vid den positionen. Idag skickas ingen `skorsten_pos_m` fran `/generate/eldstad:1007-1017` → ingen separat rokkanal/skorsten i planritningen.

### Forhandsvisning (meta till steg 4)
- `fasadritning.py:1898-1903` exponerar redan `a_punkt_m`, `genomforing_orsak`, `genomforing_x_m`, `genomforing_y_m` (idag = `_px, _py` avrundat). JS i steg 4 anvander det inte an.

## Sparr 3 (434: skorsten_genomforing utkast)

- `data/regler/skorsten_genomforing.json` (status=utkast), `startklart/rules/skorsten_genomforing.py:29-37, 60-68`: nar status != facit returnerar `genomforing(...)` alltid `(px=sx, py=sy, a_punkt_m=0, orsak=None, text=None)`.
- `tests/test_sparr3_utkast_434.py:20-45` bevakar: `genomforing()` ger 0, PDF saknar 'A-punkt', meta har `a_punkt_m=0, genomforing_orsak=None`.
- Fasadritningens anrop (`fasadritning.py:1661-1670`) ar enda stallet som beror av sparr 3. Rorelsen blockeras — ingen automatisk flytt sker.

### Blockerar sparren anvandarens egen punkt?
- NEJ. Sparr 3 blockerar bara automatisk sneddragning via `genomforing()`-funktionen (regelregistret). Anvandarens genomforingspunkt kommer in via en NY API-parameter (`genomforing_x`, `genomforing_y`) och bypass-ar regeln. Inga andringar i `data/regler/`, `docs/regler/`, `_sparrar/undantag.json`, `_sparrar/kanda_forekomster.json` eller `startklart/rules/skorsten_genomforing.py` behovs — sparren far ligga kvar.
- Enda villkor: `test_sparr3_utkast_434.py` fortsatter ga gront. Testet skickar INGEN `genomforing_x_m/_y_m` i `_LAHALL`-dicten, sa default-grenen (= dagens beteende) kors och `_a_punkt_m=0`, `_genomforing_orsak=None` i meta och PDF saknar fortfarande 'A-punkt'.

## Nya falt och berakning (562, AJI)

- `genomforing_x_m, genomforing_y_m` (byggnadens lokala koord, samma frame som `placement_x/_y`). Saknas → `genomforing = eldstadens lage` (dagens beteende).
- `a_matt_m = round(hypot(ex-gx, ey-gy), 2)`, min 0, max 6 m.
- Riktning klartext: 'mot nock' / 'langs nock' / 'nord/ost/syd/vast' (grov).
- Validering i route: `shapely.geometry.Point(gx, gy).within(target_poly)` → annars `HTTPException(400, 'Genomforingen ligger utanfor byggnaden')`. Dessutom `0 <= a_matt_m <= 6` → annars 400.
- I `_bygg_fasad_dict`: om genomforingspunkt ges, mappa via `fasad_geometri.skorsten_lage(target_poly, world_pt)` → `genomforing_x_m, genomforing_y_m` i OBB-lokal frame; lagg i dict.
- I `fasadritning.py`: `d.get('genomforing_x_m') is not None` → anvand den som `_px/_py` (bypass av auto-`genomforing()`-anropet). NVI-fall/hojd, avstand cc till nock, fasadens skorstenslage bera knas automatiskt fran `_px/_py` i dagens kod — ingen vidare andring behovs dar.
- Inga vinkel-/bojkontroller (installation foljer tillverkaren).
