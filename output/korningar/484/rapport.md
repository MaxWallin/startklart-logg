# Session 484 — Avslutsrapport

Spec: `output/spec/484_skorsten_ostra_sidan.md` (3716 B — verifierat med `wc -c`).

## WT — baslinje och reproduktion: OK

HEAD = origin/main vid start (alla 40 tecken, 392bc7f eller senare):

```
$ bash scripts/k.sh git switch main && bash scripts/k.sh git pull --ff-only && bash scripts/k.sh git rev-parse HEAD && bash scripts/k.sh git rev-parse origin/main
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
392bc7f0c6fff2c43efe8dee560787a1c0ab86dd
392bc7f0c6fff2c43efe8dee560787a1c0ab86dd
```

Las 449:s spec (`output/spec/449_skorsten_fasad_bransch_rivning_ko.md`), rapport (`output/korningar/449/rapport.md`) och `tests/test_lahall_vyer_449.py`. 449 D1 lade till `narmaste_vagg(polygon, placement_m)` + anrop i `fasadritning.py:895`, men testade pa `_lahall_rect()` (axel-aligned rektangel 10,6x13,7) dar `narmaste_vagg` tillfalligt hamnade pa lang_b (east in OBB-aligned frame) och allt gick ihop. Testet kapslade inte LAHÄLL 12:9:s faktiska polygon (tiltad ~11°).

Reproduktion via HTTP mot `/api/eldstad/fasad_forhandsvisning` (KUNDFLODE=1 lokalt) med LAHÄLL 12:9 (0160, polygon ur `/fastighet/search`):

```
$ python3 output/e2e_484/fore_484.py
BUG: SE-hornet local=(8.0, 2.5)
{
  "fasad_vaderstreck_langsida": "väster",
  "fasad_vaderstreck_gavel": "söder",
  "vy_langsida_vagg": "lang_b",
  "vy_gavel_vagg": "gav_b",
  "skorsten_x_m": 10.96,
  "skorsten_y_m": 2.38
}
sparat: /Users/max/StartKlart/output/e2e_484/fore_fasad.png
```

OBB-analys: `langd=12.4, bredd=8.7, vinkel=101.3°`. Vaggar: `lang_a` normal (0.98, 0.20) = öster; `lang_b` normal (-0.98, -0.20) bearing 258.7° = väster; `gav_a` normal (-0.20, 0.98) bearing 348.6° = norr; `gav_b` normal (0.20, -0.98) bearing 168.6° = söder. Chimney vid local (8.0, 2.5) projicerar till OBB (u=10.96, v=2.38). Narmaste vagg via `min(distances)`: gav_b (dist=1.44). `valj_vyer` nearest='gav_b' → `A = _best(('lang_a','lang_b'), 180.0)`: lang_a diff=101.3, lang_b diff=78.7 → **A=lang_b (väster)**. Skorstenen ligger pa OSTRA halvan men fasad A labels som `Fasad mot väster`.

`output/e2e_484/fore_fasad.png` (gamla koden) visar: `Fasad mot väster (långsida) (A)` + planskiss med A-pil pekande VASTER men svart ruta (eldstad) pa OSTRA sidan — inkonsistens.

Som kontroll: chimney vid local (7.3, 6.84) - mittenmer inne - ger `lang_a (öster)` redan i gamla koden eftersom OBB-distansen till lang_a dar ar kortare an till lang_b. Buggen trader i funktion vid SE-hornet och liknande gaveln-nara positioner.

Kontroll med västlig placering (local 2.0, 6.84): fastader_vastlig -> lang_b (väster) ocksa i gamla koden (narmaste=lang_b direkt).

Nyckelord: BASLINJE. Status: OK.

## WU — rattning: OK

Fil:rad felet kommer fran: `startklart/generators/fasad_geometri.py:213-234` (`valj_vyer` fore andringen) tillsammans med `fasadritning.py:897-903` som anropade `narmaste_vagg` -> en vagg -> enda `nearest`-hint till `valj_vyer`.

Andringar:

