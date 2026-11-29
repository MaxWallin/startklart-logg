# AVSLUTSRAPPORT — Session 414

## ML — baslinje och kartlaggning

Status: OK

`output/ko/413/KLAR` finns. `git switch main` + `git pull --ff-only`:
```
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
```
HEAD = origin/main = `d2fea6de11c811c95c183e71de5085a2da3b8abb`. Baslinje:
```
BASLINJE anvander HEAD d2fea6de11c811c95c183e71de5085a2da3b8abb
BASLINJE OK
```

Kartlaggning (grep):
```
static/index.html:845:  <span class='fasad-rad-text' id='eld-skorsten-rad'>Beraknas nar eldstaden ar placerad.</span>
static/js/eldstad.js:2214:  var skRad = document.getElementById('eld-skorsten-rad');
startklart/routes/eldstad.py:1400-1423  meta: nvi_fall/nvi_min_over_taktackning_m/uppfyllt osv. - UTAN a_punkt_m/genomforing_orsak/avstand_cc_nock_m
startklart/generators/fasadritning.py:968-974  meta sattet: a_punkt_m, genomforing_orsak, genomforing_x/y_m, avstand_cc_nock_m
startklart/rules/skorsten_genomforing.py:29-36  _text_nock / _text_vagg (ordagrann text)
```

Tester som laser gamla panel-text: inga. Grep efter `eld-skorsten-rad|eld-nvi-rad|Berknas nr|A-punkt|cc skorsten|Avstnd cc|skorsten sneddras` i `tests/` = matchar bara `test_genomforing_410.py` som laser PDF-text (inte panel-text). INGA befintliga tester laser nuvarande panel-text → andringen tillats.

Fastighetsbeteckning i ritningarna:
```
startklart/utils/beteckning.py:12  t = t_strip.title()      # 'LAHALL' -> 'Lahall'
startklart/generators/fasadritning.py:383  _bet_utan_kommun ger via full_beteckning 'Lahall'
startklart/generators/planritning_inomhus.py:724  _bet = beteckning (som-den-ar)
startklart/generators/situationsplan.py:298  _bet = beteckning (som-den-ar)
startklart/generators/kontrollplan_eldstad.py:70  _rita_rutor(..., varde=beteckning) (som-den-ar)

output/e2e_412/rita_efter.py:41  trakt='LAHALL'  <- ASCII i e2e-skript, inte i ritningskod
output/e2e_412/mat_skala.py:103  trakt='LAHALL'
config/testfastigheter.csv:2  0160;LAHALL 12:9;;max;...  <- UTF-8 OK, med a
```
→ ASCII-problemet 412 var i e2e-skripten (`rita_efter.py`, `mat_skala.py`). Ritnings-koden hanterar `trakt='LAHALL'` korrekt - testades i MN.

## MM — raderna i steg 4

Status: OK

Diff (nya rader i HTML, JS, route):
```
 static/index.html             |   6 +
 static/js/eldstad.js          |  46 ++++++
 startklart/routes/eldstad.py  |   3 +
```

HTML (nya rader under NVI):
```html
<div class='fasad-rad' id='eld-apunkt-rad-wrap' style='margin-top:6px;display:none'>
  <span class='fasad-rad-text' id='eld-apunkt-rad'></span>
</div>
<div class='fasad-rad' id='eld-cc-rad-wrap' style='margin-top:6px;display:none'>
  <span class='fasad-rad-text' id='eld-cc-rad'></span>
</div>
```

JS (ny global + ny funktion + hook i befintlig renderer):
```
var _eldFasadGenomforing = null;
function _eldFasadUppdateraApunktOchCc() { ... orsak==='nock' -> sneddras ... f\u00f6r att inte g\u00e5 genom nocken.
                                             orsak==='vagg' -> sneddras ... f\u00f6r att g\u00e5 genom taket innanf\u00f6r v\u00e4ggen.
                                             takform!=='platt' && cc>0 -> pulpettak: cc skorsten-h\u00f6g takfot  / annars cc skorsten-nock
                                         }
```
Samma backend-svar som ritningen - inga egna JS-berakningar.

