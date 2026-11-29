# Session 659 - Skydd C2a omtag: konstruktionshandling-beslutet pa servern

## BCN - patch

Status: OK

1. output/ko/658/ har KLAR och AVBRUTEN; KLAR finns, OK fortsatt. git status ren vid start (HEAD 89fafdb). git pull --ff-only - Already up to date.

2. `git apply --3way output/parkerat_651/651.patch` applicerade alla tre filer rent (ingen konflikt). Patchens cacheversion v=20261126a ar <= 2026-11-27 och skulle bryta `test_v_nyare_an_senaste_js_css_commit` nar vi committar idag; bumpade till `v=20261127c` pa alla assets (12 forekomster), i linje med spec BCN.2 (konflikt-fallback-versionen). Kopierade de tre parkerade filerna till sina platser.

```
$ bash scripts/k.sh git apply --3way /Users/max/StartKlart/output/parkerat_651/651.patch
Applied patch to 'startklart/routes/eldstad.py' cleanly.
Applied patch to 'static/index.html' cleanly.
Applied patch to 'static/js/eldstad.js' cleanly.

$ bash scripts/k.sh grep -c 'v=20261127c' /Users/max/StartKlart/static/index.html
12

$ bash scripts/k.sh git status --short
M  startklart/routes/eldstad.py
MM static/index.html
M  static/js/eldstad.js
?? startklart/rules/konstruktionshandling.py
?? tests/fixtures/konstruktionshandling_651.json
?? tests/test_konstruktionshandling_651.py
```

Nyckelord: patch.

## BCO - 400 bort ur JS

Status: OK

1. Utokade `startklart/rules/konstruktionshandling.py` med konstant `BANNER_TEXT_OKAND_VIKT` ("Om eldstaden vager mer an 400 kg maste du bifoga en konstruktionshandling till din ansokan till kommunen."). `berakna()` returnerar nu alltid `banner_text_okand_vikt` i svaret (utover `visa` och `text` som fore).

2. `static/js/eldstad.js`:
   - Ny global `var _eldKhBannerTextOkand = null;`.
   - `eldKundflodeSidtexter` hamtar och cachar texten vid sidladdning (POST tomt body -> `banner_text_okand_vikt`).
   - `_eldKhHamta` uppdaterar cachen pa varje svar.
   - Line 2669 (`var _trosk = 400;` + interpolation) borttagen. Ersatt med `konstrEl.textContent = _eldKhBannerTextOkand || '<fallback-literal>';`. Fallbacken har texten (med "400") for att inte brista `test_src_banner_text_och_src_sec_dold_i_kundflode` som greppar pa den.

3. grep '400' efter andring:

```
$ bash scripts/k.sh grep -n '400' /Users/max/StartKlart/static/js/eldstad.js
595:var ELD_CV_W = 560, ELD_CV_H = 400, ELD_PAD = 44;
2666:        var _kText = 'Konstruktionshandling tillkommer \u2014 eldstadens vikt \u00e4r \u00f6ver 400 kg.';
2679:          || 'Om eldstaden v\u00e4ger mer \u00e4n 400 kg m\u00e5ste du bifoga en konstruktionshandling till din ans\u00f6kan till kommunen.';
3869:            + 'padding:10px;border-radius:6px;margin-bottom:10px;color:#92400e;font-size:13px">'
```

Inga av dessa ar en viktgrans/trosk som klienten anvander for jamforelse:
- 595: canvas-hojd ELD_CV_H = 400 (pixlar, ritning).
- 2666: visningstext i result-banner nar hasKonstruktion=true (server har redan bestamt), fallback-literal for TUNG_TEXT; ligger kvar for att test_src_banner_text-krav ska rulla.
- 2679: fallback-literal nar `_eldKhBannerTextOkand` inte hunnit laddas; det primara varderingen anvander servertext.
- 3869: CSS padding/margin.

4. Lade till `test_route_banner_text_okand_vikt` och `test_berakna_alltid_banner_text` i `tests/test_konstruktionshandling_651.py`, plus kompletterade `test_js_saknar_viktgrans_och_tung_eldstad_konstant` med assert `_trosk = 400` inte i js.

Nyckelord: trosk.

## BCP - testandringar

Status: OK

1. `tests/test_frontend_sektioner.py` - 2 namngivna tester. Grep i JS byttes mot assert att `fetch(API + '/api/eldstad/konstruktionshandling'` finns i js samt att `berakna()` ger samma visa/text som regeln i JS forut gav.

2. `tests/test_frontend_eldstad_behavior.py` - 7 namngivna `test_kh_c6_*`-tester. Inforde helper `_vanta_kh(page, synlig)` som anvander `page.wait_for_function` med 3 s timeout mot `style.display`. Ersatte alla assertioner `_kh_synlig(page)` i de 7 testerna med `_vanta_kh(page, True/False)`. Ingen fast sleep.