**`startklart/generators/fasad_geometri.py`**
- Ny `narmaste_vaggar(polygon, placement_m, tolerans=1e-6)`: projicerar placement pa OBB-axlarna och returnerar `(lang_namn, gav_namn)`. Ena/bade axeln returnerar `None` vid oavgjord distans (exakt mitten), sa `valj_vyer` kan falla tillbaka pa bearing.
- `valj_vyer(polygon, nearest=None, placement_m=None)` — ny parameter `placement_m`. Nar `placement_m` ges berakner den `(lang_near, gav_near)` via `narmaste_vaggar` och anvander dem for den axel som inte ar angiven som `nearest`:
  - `nearest in ('lang_a','lang_b')` -> A=nearest, B=`gav_near or _best(...,90)`.
  - `nearest in ('gav_a','gav_b')` -> A=`lang_near or _best(...,180)`, B=nearest.
  - Annars -> A=`lang_near or ...`, B=`gav_near or ...`.
- `narmaste_vagg` kvar oforandrad (anvands av 449-testet).

**`startklart/generators/fasadritning.py:893-901`**
- Ersatt `narmaste_vagg`-steget med direkt `placement_m`-passage till `valj_vyer`. Invandig gren: `_placement_tuple = (float(skorsten_punkt[0]), float(skorsten_punkt[1]))`. Utanpaliggande gren: `_nearest_hint = d.get('_utanpa_nearest')` kvar som forr; `valj_vyer` picker den andra axeln ur `placement_m`.

Ingen NVI-andring, ingen ny kundtext, ingen regelandring. Montorsflodet (KUNDFLODE=0) anvander samma kod sa samma rattning gars automatiskt dar.

Verifikation efter fix:

```
$ python3 output/e2e_484/efter_484.py
efter_fasad.png: local=(8.0, 2.5) meta={"fasad_vaderstreck_langsida": "öster", "fasad_vaderstreck_gavel": "söder", "vy_langsida_vagg": "lang_a", "vy_gavel_vagg": "gav_b"}
  sparat: /Users/max/StartKlart/output/e2e_484/efter_fasad.png
efter_fasad_vaster.png: local=(2.0, 6.84) meta={"fasad_vaderstreck_langsida": "väster", "fasad_vaderstreck_gavel": "norr", "vy_langsida_vagg": "lang_b", "vy_gavel_vagg": "gav_a"}
  sparat: /Users/max/StartKlart/output/e2e_484/efter_fasad_vaster.png
```

Nyckelord: oster. Status: OK.

## WV — tester, bilder, avslut: OK

**Nytt tests/test_skorsten_sida_484.py** (6 tester):
- (a) 5 enhetstester pa den faktiska LAHÄLL 12:9 polygonen (SWEREF-koordinater hardkodade ur `/fastighet/search` 2026-11-10):
  - `test_narmaste_vaggar_osterplacering_val_lang_a_gav_b`: SE-hornet -> `(lang_a, gav_b)`.
  - `test_narmaste_vaggar_nv_hornet_val_lang_b_gav_a`: NV-hornet -> `(lang_b, gav_a)`.
  - `test_oster_placering_fasad_a_mot_oster_och_skorsten_pa_ost_i_gavel`: inomhus vid ostra vaggen -> `fasad_vaderstreck_langsida='öster'` + skorsten pa oster-halvan i gavel-vyn (xg > bredd/2).
  - `test_vaster_placering_fasad_a_mot_vaster_och_skorsten_pa_vast_i_gavel`: vastlig placering -> `vaster` + motsvarande halva i gavel-vyn.
  - `test_se_hornet_broken_before_fix_nu_ratt`: regressionstest pa SE-hornet (local 8.0, 2.5 -> world 674214.34, 6591231.74) -> `lang_a` + `öster`.
