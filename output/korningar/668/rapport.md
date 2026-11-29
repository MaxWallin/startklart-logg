# Session 668 — Skydd C2c omtag 2: BFS/NVI-texterna pa servern

## BDS — patch

Nyckelord: patch

Status: OK

```
$ bash scripts/k.sh git pull --ff-only origin main
From https://github.com/MaxWallin/StartKlart
 * branch            main       -> FETCH_HEAD
Already up to date.

$ bash scripts/k.sh git apply --3way output/parkerat_666/667.patch
Applied patch to 'startklart/routes/eldstad.py' cleanly.
Applied patch to 'static/index.html' cleanly.
Applied patch to 'static/js/eldstad.js' cleanly.
Applied patch to 'tests/test_befintlig_skorsten_424.py' cleanly.
Applied patch to 'tests/test_fasad_nvi3000_408.py' cleanly.
Applied patch to 'tests/test_fasadvarning_varfor_589.py' cleanly.
Applied patch to 'tests/test_not_under_nock_618.py' cleanly.
Applied patch to 'tests/test_visa_skorsten_472.py' cleanly.
```

Fyra nya filer kopierade fran output/parkerat_666/: fasad_text.py (-> startklart/rules/), fasad_text_666.json (-> tests/fixtures/), test_fasad_text_666.py och test_js_regellogik.py (-> tests/).

Cacheversion i static/index.html:

```
$ bash scripts/k.sh grep -n "20261127" static/index.html | head -3
9:<link rel='stylesheet' href='css/main.css?v=20261127i'>
1411:<script src='js/pilot.js?v=20261127i'></script>
1412:<script src='js/ui.js?v=20261127i'></script>
```

Forvantat v=20261127i, fick v=20261127i. 472- och 618-rattningarna applicerades via patchen (inga *_667.py behovdes).

## BDT — kanda forekomster

Nyckelord: kanda_forekomster

Status: OK

Forsta koren pekade ut 6 nya forekomster i startklart/rules/fasad_text.py (rad 2, 34, 38, 44, 49 = BFS; rad 56 = NVI). Samma 6 poster lades in i data/regler/_sparrar/kanda_forekomster.json. Inga andra poster andrades.

```
$ bash scripts/k.sh git diff data/regler/_sparrar/kanda_forekomster.json
@@ -341,6 +341,42 @@
     {
       "fil": "startklart/rules/fasad_text.py",
       "monster": "BFS",
       "rad": 2,
       "citat_norm": "'''session 666 (skydd c2c): bfs 2024:7 och nvi/premodul-mynningstexter byggs"
     },
     ...  (totalt 6 nya poster for fasad_text.py: rad 2, 34, 38, 44, 49, 56)
```

Efterkor:

```
$ bash scripts/k.sh python3 -m pytest tests/test_regelgaranti_434.py -v
============================== 10 passed in 0.95s ==============================
```

## BDU — testrattningar

Nyckelord: forvantning

Status: OK

Rattningarna fran 667.patch kontrollerade:
- tests/test_visa_skorsten_472.py::test_fasadsteget_las_rad_texter_oforandrade_i_js PASSED (laser nu samma texter via servern)
- tests/test_not_under_nock_618.py::test_monterings_rad_syns_ny_under_nock SKIPPED (kraver localhost + playwright, inte riktad kor)

Riktat svep (474 tester inkl. skipped):

```
$ bash scripts/k.sh python3 -m pytest tests/test_regelgaranti_434.py tests/test_visa_skorsten_472.py tests/test_not_under_nock_618.py tests/test_fasad_text_666.py tests/test_js_regellogik.py tests/test_fasad_a_matt_590.py tests/test_fasad_api134.py tests/test_fasad_befintlig_eldstad_642.py tests/test_fasad_bild_pdf.py tests/test_fasad_bredd_526.py tests/test_fasad_forhandsvisning_463.py tests/test_fasad_forhandsvisning.py tests/test_fasad_niva.py tests/test_fasad_nvi3000_408.py tests/test_fasad_siffror_178.py tests/test_fasad_steg2.py tests/test_fasad_takbel_placering_330.py tests/test_fasad_takbelaggning_326.py tests/test_fasadvarning_varfor_589.py tests/test_not_layout_496b.py tests/test_not_under_nock_496.py tests/test_cacheversion_519.py --tb=short
================= 86 passed, 16 skipped, 6 warnings in 54.55s ==================
```