Route (nya falt i meta-svaret):
```python
'a_punkt_m': meta.get('a_punkt_m'),
'genomforing_orsak': meta.get('genomforing_orsak'),
'avstand_cc_nock_m': meta.get('avstand_cc_nock_m'),
```

Panel-skarmbilder (MO): dator-nocklinje visar NVI+A-punkt+cc; dator-mitt visar NVI+cc utan A-punkt; iPhone fungerar lika.

## MN — tester och ritningskontroll

Status: OK

Ny `tests/test_steg4_rader_414.py` (13 tester). Server igang (`SERVER OK`). Kor nya + alla filer som specen krav:
```
bash scripts/k.sh python3 -m pytest tests/test_steg4_rader_414.py tests/test_frontend_kontrakt.py tests/test_skala_ritningar_409.py tests/test_skala_ovriga_412.py tests/test_genomforing_410.py tests/test_docs_storlek.py -q
...
69 passed, 6 warnings in 88.86s (0:01:28)
```

Ritningskontroll (via MN-testerna):
```
test_pdf_rader_horisontella_minst_7pt_svart: NVI 3000, A-punkt, cc skorsten-nock alla finns med size>=7pt, dir=(1,0), color=0, ingen overlapp
test_fasadritning_titel_innehaller_lahall: PDF-text innehaller 'Lah\u00e4ll' nar trakt='LAH\u00c4LL'
test_planritning_titel_innehaller_lahall: titel innehaller 'T\u00e4by Lah\u00e4ll 12:9'
test_situationsplan_titel_innehaller_lahall: situations-PNG skapas + Lahall med a visible i PNG
test_kontrollplan_titel_innehaller_lahall: Fastighetsbeteckning='T\u00e4by Lah\u00e4ll 12:9'
```

Fastighetsbeteckningen 'LAHALL' testad: generator-koden ratt. Rapporterar: scripts i `output/e2e_412/` matade ASCII (inte buggrelevant for produkten).

## MO — bilder och avslut

Status: OK

Bilder EFTER i `output/e2e_414/`:
```
76314  steg4_dator_mitt_panel.png        (NVI 1,3m fall 1, cc 1,85 m, INGEN A-punkt-rad)
77194  steg4_dator_nocklinje_panel.png   (NVI 1,0m fall 1, A-punkt 0,35 m, cc 0,35 m)
75219  steg4_iphone_mitt_panel.png       (390x844, samma text som dator-mitt)
80205  steg4_iphone_nocklinje_panel.png  (390x844, NVI+A-punkt+cc visas; sticky header taacker toppen - kand mobil-layout)
35155  fasad_textblock.png               (150 dpi, 3 horisontella svarta rader i Skorsten-blocket, ingen overlapp)
28304  fasad_titel.png                   (Fasadritning / T\u00e4by kommun kommun / Lah\u00e4ll 12:9 / Skala 1:100 (A3) / 2026-11-06)
11165  plan_titel.png                    (Planritning - Eldstad (skala 1:100) / T\u00e4by Lah\u00e4ll 12:9)
33912  kontrollplan_titel.png            (Fastighetsbeteckning: T\u00e4by Lah\u00e4ll 12:9)
66169  situ.png                          (Situationsplan - Eldstad/R\u00f6kkanal - T\u00e4by Lah\u00e4ll 12:9)
```

Alla bilder lasta via Read och beskrivna i chatten. Observerad avvikelse som INTE ar 414-arbete:
- Fasadritningens titelruta skriver 'T\u00e4by kommun kommun' (`kommunnamn_fullt` dubblerar 'kommun' nar inmatningen redan slutar pa 'kommun'). Rapporteras for kommande stadning.
- iPhone sticky header taacker toppen av panelen - kand mobil-layout.

