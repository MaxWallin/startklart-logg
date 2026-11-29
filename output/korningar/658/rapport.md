# Session 658 - rapport

## BCK - patch

Status: OK

Specfil 2710 bytes bekraftad. Ko 657 hade KLAR (ingen PAGAR utan KLAR).

```
$ bash scripts/k.sh wc -c output/spec/658_vald_byggnad_647_648.md
    2710 output/spec/658_vald_byggnad_647_648.md
$ bash scripts/k.sh git status
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
$ bash scripts/k.sh git pull --ff-only origin main
Already up to date.
$ bash scripts/k.sh git apply --check output/parkerat_647_648/647_648.patch
(ingen utskrift - OK)
$ bash scripts/k.sh git apply output/parkerat_647_648/647_648.patch
(ingen utskrift - OK)
$ bash scripts/k.sh cp output/parkerat_647_648/test_vald_byggnad_647.py tests/
$ bash scripts/k.sh cp output/parkerat_647_648/test_inget_register_648.py tests/
```

Patch applicerades mot HEAD 89fafdb; tre filer andrades (static/index.html, static/js/eldstad.js, static/js/map.js) och tva nya testfiler kopierades.

Nyckelord: patch.

## BCL - testandringar

Status: OK

Beslut per test:

- 470 `test_js_laser_narmaste_bostad_fran_byggnaden`: efter patchen finns `narmaste_bostad_m` inte langre i static/js/eldstad.js (patchen tar bort las-raderna). Varde raknas och anvands bakom kulisserna i startklart/routes/eldstad.py (anvands for tilluftstext, se test_tilluft_grannhus.py). Forvantningen flyttad fran JS till backend-python.
- 470 playwright-tester (`test_mappning_kand_avstand_dator`, `_iphone`, `test_mappning_okant_avstand_utelamnar_raden`, `test_reservfallet_visar_valjfaltet`): kortet visar inte langre fastighetstyp-las-rad, narmaste-bostad-rad eller lm-kalla. Forvantningar andrade till `dold` for ft_row/nb_row/kalla. Text-asserts (ft_text/nb_text) borttagna eftersom raderna inte visas. wrap och kallningslogiken for valjfaltet (synlig i reservfallet, dold vid kand mappning) kvar.
- 469:295/304: tester kontrollerar ren VISNINGSTEXT (las_syn + las_text pa `eld-sel-fastighetstyp` + `-val`). Forval-funktionen (varde == 'enbostadshus' pa dolda input `eld-byggnadstyp`) finns kvar och testas pa rad 294/303 - oandrad. Las-rads-visningen var det som patchen tog bort, sa forvantningarna 295/296 och 304/305 andrades till `las_syn == 'dold'` och `las_text == ''`.
- 472:56: `assert 'Ur registret:' in js` -> `assert 'Ur registret:' not in js` eftersom patchen tog bort prefixet ur `_eldMattRutaKompakt`/`_skMattRutaKompakt`.

```
$ bash scripts/k.sh git diff tests/test_visa_hamtade_470.py tests/test_fastighetstyp_tilluft_469.py tests/test_visa_skorsten_472.py
diff --git a/tests/test_fastighetstyp_tilluft_469.py b/tests/test_fastighetstyp_tilluft_469.py
@@ test_fastighetstyp_laes_text_och_varde_ratt_i_kundflode_dator @@
-    assert las_syn == 'synlig', '...ska vara synlig: ' + las_syn
-    assert las_text == 'Villa/sm\u00e5hus', '...Villa/smahus: ' + las_text
+    assert las_syn == 'dold', '...ska vara dold: ' + las_syn
+    assert las_text == '', 'las-text ska vara tom: ' + las_text
(samma for _iphone-testet)

diff --git a/tests/test_visa_hamtade_470.py b/tests/test_visa_hamtade_470.py
@@ test_js_laser_narmaste_bostad_fran_byggnaden @@
-    js = pathlib.Path('static/js/eldstad.js').read_text(encoding='utf-8')
-    assert 'narmaste_bostad_m' in js
+    py = pathlib.Path('startklart/routes/eldstad.py').read_text(encoding='utf-8')
+    assert 'narmaste_bostad_m' in py

@@ test_mappning_kand_avstand_dator (och _iphone) @@
-    assert s['ft_row'] == 'synlig', s
-    assert s['ft_text'] == 'Villa/sm\u00e5hus', s
-    assert s['nb_row'] == 'synlig', s
-    assert s['nb_text'] == '13,8', s
-    assert s['kalla'] == 'synlig', s
+    assert s['ft_row'] == 'dold', s
+    assert s['nb_row'] == 'dold', s
+    assert s['kalla'] == 'dold', s

@@ test_mappning_okant_avstand_utelamnar_raden @@
-    assert s['ft_row'] == 'synlig', s
+    assert s['ft_row'] == 'dold', s
     assert s['nb_row'] == 'dold', s
-    assert s['kalla'] == 'synlig', s
+    assert s['kalla'] == 'dold', s

@@ test_reservfallet_visar_valjfaltet @@
     assert s['wrap'] == 'synlig', s
     assert s['ft_row'] == 'dold', s
-    assert s['nb_row'] == 'synlig', s
-    assert s['nb_text'] == '7', s
-    assert s['kalla'] == 'synlig', s
+    assert s['nb_row'] == 'dold', s
+    assert s['kalla'] == 'dold', s

diff --git a/tests/test_visa_skorsten_472.py b/tests/test_visa_skorsten_472.py
-    assert 'Ur registret:' in js
+    assert 'Ur registret:' not in js
```