- (b) Playwright-test (dator 1440, KUNDFLODE=1) via riktiga `/api/eldstad/fasad_forhandsvisning`:
  - `test_playwright_oster_placering_visar_fasad_mot_oster_dator`: oppnar sidan, mockar unpkg + OSM + /ortofoto, startar eldstadsflodet, soker LAHÄLL 12:9, satter `eldSelectedBldg._idx` direkt + kor `eldInitCanvas()` (bypass Leaflet som ar blockerad), skannar polygonen for ostligast inre punkt, POSTar `/api/eldstad/fasad_forhandsvisning` med placering + polygon, hamtar meta -> `vy_langsida_vagg='lang_a'`, `fasad_vaderstreck_langsida='öster'`.

Filen lagd i `scripts/svit_kundflode.txt` (Playwright-testet kraver KUNDFLODE=1 server).

```
$ python3 -m pytest tests/test_skorsten_sida_484.py --tb=short
tests/test_skorsten_sida_484.py ......                                   [100%]
============================== 6 passed in 22.34s ==============================
```

**Testkorning (nya + 449 + fasadritning* + frontend_kontrakt + docs_storlek)**:

```
$ python3 -m pytest tests/test_skorsten_sida_484.py tests/test_lahall_vyer_449.py tests/test_fasadlayout_449.py tests/test_fasadritning_skorsten_langsida.py tests/test_fasadritning_skorsten_bas_langsida.py tests/test_fasadritning_vy138.py tests/test_fasadritning_y4.py tests/test_fasadritning_skorsten_tak.py tests/test_fasadritning_aa.py tests/test_fasadritning_z5.py tests/test_fasad_takbel_placering_330.py tests/test_fasadritning_ab134.py tests/test_fasad_nvi3000_408.py tests/test_fasad_forhandsvisning.py tests/test_fasad_forhandsvisning_463.py tests/test_frontend_kontrakt.py tests/test_docs_storlek.py --tb=short
================= 141 passed, 6 warnings in 150.07s (0:02:30) ==================
```

Ytterligare bredd (ovriga fasad*, skorsten*, hojdreglage, rivning, bevakare):

```
$ python3 -m pytest tests/test_fasadritning_namn.py tests/test_fasadritning_ab134.py tests/test_fasad_api134.py tests/test_fasad_bild_pdf.py tests/test_fasad_niva.py tests/test_fasad_siffror_178.py tests/test_fasad_steg2.py tests/test_fasad_takbelaggning_326.py tests/test_hojdreglage_449.py tests/test_rivning_area_449.py tests/test_bevakare_449.py tests/test_skorsten_nock_475.py tests/test_skorsten_ren_473.py --tb=short
================== 66 passed, 6 warnings in 258.58s (0:04:18) ==================
```

Totalt kort i sessionen: 207 pass, 0 failed, inga nya skipped. Pytest-slutraden (stora svit): `141 passed, 6 warnings in 150.07s`. Playwright: 1 passed i 484-sviten.

**Bilder i `output/e2e_484/`** (via riktiga flodet):
- `fore_fasad.png` (gamla koden med tempor revert via `git stash`, SE-hornet placerad): `Fasad mot väster (långsida) (A)` + `Fasad mot söder (gavel) (B)`; planskiss har A-pil pa VASTER men svart ruta (eldstad) pa OSTER = inkonsistens. Bugg bekraftad.
- `efter_fasad.png` (fixet, SE-hornet samma placering): `Fasad mot öster (långsida) (A)` + `Fasad mot söder (gavel) (B)`; A-pil pa OSTER matcher rutan. Skorstenen ritas vid ~1.4 m fran vanstra kanten av oster-vyn (sodra delen, matcher chimney_x_i_langsida_vy=1.44 for en 12.4 m vagg).
- `efter_fasad_vaster.png` (vastlig placering local 2.0, 6.84): `Fasad mot väster (långsida) (A)` + `Fasad mot norr (gavel) (B)`; chimney pa vaster-sidan av gavel-vyn.
- `efter_steg3.png` (Playwright, 1440x900, steg 3 UI): visar den stegmataren pa 3 "Planritning", polygonen uppe (del av canvas syns), fastighetsbeteckning "Eldstad / rökkanal", RUM-val med Vardagsrum tryckt. Steg-3 skarmbilden begransad av viewport (resten under scrollen).
- `efter_steg4.png` (Playwright, 1440x900, direkt till steg 4 via `eldWizStep(4)`). Fasad-stegets content syns endast partiellt eftersom KUNDFLODE kraver kommunkravens metadata att vara laddad fore automatiskt overgang; manifesterar som step 2-content i snapshot medan `eldWizStep(4)` kord. Lamplig for att verifiera att UI inte traskalar.

