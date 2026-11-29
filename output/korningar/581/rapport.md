# 581 — Stegmatare: fasadsteget som fore 580, tester sex steg

Spec: /Users/max/StartKlart/output/spec/581_stegmatare_tester.md (1739 bytes).

## APP — andring (wizard.js)

Status: OK

- git status / git log --oneline -3 fore andring:

```
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean

7a1d2ba Genomforingssteget: numrering, bredd, valt lage, gummiband (580)
18eb61a Genomforing i tak som eget steg (577)
2cc3c85 Merge remote-tracking branch 'origin/natt/2026-11-21'
```

- Aterstalld synlighet i `static/js/wizard.js` `eldStegmatareSynka`: `step4El.style.display = fem ? '' : 'none'` och motsvarande for `line4El` (som i 18eb61a). Fasadsteget visas alltid i kundflodet.
- Numreringen 1..n utan dubbletter: `dot4.textContent = fem ? '6' : '4'`, `posOf(step===5) = femStegVisas ? 6 : 5`, `dot4Pos = femStegVisas ? 6 : 4`. Fasad ar alltid pos 5 och Handlingar ar alltid pos 6 i kundflodet.
- `?v=20261121c` -> `?v=20261121d` i `static/index.html` (11 forekomster).

- Diff mot 18eb61a (`bash scripts/k.sh git diff 18eb61a -- static/js/wizard.js`):

```diff
diff --git a/static/js/wizard.js b/static/js/wizard.js
index cb18e3a..e55bf60 100644
--- a/static/js/wizard.js
+++ b/static/js/wizard.js
@@ -56,6 +56,7 @@ var _eldWizStep3Guard = false;
 
 function eldStegmatareSynka() {
   var fem = (typeof _KUNDFLODE !== 'undefined' && _KUNDFLODE === true);
+  var fasadPanelAktivt = typeof eldFasadStegAktivt === 'function' && eldFasadStegAktivt();
   var step3gEl = document.getElementById('eld-step3g-wrap');
   var line3gEl = document.getElementById('eldline3g');
   if (step3gEl) step3gEl.style.display = fem ? '' : 'none';
@@ -64,13 +65,12 @@ function eldStegmatareSynka() {
   var line4El = document.getElementById('eldlinef');
   if (step4El) step4El.style.display = fem ? '' : 'none';
   if (line4El) line4El.style.display = fem ? '' : 'none';
-  var fasadPanelAktivt = typeof eldFasadStegAktivt === 'function' && eldFasadStegAktivt();
   var dotG = document.getElementById('eldd3g');
   if (dotG) dotG.textContent = '4';
   var dotF = document.getElementById('elddf');
   if (dotF) dotF.textContent = '5';
   var dot4 = document.getElementById('eldd4');
-  if (dot4) dot4.textContent = fem ? (fasadPanelAktivt ? '6' : '5') : '4';
+  if (dot4) dot4.textContent = fem ? '6' : '4';
   return fem;
 }
 
@@ -110,7 +110,7 @@ function eldWizStep(n) {
     if (step === 3) return 3;
     if (step === 'g') return 4;
     if (step === 4) return femStegVisas ? 5 : 4;
-    if (step === 5) return femStegVisas ? (fasadPanelAktivt ? 6 : 5) : 5;
+    if (step === 5) return femStegVisas ? 6 : 5;
     return 0;
   }
   var curPos = posOf(n);
@@ -125,14 +125,17 @@ function eldWizStep(n) {
   _cls(document.getElementById('eldd3'), document.getElementById('eldl3'), 3);
   if (femStegVisas) _cls(document.getElementById('eldd3g'), document.getElementById('eldl3g'), 4);
   if (femStegVisas) _cls(document.getElementById('elddf'), document.getElementById('eldlf'), 5);
-  var dot4Pos = femStegVisas ? (fasadPanelAktivt ? 6 : 5) : 4;
+  var dot4Pos = femStegVisas ? 6 : 4;
   _cls(document.getElementById('eldd4'), document.getElementById('eldl4'), dot4Pos);
   var ln1 = document.getElementById('eldline1'); if (ln1) ln1.className = 'wp-line' + (1 < curPos ? ' done' : '');
   var ln2 = document.getElementById('eldline2'); if (ln2) ln2.className = 'wp-line' + (2 < curPos ? ' done' : '');
   var ln3 = document.getElementById('eldline3'); if (ln3) ln3.className = 'wp-line' + (3 < curPos ? ' done' : '');
   var ln3g = document.getElementById('eldline3g'); if (ln3g && femStegVisas) ln3g.className = 'wp-line' + (4 < curPos ? ' done' : '');
   if (femStegVisas && line4El) line4El.className = 'wp-line' + (5 < curPos ? ' done' : '');
-  if (n === 'g' && typeof eldDrawCanvasG === 'function') eldDrawCanvasG();
+  if (n === 'g') {
+    if (typeof _eldGenomfrBlockUppdatera === 'function') _eldGenomfrBlockUppdatera();
+    if (typeof eldDrawCanvasG === 'function') eldDrawCanvasG();
+  }
   if (n === 4 && femStegVisas && fasadPanelAktivt && typeof eldFasadStegOppnas === 'function') eldFasadStegOppnas();
   if (n === 3 && typeof eldUppdateraGenKnapp === 'function') eldUppdateraGenKnapp();
   if (document && document.body) {
```

