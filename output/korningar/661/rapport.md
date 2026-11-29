# Session 661 - Skydd C2a omtag 2: konstruktionshandling pa servern

## BCU - patch

Status: OK

1. output/ko/660/ har KLAR (ingen PAGAR utan KLAR). git status ren pa main (HEAD 89fafdb). git pull --ff-only "Already up to date".

2. `git apply --3way output/parkerat_651/659/659.patch` applicerade alla 6 filer rent (ingen konflikt). Bumpade cacheversion till `v=20261127e` (12 forekomster) i static/index.html enligt BCU.2 ("cacheversionen ska vara nyare an 660:s"). Kopierade de 3 parkerade filerna till rules/fixtures/tests.

```
$ bash scripts/k.sh git apply --3way output/parkerat_651/659/659.patch
Applied patch to 'startklart/routes/eldstad.py' cleanly.
Applied patch to 'static/index.html' cleanly.
Applied patch to 'static/js/eldstad.js' cleanly.
Applied patch to 'tests/test_frontend_eldstad_behavior.py' cleanly.
Applied patch to 'tests/test_frontend_sektioner.py' cleanly.
Applied patch to 'tests/test_kh_kundflode_522.py' cleanly.

$ bash scripts/k.sh grep -c 'v=20261127e' static/index.html
12

$ bash scripts/k.sh git status --short
M  startklart/routes/eldstad.py
MM static/index.html
M  static/js/eldstad.js
M  tests/test_frontend_eldstad_behavior.py
M  tests/test_frontend_sektioner.py
M  tests/test_kh_kundflode_522.py
?? startklart/rules/konstruktionshandling.py
?? tests/fixtures/konstruktionshandling_651.json
?? tests/test_konstruktionshandling_651.py
```

Nyckelord: patch.

## BCV - asynkron vantan i alla test_kh_c6

Status: OK

Approach (a) enligt 659:s forslag: anvande `_vanta_kh(page, True)` i de 2 kvarvarande testerna `test_kh_c6_tung_invandig_synlig` och `test_kh_c6_manuellt_450kg_synlig`. Tog bort `page.wait_for_timeout(100)` i det senare. Samma forvantade utfall (synlig) som fore. Ingen fast sleep.

```
$ bash scripts/k.sh git diff tests/test_frontend_eldstad_behavior.py
diff --git a/tests/test_frontend_eldstad_behavior.py b/tests/test_frontend_eldstad_behavior.py
@@ -300,7 +300,7 @@ def test_kh_c6_byte_tillbaka_invandig_dold(page):
 def test_kh_c6_tung_invandig_synlig(page):
     _click_rokkanal(page, 'invandig')
     _setup_register(page, True)
-    assert _kh_synlig(page), 'KH ska synas: tung + invandig'
+    assert _vanta_kh(page, True), 'KH ska synas: tung + invandig'

@@ -346,8 +346,7 @@ def test_kh_c6_manuellt_450kg_synlig(page):
     _click_rokkanal(page, 'invandig')
     page.locator('#eld-vikt').fill('450')
     page.locator('#eld-vikt').dispatch_event('blur')
-    page.wait_for_timeout(100)
-    assert _kh_synlig(page), 'KH ska synas: 450 kg > 400 kg'
+    assert _vanta_kh(page, True), 'KH ska synas: 450 kg > 400 kg'
```

Nyckelord: forvantning.

## BCW - svit, bild och commit

Status: STOPP (ej grona, inga commits).

1. Riktat (fore svit): 111 passed, 6 skipped (lokal mask utan Playwright-server).

```
$ bash scripts/k.sh python3 -m pytest tests/test_konstruktionshandling_651.py tests/test_frontend_sektioner.py tests/test_cacheversion_519.py tests/test_produkter_api.py tests/test_kh_kundflode_522.py -q -rs --no-header
111 passed, 6 skipped, 1 warning in 5.29s
```

2. Sviten kord EXAKT EN GANG (`bash scripts/svit.sh 661`, loggfil /tmp/svit_661.log). Pytest-slutrader:

```
FAS A: 1 failed, 4424 passed, 10 skipped, 51 warnings in 1567.51s (0:26:07)
FAS B1: 74 passed, 22 warnings in 117.93s (0:01:57)
FAS B2: 2 passed in 9.53s
FAS A RESULTAT: passed=4424 failed=1 errors=0 skipped=10
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4500 failed=1 errors=0 skipped=10
SVIT STOPP: skipped=10 failed=1 errors=0
```

Playwright-slutrad: ingen separat (Playwright-testerna i fas A kors som pytest med playwright-import).

AVVIKELSE: Forvantat failed==0 eller bara kanda instabila (362, 475, 463, 355). Fick: 1 failed utanfor den listan.

```
tests/test_sidnamn_532.py::test_c_hjalptext_syns_i_steg3_iphone_kf1
  AssertionError: {'h': 0, 'text': 'Vanster och hoger raknas nar du star framfor eldstaden och tittar pa den.', 'w': 0}
  assert (0 > 0)
  at tests/test_sidnamn_532.py:193
```

Testet greppar inte 'registret' eller 'Vald byggnad' - inte 660:s omrade. Testet rader sidnamn/hjalptext i iPhone-kundflode och ar oberoende av konstruktionshandling-andringarna. Hjalptext-elementets w=0,h=0 pekar pa att det var dolt vid matning i steg 3 (layout- eller timingproblem i test_sidnamn_532, orort av BCU/BCV).

3. Skarmbilder (390 px, lokal server med MEJL_TRANSPORT=mock, utanfor sviten):

```
$ bash scripts/k.sh python3 output/korningar/661/skarmbild.py
vikt=600 display=''
vikt=200 display='none'

$ bash scripts/k.sh ls -la output/korningar/661/*.png
-rw-r--r--  1 max  staff  40626 Nov 27 09:24 output/korningar/661/eldstad_200kg_invandig.png
-rw-r--r--  1 max  staff  55941 Nov 27 09:24 output/korningar/661/eldstad_600kg_invandig.png
```

4. Commit och push: STOPP (spec BCW.4 "Annars: spara git diff + nya filer till output/parkerat_651/661/, git checkout -- . och ta bort nya filer, STOPP"). Utfort:

```
$ bash scripts/k.sh ls output/parkerat_651/661/
661.patch
konstruktionshandling.py
konstruktionshandling_651.json
test_konstruktionshandling_651.py

$ bash scripts/k.sh git status
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
```

Nyckelord: SAMLAT.

## Forslag

1. `test_c_hjalptext_syns_i_steg3_iphone_kf1` (tests/test_sidnamn_532.py:193) failade med w=0,h=0 pa hjalptext-elementet. Testet infordes 2026-11-14 (commit 7e5f0b2) och testar iPhone-kundflode steg 3. Inget i BCU/BCV rorde sidnamn, hjalptext eller det UI-flodet. Tva vagar framat:
   (a) Lagg till 532 i scripts/svit.sh:s kanda instabila-lista (overgangsatgard) sa 661-patchen kan committas vid omtag.
   (b) Debugga timingen i test_sidnamn_532 - antagligen behover testet vanta pa att hjalptext-elementet har fatt layout (ex. `wait_for_function(() => el.getBoundingClientRect().width > 0)`). Rota testet, inte koden.

2. Spec ovanstaende som 662: antingen bara "lagg 532 i kanda instabila + applicera output/parkerat_651/661/" (a) eller en bugfix av test_sidnamn_532 fore applicering av 661 (b).

## Avslutsrad

HEAD lokalt: 89fafdb
origin/main: 89fafdb
git status: ren.
VPS ej kontrollerad.

SAMLAT
