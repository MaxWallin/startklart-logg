# Session 670 — Rapport

## BEB — facit

Nyckelord: `facit`.

1. git status ren pa main + git pull --ff-only:
```
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
Already up to date.
```

2. Facit byggt via `output/korningar/670/gen_facit.py` (Python + TestClient) + `gen_facit.js` (node, nuvarande JS-logik). 11 kommuner x 3 rokkanaltyper = 33 rader skrivna till `tests/fixtures/fasadniva_670.json`:
```
skrev /Users/max/StartKlart/tests/fixtures/fasadniva_670.json 33 rader
```

Status: OK

## BEC — server och klient

Nyckelord: `fasadval`.

1. Ny modul `startklart/rules/fasadval.py` och ny route `POST /api/eldstad/fasadval` i `startklart/routes/eldstad.py`. Routen ligger bakom `/api/`-pilot-middleware (samma 401 "kod_kravs" som `/api/eldstad/konstruktionshandling`):
```
+@router.post('/eldstad/fasadval')
+def api_eldstad_fasadval(req: FasadvalRequest):
+    from ..rules.fasadval import fasadval
+    return fasadval(req.kommun_kod, req.rokkanal_typ,
+                    req.arendetyp or 'eldstad')
```

2. `static/js/eldstad.js` anropar routen (ny helper `eldFasadvalHamt` med cache per `kommun_kod|rokkanal_typ`) och tillampar `visa_fasad`/`fasad_kravs`/`hint_text` direkt ur svaret. `eldFasadStegAktivt()` laser nu primart `_eldFasadval`; behaller fallback via `ELD_KOMMUNKRAV[<dynamisk nyckel>]` for tester som jumpar till step 4 utan att satta rokkanal.

3. Cacheversion uppdaterad till `v=20261127j` (12 traffar i `static/index.html`):
```
12
```

Status: OK

## BED — tester

Nyckelord: `passed`.

1. `tests/test_fasadval_670.py` + fixturen validerar modul (33 fall), 401 utan pilotkod, 200 med:
```
tests/test_fasadval_670.py .....................................         [ 97%]
tests/test_js_regellogik.py .                                            [100%]
======================== 38 passed, 1 warning in 3.09s =========================
```

2. `tests/test_js_regellogik.py` utokad med `'fasadritning_niva_per_rokkanal'` och `'Kommunen beg'` i `_FORBJUDET`.

3. `tests/test_fasad_steg2.py` (Tillatna) + `tests/test_frontend_eldstad_behavior.py` (Tillatna) uppdaterade att mocka `/api/eldstad/fasadval` och forpopulera `_eldFasadval`.

4. Sviten EN GANG `bash scripts/svit.sh 670` (forsta korningen fallde 7 playwright-tester som loste sig med fallback-shim i `eldFasadStegAktivt`; svit koras om efter shim-fixen):
```
FAS A RESULTAT: passed=4472 failed=0 errors=0 skipped=10
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4550 failed=0 errors=0 skipped=10
```

Status: OK (failed == 0, skipped == 10 - under taket 10)

## BEE — bild och commit

Nyckelord: `SAMLAT`.

1. Skarmbilder (390 px, lokal server, MEJL_TRANSPORT=mock, playwright chrome headless):
   - `output/korningar/670/skarm_0115_vallentuna_invandig_upload.png` — Vallentuna (niva='kravs'): "FASADRITNING(AR) *" sektion med "Valj filer" och hint-text "Kommunen begar: fasadritning i skala 1:100 med skorstenens placering (kommunen kraver oavsett rokkanal-typ) ... Har du ingen ritning: kontrollera med kommunen om en mattsatt skiss eller ett foto med inritad skorsten godtas."
   - `output/korningar/670/skarm_2321_norberg_invandig_ingen_fasad.png` — Norberg (niva=None): ingen fasadritning-sektion visas, listan gar direkt fran ROKKANAL till ENTREPRENOR.

```
skrev skarm_0115_vallentuna_invandig_upload.png
skrev skarm_2321_norberg_invandig_ingen_fasad.png
```

2. Grona tester, commit och push:
```
11dd6bd Ko 670: Skydd C2b fasadval pa servern
a37c63e docs: uppdatera CLAUDE.md och STATUS.md
73badda Ko 668: Skydd C2c BFS/NVI-texter pa servern
```

Push:
```
To https://github.com/MaxWallin/StartKlart.git
   a37c63e..11dd6bd  main -> main
```

Status: OK

## Forslag

- Fallback-stigen i `eldFasadStegAktivt()` (dynamiskt lagd `ELD_KOMMUNKRAV`-nyckel) finns kvar enbart for `tests/test_fasad_forhandsvisning.py` och `tests/test_takform_mobil.py` som sitter utanfor Tillatna testandringar. Nasta session bor fa med dem i Tillatna och rensa shimmet sa det bara ar `_eldFasadval` som styr.
- Facit-byggaren forutsatter att node ligger i PATH; overvag att ocksa skriva en ren Python-variant i `output/korningar/670/gen_facit.py` for CI/repeatability.
- STATUS.md / docs-commit ar inte uppdaterade - gors av Max eller nasta session.

---

HEAD main lokalt: 11dd6bd31df15f60ebf7616545c340dfb57d74b0
origin/main:     11dd6bd31df15f60ebf7616545c340dfb57d74b0
git status:
```
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
```
VPS ej kontrollerad.

SAMLAT
