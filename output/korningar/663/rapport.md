# Session 663 - Skydd C2a omtag 3: konstruktionshandling pa servern

## BDA - orsak

Status: OK

1. output/ko/662/ har KLAR (ingen PAGAR utan KLAR). git status ren pa main (HEAD 89fafdb). git pull --ff-only "Already up to date".

```
$ bash scripts/k.sh ls /Users/max/StartKlart/output/ko/662/
KLAR
KOR
PAGAR
fortsatt.md
prompt.md

$ bash scripts/k.sh git status
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean

$ bash scripts/k.sh git pull --ff-only
Already up to date.
```

2. Kort test_sidnamn_532.py 3 ganger pa ren main (lokal server MEJL_TRANSPORT=mock). Alla 3/3 grona (7 passed).

```
$ bash scripts/k.sh python3 -m pytest tests/test_sidnamn_532.py -q -rs --no-header
7 passed, 5 warnings in 27.26s   # pass 1
7 passed, 5 warnings in 27.13s   # pass 2
7 passed, 5 warnings in 27.02s   # pass 3
```

3. git apply --3way 659.patch + 661.patch, kopierat 3 nya filer, restartade server. Kort test_sidnamn_532.py 3 ganger. Alla 3/3 grona (7 passed).

```
$ bash scripts/k.sh git apply --3way output/parkerat_651/659/659.patch
Applied patch to 'startklart/routes/eldstad.py' cleanly.
Applied patch to 'static/index.html' cleanly.
Applied patch to 'static/js/eldstad.js' cleanly.
Applied patch to 'tests/test_frontend_eldstad_behavior.py' cleanly.
Applied patch to 'tests/test_frontend_sektioner.py' cleanly.
Applied patch to 'tests/test_kh_kundflode_522.py' cleanly.

$ bash scripts/k.sh git apply --3way output/parkerat_651/661/661.patch
Applied patch to 'static/index.html' cleanly.
Applied patch to 'tests/test_frontend_eldstad_behavior.py' cleanly.

$ bash scripts/k.sh python3 -m pytest tests/test_sidnamn_532.py -q -rs --no-header
7 passed, 5 warnings in 27.57s   # pass 1
7 passed, 5 warnings in 27.10s   # pass 2
7 passed, 5 warnings in 27.30s   # pass 3
```

AVVIKELSE mot spec BDA: spec sager "git apply --3way output/parkerat_651/661/661.patch". 661.patch innehaller endast cacheversion-bumpen (20261127c->e) + 2 testrader (54 effektiva rader). Alla 659:s C2a-andringar (routes/eldstad.py, static/js/eldstad.js, test_frontend_sektioner.py, test_kh_kundflode_522.py) saknas i 661.patch. 661-rapportens "git diff" sparades som delta over 659, inte som fulltotal. Applicerade darfor 659.patch forst och sedan 661.patch for att aterskapa 661:s fulla tillstand (de 6 modifierade filerna + 3 nya).

4. Slutsats: test_sidnamn_532 faller varken pa ren main eller med patchen pa standalone-runs (3/3+3/3 grona). I 661:s fullsvit foll den dock. Slutsats: instabilt test vid full-suite-last (timing/resurs), inte orsakat av C2a. Spec BDB-vagen "Instabilt pa ren main" valdes.

Nyckelord: orsak.

## BDB - rattning

Status: OK

Lade wait_for_function i tests/test_sidnamn_532.py::test_c_hjalptext_syns_i_steg3_iphone_kf1 som vantar pa att hjalptext-elementets getBoundingClientRect ger w>0 && h>0 (timeout 5000 ms). Forvantningen oforandrad. Testet kort 3 ganger efter andringen: alla grona (7 passed).

```
$ bash scripts/k.sh git diff tests/test_sidnamn_532.py
@@ -182,6 +182,13 @@ def test_c_hjalptext_syns_i_steg3_iphone_kf1():
         br, p = _oppna(pw, 390, 844, kundflode=True)
         try:
             _klick_val(p, '[data-ifinns="ja"]')
+            p.wait_for_function(
+                "() => {"
+                "var el = document.querySelector('[data-isida-hjalp=\"1\"]');"
+                "if (!el) return false;"
+                "var r = el.getBoundingClientRect();"
+                "return r.width > 0 && r.height > 0;}",
+                timeout=5000)
             info = p.evaluate(

$ bash scripts/k.sh python3 -m pytest tests/test_sidnamn_532.py -q -rs --no-header
7 passed, 5 warnings in 27.28s   # pass 1
7 passed, 5 warnings in 27.19s   # pass 2
7 passed, 5 warnings in 27.26s   # pass 3
```