(Kvarvarande skillnader mot 18eb61a ar `fasadPanelAktivt`-flyttet upp och `_eldGenomfrBlockUppdatera`-anropet, bade fran 580 — avsiktligt behallna per spec.)

Nyckelord APP: wizard.js — OK.

## APQ — tester, avslut

Status: OK (fyra svit-filer korda; en avvikelse i test_genomforing_steg_577::test_h enligt spec).

- Testandringar:
  - `tests/test_stegmatare_rokkanal.py`: `dot4_text == '5'` -> `'6'` i bada testerna (asserts om dot-numrering).
  - `tests/test_justeringar_376.py`: `_las_stegmatare` lagt till `eldd3g`/`eldl3g`. `test_a_fem_steg_under_kundflode` forvantar nu `[('1','Fastighet'), ('2','Uppgifter'), ('3','Planritning'), ('4','Genomforing'), ('5','Fasad'), ('6','Handlingar')]`. test_b (kundflode=0), test_c, test_d, test_e ororda.

- Server: `bash scripts/k.sh bash scripts/server.sh start KUNDFLODE=1`. MEJL_TRANSPORT=mock, KUNDFLODE=1 verifierat via `ps -E -o pid,command -p <pid>`.

- Pytest-slutrad (`tests/test_stegmatare_rokkanal.py tests/test_justeringar_376.py tests/test_genomforing_steg_577.py tests/test_cacheversion_519.py`):

```
============= 1 failed, 21 passed, 5 warnings in 221.47s (0:03:41) =============
```

- Avvikelse: `tests/test_genomforing_steg_577.py::test_h_dotetiketter_unika_och_i_foljd_utan_fasad` FAILED. Forvantat `[1,2,3,4,5]`, fick `[1,2,3,4,5,6]`. Fasadsteget visas nu alltid i kundflodet enligt spec. Oandrad enligt spec ("ratt i 582").

- Skarmbild 375x812 dsf=2 av genomforingssteget: `output/korningar/581/bilder/genomforing_375x812.png`. Stegmataren visar sex steg i foljd: `1 Fastighet`, `2 Uppgifter`, `3 Planritning`, `4 Genomforing` (aktivt, morkbla fylld prick), `5 Fasad`, `6 Handlingar` (bada ljusa). Ingen horisontell rullning (viewport 375 px). Avvikelse: etiketterna radbryts med en avslutande bokstav pa ny rad ("Fastighe t", "Uppgifte r", "Planritnin g", "Genomforin g", "Fasa d", "Handlinga r"). Prickarna sjalva ar hela.

- Nyckelord APQ: SAMLAT — i sista raden.

## Forslag

- 582: justera `test_h_dotetiketter_unika_och_i_foljd_utan_fasad` till `[1,2,3,4,5,6]` (eller rakna bort fasad-dot) och eventuellt sankt font-storlek/bredd pa `.wp-label` sa etiketterna blir hela vid 375 px. `test_h2` (med fasad) passerar redan `[1,2,3,4,5,6]`.
- Overvag att skippa fasad-stegets dot-logic nar panelen saknas (klick leder till icke-aktiverad panel) — kan forvirra piloten.

## HEAD

- HEAD lokalt (main): `3d2357891ae424b59f710ed50854ebf915ee1c40`
- origin/main EFTER push: `3d2357891ae424b59f710ed50854ebf915ee1c40`
- VPS: ej kontrollerad.

SAMLAT: OK