Forvantat gronna riktade tester, fick 86 pass + 16 skip (Playwright-krav).

## BDV — svit, bild och commit

Nyckelord: SAMLAT

Status: OK

### Sviten (en gang)

```
$ bash scripts/k.sh bash scripts/svit.sh 668   (nohup + disown, i forgrunden med wait)
FAS A RESULTAT: passed=4436 failed=1 errors=0 skipped=10
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4512 failed=1 errors=0 skipped=10
```

Enda failed = test_fasad_forhandsvisning_463::test_bild_laddas_inom_5s_och_nockhojd_har_siffra (Playwright-bildladd-timeout). Finns i listan over kanda instabila (463). Godkant per spec.

### Skarmbilder (390 px, lokal server MEJL_TRANSPORT=mock)

```
$ bash scripts/k.sh bash scripts/server.sh start MEJL_TRANSPORT=mock
NEON VAKEN 0.3
SERVER OK

$ bash scripts/k.sh bash -c 'PYTHONPATH=/Users/max/StartKlart python3 output/korningar/668/skarmbilder.py'
fasad_over_nock.png {"mynning": {"text": "", "synlig": false}, "nock": "Nockhojd 3,5 m (beraknad)"}
fasad_under_nock.png {"mynning": {"text": "Flera skorstenstillverkare (bl.a. NVI 3000, Premodul) anger att mynningen ska na over nock. Kontrollera monteringsanvisningen for den skorsten du monterar.", "synlig": true}, "nock": "Nockhojd 7,0 m (beraknad)"}
```

**fasad_over_nock.png** (topp=4,2 nock=4,0, taklutning 10): Fasadforhandsvisning visas med sadeltak, taklutning 10°, nockhojd 3,5 m, skorsten 0,25 m bred, BFS-raden ("Skorstenens hojd over taket beraknas enligt BFS 2024:7 4 kap. 16 §: 1,0 m over taktackningen (fall 1 enligt tillverkarnas anvisningar).") och "Avstand cc skorsten-nock 0,35 m". Mynningsraden om NVI 3000/Premodul ar dold (synlig=false). Nedre bannern grön: "Skorstenen star dar du placerade eldstaden".

**fasad_under_nock.png** (topp=3,5 nock=4,0, taklutning 45): Fasadforhandsvisning visas med sadeltak, taklutning 45°, nockhojd 7,0 m. Gul varning: "Under kravet (BFS 2024:7 4 kap. 16 §): minst 1,2 m over taktackningen enligt tillverkarnas anvisningar." Under varningen syns mynningsraden: "Flera skorstenstillverkare (bl.a. NVI 3000, Premodul) anger att mynningen ska na over nock. Kontrollera monteringsanvisningen for den skorsten du monterar." (synlig=true).

### Commit och push

```
$ bash scripts/k.sh git -c commit.gpgsign=false commit -m "Ko 668: Skydd C2c BFS/NVI-texter pa servern"
[main 73badda] Ko 668: Skydd C2c BFS/NVI-texter pa servern
 13 files changed, 502 insertions(+), 59 deletions(-)
 create mode 100644 startklart/rules/fasad_text.py
 create mode 100644 tests/fixtures/fasad_text_666.json
 create mode 100644 tests/test_fasad_text_666.py
 create mode 100644 tests/test_js_regellogik.py

$ bash scripts/k.sh git push origin main
To https://github.com/MaxWallin/StartKlart.git
   7c8a882..73badda  main -> main
```

## Forslag

- Rensa output/parkerat_666/ (666.patch, 667.patch, fasad_text.py, fasad_text_666.json, test_fasad_text_666.py, test_js_regellogik.py, test_not_under_nock_618_667.py, test_visa_skorsten_472_667.py) i nasta kon — de ar nu inlemmade i main.
- Instabilitetsloggen for test_fasad_forhandsvisning_463 (bild-timeout 5 s) kvarstar — vard att hoja timeout eller gora testet mindre tidsberoende i en kommande ko.

## HEAD och status

```
$ bash scripts/k.sh git rev-parse HEAD
73badda570281148a20fba000f3ff1addded7935

$ bash scripts/k.sh git rev-parse origin/main
73badda570281148a20fba000f3ff1addded7935

$ bash scripts/k.sh git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

VPS: ej kontrollerad.

SAMLAT