STATUS.md: 414 overst, 411 flyttad till `docs/status_arkiv.md`. STATUS.md 19511 B (<20000). Commit:
```
[main 6947da5] 414: A-punkt- och cc-raderna i steg 4 + ritningars titelruta
 6 files changed, 438 insertions(+), 11 deletions(-)
 create mode 100644 tests/test_steg4_rader_414.py
```
Push:
```
To https://github.com/MaxWallin/StartKlart.git
   d2fea6d..6947da5  main -> main
```
spegla_docs.py: `Speglat 37 filer till /Users/max/StartKlart/output/docs`
server.sh stop → status `stoppad`, port 8000 fri (lsof returnerade tom).

granska:
```
SKREV /Users/max/StartKlart/output/granskning/414.md
```

Rapport aven till `output/korningar/414/rapport.md`.

VPS: ej kontrollerad.

## Fallna kommandon (ur granskning)

Redovisade i granskningen 414.md - alla handlar om iteration under utveckling: 5 grep/ls som faste i baslinjen, 5 x pytest tests/test_steg4_rader_414.py -x -q som faste tills testerna stod ratt, 3 x python3 output/e2e_414/bild_steg4.py tills networkidle-timeout bytdes mot domcontentloaded/commit, 1 modul-import utan PYTHONPATH, 1 lsof utan traffar:
```
2026-11-06T06:00:16Z  grep ... (fel sokvag situationsplan_eldstad.py)
2026-11-06T06:00:51Z  grep -n ... data/kommun*/lantmateriet*.json (sokvag saknas)
2026-11-06T06:04:34Z  ls output/e2e_414 (innan skapad)
2026-11-06T06:05:51Z  pytest ... -x -q (panel vis-check)
2026-11-06T06:07:11Z  pytest ... -x -q (stavning i raw-JS)
2026-11-06T06:08:44Z  pytest ... -x -q (PDF-size 6pt)
2026-11-06T06:10:26Z  pytest ... -x -q (planritning signatur)
2026-11-06T06:12:04Z  pytest ... -x -q (_to_poly)
2026-11-06T06:17:22Z  bild_steg4.py (goto timeout, byt till domcontentloaded)
2026-11-06T06:20:12Z  bild_ritningar.py (ModuleNotFoundError, PYTHONPATH)
2026-11-06T06:20:52Z  bild_steg4.py (timeout - 2a forsok)
2026-11-06T06:22:20Z  bild_steg4.py (timeout - 3e forsok, rattade till commit+wait_for_load_state)
2026-11-06T06:29:02Z  lsof -i :8000 (tom - exit 1)
```

## HEAD och origin

HEAD lokalt: `6947da5cb41010474286a205a4fe0db7545aa659`
origin/main: `6947da5cb41010474286a205a4fe0db7545aa659`
VPS: ej kontrollerad.

## Forslag

1. Fasadritningens titelruta skriver 'T\u00e4by kommun kommun' (dubbel 'kommun'). `kommunnamn_fullt` i `startklart/utils/beteckning.py` far ett `endswith('kommun')`-check innan ' kommun' laggs till. Nytta: snyggare titelruta. Risk: lag - tackt av tester om test_fasadritning_titel kompletteras med forvantat 'T\u00e4by kommun'.
2. iPhone: sticky header (StartKlart-loggen) ligger ovanpa fasadsteg-panelen. Antingen `padding-top` for `.wiz-panel` pa mobil, eller `header.position: static` i steg 4. Nytta: panelen blir fullt synlig pa mobil. Risk: lag - pavarkar bara visuell layout.
3. `output/e2e_412/rita_efter.py` och `mat_skala.py` matar generatorerna med `trakt='LAHALL'` (ASCII). Byt till `'LAH\u00c4LL'` sa att framtida 412-ombetningar/regressionsjamforelser visar ratt `Lah\u00e4ll` istallet for `Lahall`. Nytta: aterupprepningsbart; bilder i e2e_412 matchar verkligen produktionsflodet. Risk: ingen - gamla bilder paverkas ej.