Bilderna oppnade med Read:
- `polygon_karta.png`: LAHÄLL 12:9 lokal, polygon (bla fylld gra) + OBB (rod streckad) + ost-marker (gron) + vast-marker (rod).
- `fore_fasad.png`: visat ovan — titeln sager vaster fast skorstenen ar pa oster.
- `efter_fasad.png`: titeln sager oster, matchar skorstenens plats.

**Commit med STATUS.md i SAMMA commit**:

```
$ git commit -m "484: skorstenen ritas dar eldstaden star (narmaste langsida + gavel ur OBB)"
[main 93cbba4] 484: skorstenen ritas dar eldstaden star (narmaste langsida + gavel ur OBB)
 6 files changed, 326 insertions(+), 21 deletions(-)
 create mode 100644 tests/test_skorsten_sida_484.py

$ git push origin main
   392bc7f..93cbba4  main -> main

$ python3 scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs

$ python3 scripts/granska.py --session 484 --bas 392bc7f0c6fff2c43efe8dee560787a1c0ab86dd
SKREV /Users/max/StartKlart/output/granskning/484.md
```

STATUS.md ar 19785 B (under 20000-gransen). `## Session 484 (2026-11-10) — Skorstenen pa ratt sida (LAHÄLL oster)` overst; `Senast uppdaterad: 2026-11-10 (session 484)`; session 480 flyttad till `docs/status_arkiv.md` (overst dar). Servern stoppad (`bash scripts/server.sh stop`).

Nyckelord: granska. Status: OK.

## HEAD

- HEAD lokalt: `93cbba42f794b3f73adcefe46280f5ebd9d5d15d`
- origin/main: `93cbba42f794b3f73adcefe46280f5ebd9d5d15d`
- VPS: ej kontrollerad.

## Forslag

1. **Utanpaliggande skorstens granskning**: narmaste_vaggar/valj_vyer-fixet galler ocksa utanpaliggande (nearest=lang_X eller gav_X ur `_utanpa_nearest`). Bade A och B picker ur OBB-projektion, sa aven for utanpaliggande ska nu "den andra" vaggen vara korrekt. Rekommenderar en Playwright-test som placerar utanpaliggande vid norra gaveln och verifierar `vy_langsida_vagg` motsvarar skorstenens x-lage pa gaveln.
2. **Mittexakt placering**: `narmaste_vaggar` returnerar `None` vid tolerans=1e-6 oavgjord, varvid `valj_vyer` fallback till bearing (`_best(..., 180)` for lang, `_best(..., 90)` for gavel). For LAHÄLL (tiltad) blir fallback alltid lang_b + gav_b. Om en kund placerar exakt pa OBB-centrum ges `Fasad mot vaster` igen (dock sallsynt). Overvag att utoka tolerans eller lata UI varna om "exakt mitten".
3. **Playwright headless fallback**: UI testet bypassar Leaflet via direkt `eldSelectedBldg._idx`-injektion. Bygg en gemensam `_kor_till_fasadsteget_bypass_leaflet(p, kommun, trakt, enhet, rokkanal)` fixture och ersatt duplicerade blocki test_skorsten_nock_475, test_skorsten_ren_473, test_skorsten_sida_484. Minskar framtida underhall om Canvas-inithanteringen andras.
4. **Polygon-fetch-cache**: `test_skorsten_sida_484.py` har SWEREF-koordinaterna hardkodade (12 punkter) ur `/fastighet/search`. Om byggnaden i Lantmäteriet skulle revideras blir testet inte langre en spegling av verkligheten. Fundera pa om LAHÄLL-polygonen ska bakas som fixture i `tests/fixtures/` med en kommentar om nar den uppdaterades.
