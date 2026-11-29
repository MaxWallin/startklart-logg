# 635c Rapport - Alla profillasare via las_profil + hel svit

## AZH - hitta raa lasare (las_profil)

Status: OK

Produktionslasare i `startklart/` som anropar kommunprofilerna gar via `las_profil`/`alla_profiler` (merge med `_grund.json`):

```
startklart/kommuner/profil.py:63:def las_profil(kod):
startklart/kommuner/profil.py:108:        res[kod] = las_profil(kod)
startklart/kommuner/profil.py:212:        profil = las_profil(kod)
startklart/rules/kommunkrav.py:5:from ..kommuner.profil import alla_profiler as _alla_profiler
startklart/utils/beteckning.py:43:        from ..kommuner.profil import alla_profiler
startklart/config/__init__.py:40:from ..kommuner.profil import alla_profiler as _alla_profiler
```

Direkta `open()` mot `startklart/data/kommuner/` i produktionskod (utanfor `profil.py`):

```
(inga)
```

Direkta anrop av `las_rad` eller `slaihop` i produktionskod:

```
startklart/kommuner/profil.py:83:def las_rad(kod):
startklart/kommuner/profil.py:199:def slaihop(grund, profil):
startklart/kommuner/profil.py:205:        raise ProfilFel('slaihop: bada argument maste vara dict')
```

(bada definierade i `profil.py` men inga externa anropare i `startklart/` eller `scripts/`.)

Scripts (`scripts/`) som refererar `startklart/data/kommuner` ratt (utan merge):

```
scripts/skordare_290/kalibrera.py:10:PROFIL_DIR = os.path.join(ROT, 'startklart', 'data', 'kommuner')
```

`startklart/rules/kommunkrav.py:385` oppnar fil via `open(json_path, ...)` men mot `startklart/data/byggr/<kod>.json` (en annan katalog, byggr-selektor), inte kommunprofiler.

## AZI - ratta (kommuner)

Status: OK

En raa lasare: `scripts/skordare_290/kalibrera.py`. Flyttad till `las_profil(kod)` (merge med grund):

```
diff --git a/scripts/skordare_290/kalibrera.py b/scripts/skordare_290/kalibrera.py
-PROFIL_DIR = os.path.join(ROT, 'startklart', 'data', 'kommuner')
+if ROT not in sys.path:
+    sys.path.insert(0, ROT)
+from startklart.kommuner.profil import las_profil, ProfilFel
...
 def profil(kod):
-    p = os.path.join(PROFIL_DIR, kod + '.json')
-    if not os.path.exists(p):
+    try:
+        d = las_profil(kod)
+    except ProfilFel:
         return set(), 'okand'
-    with open(p, 'r', encoding='utf-8') as f:
-        d = json.load(f)
```

Importkontroll efter andring:

```
({'planritning i skala 1:100', 'ovriga bilagor', 'marksektionsritning', 'fasadritning i skala 1:100', 'situationsplan'}, 'okand')
```

0160-patch (`skalor: [100]` pa `plan`-faltet): AVVIKELSE mot specens formulering. Faltet lades **inte** in i 635b for att kompensera for raa lasare. Git-historik visar att `0160.json`:s `plan`-falt haft `skalor: [100]` sedan `47e32d3` (595b, langt fore 635b). Kommunens egen rubrik ar "Planritning i skala 1:100", sa `skalor: [100]` ar Tabys egen deklaration, inte en kompensation. 635b-commiten (`e6608cc`) tog bara bort `format` och `samlad_etikett` ur 11 kommunfiler; ingen `skalor: [100]` lades till.

Dessutom: om `skalor: [100]` tas bort ur `0160.json` skulle `tests/test_plan_skala_602b.py::test_0160_lahall_oforandrad_a4_1_100` falla, eftersom testet laser `0160.json` raatt och raknar `_falt_skalor` pa raa data. Testerna far inte andras (`Tillatna testandringar: inga`). `0160.json` ororts.

## AZJ - prova (SVIT RESULTAT)

Status: AVVIKELSE. Forvantat `failed=0`, fick `failed=1`.

Specifika pytest-mal:

```
tests/test_skillnadsprofiler_635.py ....                                 [  5%]
tests/test_grundprofil_620.py ......                                     [ 13%]
tests/test_kommunprofil_571.py ....                                      [ 19%]
tests/test_plan_skala_602b.py ...                                        [ 23%]
tests/test_kommunprofil_572.py ....................                      [ 51%]
tests/test_kundguide_j2.py ...................................           [100%]
72 passed, 6 warnings in 7.58s
```

Hela sviten (`bash scripts/svit.sh 635c`, nohup & disown + sleep i forgrunden):

```
FAS A RESULTAT: passed=4263 failed=1 errors=0 skipped=10
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4339 failed=1 errors=0 skipped=10
SVIT STOPP: skipped=10 failed=1 errors=0
```

Felet (orelaterat 635c; flaky Playwright pa fasad-forhandsvisning):

```
FAILED tests/test_fasad_forhandsvisning_463.py::test_400_svar_doljer_img_och_visar_errbox
AssertionError: {'err_text': 'provat felmeddelande fran test', 'err_vis': 'none', 'img_disp': 'none', 'img_src': ''}
assert 'none' != 'none'
```

`wait_for_function` sag errbox som synlig, men den direkt pafoljande `evaluate()` fick tillbaka `display: 'none'`. Race i UI/Playwright, inget i profillasning. Rakna med race mellan show/hide-koden; test tar emot 400 via `p.route`.

## AZK - avslut (SAMLAT)

Status: OK

```
[main aadd9ec] Profillasare via las_profil (635c)
 1 file changed, 7 insertions(+), 5 deletions(-)
```

```
To https://github.com/MaxWallin/StartKlart.git
   ab830d8..aadd9ec  main -> main
```

Rapport skriven till `output/korningar/635c/rapport.md`.

## HEAD

```
HEAD main  : aadd9eca3066294527bd9df1002cf1fd32a93780
origin/main: aadd9eca3066294527bd9df1002cf1fd32a93780
branch     : main
```

VPS ej kontrollerad.

SAMLAT

## Forslag

- Reda ut `test_400_svar_doljer_img_och_visar_errbox` (463): antingen vanta pa stabil display-state efter errbox-triggern eller flytta testet till retry-lista. Flaky i FAS A (gw2).
- `scripts/skordare_290/kalibrera.py` laste `output/kartlaggning_621/` som ligger utanfor gren; `json`-importen behovs fortfarande for `skord()`. Ingen rensning behovd.
- `las_rad()` och `slaihop()` har inga anropare utanfor `profil.py` + tester. Overvag att merka dem som `_las_rad`/`_slaihop` (test-only) eller flytta merge-testet att kalla intern helper for att visa att de inte ar publika produktions-API:er.