Cacheversion satt till v=20261127g i static/index.html (12 forekomster; inga e kvar).

```
$ bash scripts/k.sh grep -c 'v=20261127g' static/index.html
12
$ bash scripts/k.sh grep -n 'v=20261127e' static/index.html
(tomt, exit 1)
```

Nyckelord: hjalptext.

## BDC - svit, bild och commit

Status: OK

1. Riktat (fore svit): 156 passed (test_konstruktionshandling_651, test_frontend_sektioner, test_cacheversion_519, test_produkter_api, test_kh_kundflode_522, test_sidnamn_532, test_frontend_eldstad_behavior).

```
$ bash scripts/k.sh python3 -m pytest tests/test_konstruktionshandling_651.py tests/test_frontend_sektioner.py tests/test_cacheversion_519.py tests/test_produkter_api.py tests/test_kh_kundflode_522.py tests/test_sidnamn_532.py tests/test_frontend_eldstad_behavior.py -q -rs --no-header
156 passed, 6 warnings in 159.67s (0:02:39)
```

2. Sviten kord EXAKT EN GANG (bash scripts/svit.sh 663, loggfil /tmp/svit_663.log). Pytest-slutrader per fas:

```
FAS A: 4425 passed, 10 skipped, 51 warnings in 1541.26s (0:25:41)
FAS A RESULTAT: passed=4425 failed=0 errors=0 skipped=10
FAS B1: 74 passed, 22 warnings in 119.35s (0:01:59)
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2: 2 passed in 9.62s
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4501 failed=0 errors=0 skipped=10
```

Playwright-slutrad: ingen separat (Playwright-testerna i fas A kors som pytest).

Godkant per spec BDC.2: failed==0. Inga kanda instabila (362, 475, 463, 355) trafikerades som avvikelser.

3. Skarmbilder (390 px, lokal server MEJL_TRANSPORT=mock, utanfor sviten):

```
$ bash scripts/k.sh python3 output/korningar/663/skarmbild.py
vikt=600 display=''
vikt=200 display='none'
steg3_hjalptext={'text': 'Vanster och hoger raknas nar du star framfor eldstaden och tittar pa den.', 'w': 332, 'h': 37.1875}

$ bash scripts/k.sh ls -la output/korningar/663/*.png
-rw-r--r--  1 max  staff  40626 Nov 27 11:01 output/korningar/663/eldstad_200kg_invandig.png
-rw-r--r--  1 max  staff  55941 Nov 27 11:01 output/korningar/663/eldstad_600kg_invandig.png
-rw-r--r--  1 max  staff  47080 Nov 27 11:01 output/korningar/663/steg3_hjalptext_iphone_kf.png
```

4. Commit + push:

```
$ bash scripts/k.sh git commit -m "Ko 663: Skydd C2a konstruktionshandling pa servern"
[main d74fe11] Ko 663: Skydd C2a konstruktionshandling pa servern
 10 files changed, 557 insertions(+), 49 deletions(-)
 create mode 100644 startklart/rules/konstruktionshandling.py
 create mode 100644 tests/fixtures/konstruktionshandling_651.json
 create mode 100644 tests/test_konstruktionshandling_651.py

$ bash scripts/k.sh git push origin main
To https://github.com/MaxWallin/StartKlart.git
   89fafdb..d74fe11  main -> main
```

Nyckelord: SAMLAT.

## Forslag

1. 661.patch (output/parkerat_651/661/661.patch) sparades som delta mot 659 istallet for fulltotal mot origin. Forslag: nar nasta session parkerar efter misslyckad svit, savas en "full patch mot origin/main" (ex. `git diff origin/main > N.patch`) sa att en enda `git apply` racker. Eller: inkludera kedjan explicit i specen (applicera 659.patch + 661.patch).

2. Testinstabilitet i test_c_hjalptext_syns_i_steg3_iphone_kf1 (tests/test_sidnamn_532.py) berodde pa att hjalptext-elementet hann inte fa layout nar getBoundingClientRect anropades under hog last. En wait_for_function med w>0 && h>0 (timeout 5s) satter rimlig vantan. Overvag en projektbred helper (_vanta_pa_layout) som andra tester som matter bounding boxes kan aterbruka.

3. Spec BDA sa "git apply --3way output/parkerat_651/661/661.patch" men den patchen innehaller inte C2a-arbetet - bara en bump + 2 testrader. Markera i specen vilken bas-patch som ska appliceras forst om det handlar om en kedja.

## Avslutsrad

HEAD lokalt: d74fe11
origin/main: d74fe11
git status: ren (bortsett fran logs/server.pid som ar forvantad lokal pid-fil).
VPS ej kontrollerad.

SAMLAT