Nyckelord: forvantning.

## BCM - svit och commit

Status: STOPP (21 failed i fas A - icke tillatna testfiler)

Server startad med MEJL_TRANSPORT=mock. Sviten kordes EXAKT EN GANG (`bash scripts/svit.sh 658`). Skarmbild sparad till output/korningar/658/steg1.png (390 px).

```
$ bash scripts/k.sh bash scripts/server.sh start MEJL_TRANSPORT=mock
NEON VAKEN 1.4
SERVER OK
$ bash scripts/k.sh python3 output/korningar/658/skarmbild.py
$ bash scripts/k.sh ls -la output/korningar/658/steg1.png
-rw-r--r--  1 max  staff  84206 Nov 27 07:16 steg1.png
```

### Svitutfall (slutrad per fas och totalt)

```
FAS A RESULTAT: passed=4372 failed=21 errors=0 skipped=10
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4448 failed=21 errors=0 skipped=10
SVIT STOPP: skipped=10 failed=21 errors=0
```

Playwright slutrader fran faserna:

```
21 failed, 4372 passed, 10 skipped, 51 warnings in 1572.49s (0:26:12)
74 passed, 22 warnings in 119.84s (0:01:59)  (fas B1)
2 passed in 9.35s                            (fas B2)
```

### 21 failures per testfil

```
tests/test_ordning_steg3_284.py:163    x2
tests/test_faktaruta_rokror_387.py:128,151,176   x3
tests/test_frontend_kontrakt.py:51    x1
tests/test_visa_skorsten_472.py:199,214   x2
tests/test_rokror_stos150_282.py:160,182,212   x3
tests/test_rokror_forifyllning_211.py:153,188,224   x3
tests/test_rokror_alternativ_297.py:151,170,189   x3
tests/test_stosledtext_219.py:118   x1
tests/test_paket_a_466.py:139   x2
tests/test_matt_ruta_189.py:99   x1
```

Felorsak genomgaende: tester kontrollerar att `'Ur registret'`, `'ur registret'`-badgen eller `'Registret svarar inte'` finns i matt-ruta/HTML. Patchen tog bort dessa strangar i enlighet med spec 648. Ingen av de 21 failures ar en av de tillatna instabila (362, 475, 463, 355).

Avvikelse: 472:199 och 472:214 misslyckas aven - de testar `'Ur registret:' in t` i playwright-uppsattningar som inte star i den tillatna listan (bara rad 56 ar tillaten att andra enligt specen).

Forvantat gronare utfall (0 failed eller bara kanda instabila). Fick 21 failed. Enligt spec steg 4: 'Annars: spara git diff till output/parkerat_647_648/658.patch, git checkout -- . och ta bort nya filer du skapat, STOPP.'

```
$ bash scripts/k.sh git diff > output/parkerat_647_648/658.patch
$ bash scripts/k.sh wc -l output/parkerat_647_648/658.patch
     345 output/parkerat_647_648/658.patch
$ bash scripts/k.sh bash scripts/server.sh stop
$ bash scripts/k.sh git checkout -- static/index.html static/js/eldstad.js static/js/map.js tests/test_visa_hamtade_470.py tests/test_fastighetstyp_tilluft_469.py tests/test_visa_skorsten_472.py
$ bash scripts/k.sh rm -f tests/test_vald_byggnad_647.py tests/test_inget_register_648.py
$ bash scripts/k.sh git status
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
```

Ingen commit, ingen push. Allt revertat. Diff sparat i output/parkerat_647_648/658.patch.

Nyckelord: SAMLAT.

## Forslag

De 21 failures faller alla pa att tester (284, 387, kontrakt, 472:199/214, 282, 211, 297, 219, 466, 189) kontrollerar den gamla texten 'Ur registret' eller 'registret' som patchen 648 avskaffar. Specen for 658 ger inte mandat att andra dem. Forslag: ta fram en separat spec 659 som listar samtliga 21 testrader + text-asserts som behover uppdateras (fran 'Ur registret' till inget prefix, resp 'registret svarar inte' -> 'produktinformationen kan inte laddas'), och kor hela flytten dar. 658.patch ligger kvar som underlag. Fall sedan 658:s tva nya testfiler + den godkanda 469/470/472-delen in i den nya specens svit nar textbytet ar genomfort i alla tester.

## HEAD

```
HEAD main: 89fafdb Ko 657: pilotkontrollen datadriven ur profilerna
origin/main: 89fafdb Ko 657: pilotkontrollen datadriven ur profilerna
git status: nothing to commit, working tree clean
VPS: ej kontrollerad
```

SAMLAT