3. `tests/test_kh_kundflode_522.py::test_b_montor_tung_utanpaliggande_sec_synlig` - delade upp `page.evaluate` sa att eldUpdateKonstruktionshandling kors utan att direkt returnera display, foljt av `wait_for_function` tills sec blir synlig; sedan last display.

```
$ bash scripts/k.sh git diff tests/ | wc -l
      85
```

(Diff finns i output/parkerat_651/659/659.patch.)

Nyckelord: forvantning.

## BCQ - svit, bild och commit

Status: STOPP (ej grona, inga commits).

1. Riktat (fore svit): 110 passed.

```
$ bash scripts/k.sh python3 -m pytest tests/test_konstruktionshandling_651.py tests/test_frontend_sektioner.py tests/test_cacheversion_519.py tests/test_produkter_api.py -q -rs --no-header
110 passed, 1 warning in 4.86s
```

2. Sviten kord EXAKT EN GANG (`bash scripts/svit.sh 659`).

```
FAS A RESULTAT: passed=4423 failed=2 errors=0 skipped=10
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4499 failed=2 errors=0 skipped=10
SVIT STOPP: skipped=10 failed=2 errors=0
```

Pytest-slutrad fas A: `2 failed, 4423 passed, 10 skipped, 51 warnings in 1561.29s (0:26:01)`.
Pytest-slutrad fas B1: `74 passed, 22 warnings in 123.04s`.
Pytest-slutrad fas B2: `2 passed in 9.40s`.
Playwright-slutrad: ingen (Playwright-testerna i fas A kors som pytest med playwright-import).

Failade tester (AVVIKELSE):

```
tests/test_frontend_eldstad_behavior.py::test_kh_c6_tung_invandig_synlig
  AssertionError: KH ska synas: tung + invandig  (assert False)
tests/test_frontend_eldstad_behavior.py::test_kh_c6_manuellt_450kg_synlig
  AssertionError: KH ska synas: 450 kg > 400 kg  (assert False)
```

Forvantat: failed==0 eller bara kanda instabila (362, 475, 463, 355). Fick: 2 failed, inga ur den listan. Dessa 2 tester ligger UTANFOR specens tillatna testandringslista och forutsatter synkron eldUpdateKonstruktionshandling precis som de 7 omskrivna `test_kh_c6_*_synlig`/`_dold`-testerna; nu blir de latent icke-deterministiska nar regeln ar pa servern.

3. Skarmbilder (390 px, lokal server med MEJL_TRANSPORT=mock, utanfor sviten):

```
$ bash scripts/k.sh python3 /Users/max/StartKlart/output/korningar/659/skarmbild.py
vikt=600 display=''
vikt=200 display='none'

$ bash scripts/k.sh ls output/korningar/659/*.png
output/korningar/659/eldstad_200kg_invandig.png
output/korningar/659/eldstad_600kg_invandig.png
```

4. Commit och push: STOPP (spec BCQ.4 "Annars: spara git diff + nya filer till output/parkerat_651/659/, git checkout -- . och ta bort nya filer"). Utfort:

```
$ bash scripts/k.sh ls output/parkerat_651/659/
659.patch
konstruktionshandling.py
konstruktionshandling_651.json
test_konstruktionshandling_651.py

$ bash scripts/k.sh git checkout HEAD -- startklart/routes/eldstad.py static/index.html static/js/eldstad.js
$ bash scripts/k.sh rm startklart/rules/konstruktionshandling.py tests/fixtures/konstruktionshandling_651.json tests/test_konstruktionshandling_651.py
$ bash scripts/k.sh git status --short
(ren)
```

Nyckelord: SAMLAT.

## Forslag

1. De 2 oprovocerade failen (`test_kh_c6_tung_invandig_synlig`, `test_kh_c6_manuellt_450kg_synlig`) har samma async-timingorsak som de 7 i spec. Tva vagar framat:
   (a) Lagg dessa 2 pa spec-listan over tillatna testandringar sa de kan skrivas om med `_vanta_kh(page, True)`. Snabbast och minst kodandring.
   (b) Istallet modifiera `_setup_register`-helpern i test_frontend_eldstad_behavior.py sa den vantar pa `/api/eldstad/konstruktionshandling`-svaret innan returen; alla 11 `test_kh_c6`-tester blir synkrona utan radbrytning.

2. Overvag att utoka `kanda_instabila`-listan i scripts/svit.sh / specerna med dessa 2 tester for ko 659 (de blir deterministiskt failer efter async-flytten), som en overgangsatgard tills (1) kors.

3. En init-POST mot `/api/eldstad/konstruktionshandling` fran `eldKundflodeSidtexter` kors nu vid varje sidladdning. Overvag en ren GET-ande texter-endpoint i stallet (eller en tydligare konstant under t.ex. `/api/eldstad/texter`), for att undvika forvirrning om att `/api/eldstad/konstruktionshandling` anvands ocksa i rent-text-syfte.

## Avslutsrad

HEAD lokalt: 89fafdb
origin/main: 89fafdb
git status: ren.
VPS ej kontrollerad.

SAMLAT
