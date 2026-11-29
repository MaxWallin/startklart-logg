# 565c — rapport

## AKR — var i koden

Git status (vid start) och de senaste tre commits pa main:

```
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
---
dd48fae Planritning: mattexter utanfor, A-matt fritt (565b)
ee99d4e A-matt: eldstad pa golv, tydligare planritning, brandavstand bort (565)
cfa28be A-matt sista rattningar (562c): taklutning i Not 1, teckenforklaring utanfor byggnad
```

Vinkelbagen/'26,5°' hittades i `startklart/generators/fasadritning.py:1610-1644`
i `_rita_vy_gavel` — ett enda block som tacker alla fall (utan genomforing,
mot nock, bort fran nock; F-01 och F-02 dar lutningen ritas). Logiken valde
x0 = 0.0 (eller `bredd` for pulpettak nar flip) och ritade en bage med
`radie = min(bredd * 0.3, 1.5)` fran takfoten och in i taket — vilket for
`bredd=8.7` gav en 1,5 m stor bage och textplats ~(1.75, 3.16) nara
skorstenens genomforing. Nyckelord: git status. Status: OK

## AKS — vinkelmarkering, en regel for alla fall

Blocket 1610-1644 ersattes med ett anrop till en ny hjalpare
`_rita_taklutnings_vinkel(ax, bredd, vagg, nock, lut, sy_vy, sk_bot,
sk_topp, _sb_g, takform, flip)` som:

- Valjer mellan takfot vanster (x0=0) och hoger (x0=bredd); pulpettak har
  bara ett val.
- Diskvalificerar vanster (mattkedjor pa vanster sida) och hoger om
  skorstenen nar fram till hogervaggen (sk_h > bredd-1.1 samtidigt som
  sk_bot < vagg+1.2).
- Ger fallback `_rita_vinkel_fallback` inne i takfaltet med radie 0.55,
  text roterad som takfallet och vit bakgrund om ingen sida duger.
- Utanfor-varianten `_rita_vinkel_utanfor` ritar en 0.8 m horisontell
  referens, en 0.8 m takfalls-forlangning ut fran takfoten och en 0.6 m
  bage mellan dem. Texten placeras pa text_r = radie + 0.35 utanfor bagen.

Rad i taklutningsblocket i `_rita_vy_gavel` bytt (gammal 1610-1644 → ny
1610-1618). Hjalparna lagdes till i `fasadritning.py:1361-1452` (fore
`_rita_vy_langsida`). Rakt infogat, testfalen passerar. Nyckelord: takfot.
Status: OK

```
--- gamla
-            if takform == 'pulpettak':
-                x0 = bredd if flip else 0.0
-            else:
-                x0 = 0.0
-            if x0 == 0.0:
-                start_ang = 0.0
-                end_ang = lut
-            else:
-                start_ang = 180.0 - lut
-                end_ang = 180.0
-            radie = min(bredd * 0.3, 1.5)
+++ nya
+            _rita_taklutnings_vinkel(ax, bredd, vagg, nock, lut,
+                                       sy_vy, sk_bot, sk_topp,
+                                       _sb_g, takform, flip)
```

## AKS2 — planritning: lagespilar vinkelrata

Rad ca 968-983 i `startklart/generators/planritning_inomhus.py` (AKO
skifte for yttervagg-pilar parallella med A-mattet) saknade skifte av
`fot` — bara `start` flyttades. Pilen fran skiftad start till
ursprunglig fot blev snedad. Nya raderna flyttar BADE start och fot med
samma `(_dx_s, _dy_s)`, sa pilriktningen bevaras axelparallell. For
axelriktade byggnader ar perpendikular mot vagg = axelparallell.

Andrade rader (i den nya pil-blocken):

```
+                    if _pa_a >= _pa_b:
+                        _dx_s = _pxa * _shift
+                        _dy_s = _pya * _shift
+                    else:
+                        _dx_s = -_pxa * _shift
+                        _dy_s = -_pya * _shift
+                    _ny_start = (_psx + _dx_s, _psy + _dy_s)
+                    _ny_fot = (_pfx + _dx_s, _pfy + _dy_s)
+                    _pil['fot'] = _ny_fot
```

Nyckelord: takfot (av beteckningsmallen). Status: OK

## AKT — rokkanalen ar schematisk

- `_rita_invandig_rokkanal` (fasadritning.py:1250): etikett bytt fran
  `R\u00f6kkanal (inv\u00e4ndig, dold)` till `R\u00f6kkanal (inv\u00e4ndig, schematisk)`.
- `_bygg_anmarkningar_grupper` (1685-1689) och `_bygg_anmarkningar_rader`
  (1740-1745): `Streckad linje = inv\u00e4ndig r\u00f6kkanal, dragen inne i
  huset.` → `Streckad linje = inv\u00e4ndig r\u00f6kkanal, schematiskt ritad.
  Verklig dragning best\u00e4ms av installat\u00f6ren enligt tillverkarens
  monteringsanvisning.`
- `planritning_inomhus.py:878`: legend-etikett
  `Streckad linje = inv\u00e4ndig r\u00f6kkanal` → `Streckad linje = inv\u00e4ndig
  r\u00f6kkanal (schematisk)`.

De tre andringarna ar bara aktiva nar rokkanalen ritas (genomforing pa
annat stalle) — villkoren `_am > 0`, `_a_matt > 0.01` respektive
`_rita_invandig_rokkanal`-kalladen styr detta.

```
grep -c 'schematisk' output/korningar/565c/bilder/*.png | head -1
# (bildfiler, text visas i PDF; se PDF-render)
```

Nyckelord: schematisk. Status: OK

## AKU — tester

Nya testfall:

- `tests/test_a_matt_562.py::test_565c_pdf_text_schematisk_och_monteringsanvisning`
  — fasadens PDF innehaller 'schematisk' och 'monteringsanvisning'.
- `tests/test_a_matt_562.py::test_565c_vinkeltext_utanfor_byggnad_eller_fallback_i_tak[utan_genomforing|mot_nock|bort_fran_nock]`
  — vinkeltextens bbox ligger utanfor byggnadens kontur ELLER (fallback) helt
  inom takpolygonen.
- `tests/test_a_matt_562.py::test_565c_vinkeltext_overlappar_inga_andra_texter[utan_genomforing|mot_nock|bort_fran_nock]`
  — vinkeltexten overlappar inga andra texter (tolerans 1.0 px).
- `tests/test_planritning_565.py::test_565c_alla_lagespilar_axelparallella[skorsten_pos0|1]`
  — alla lagespilar axelparallella (dx==0 eller dy==0, tolerans 1e-6).

Kor av test_a_matt_562, test_planritning_565, test_skorsten_hojd_559,
test_pdf_layout_370, test_etiketter_overlapp_362,
test_planritning_namnruta_537:

```
================== 82 passed, 8 skipped, 6 warnings in 27.41s ==================
```

Nyckelord: passed. Status: OK

## AKV — bilder, avslut

`python3 scripts/bilder_565c.py` renderade tre fall x (F-01, F-02) +
tre planritningar till `output/korningar/565c/bilder/` (150 dpi). Enligt
sammanfattning.json:

```
  {'fall': 'utan_genomforing', 'nvi_fall': 1, 'nockhojd_m': 4.92,
   'skorsten_topp_m': 5.36, 'skorsten_over_nock_m': 0.44,
   'skorsten_over_takbelaggning_m': 1.3, 'a_matt_m': None,
   'genomforing_y_m': 2.5, 'taklutning_grader': 26.5,
   'vinkel_placering': 'takfot_hoger'}
  {'fall': 'med_amatt_1_5_mot_nock', 'nvi_fall': 1, 'nockhojd_m': 4.92,
   'skorsten_topp_m': 5.81, 'skorsten_over_nock_m': 0.89,
   'skorsten_over_takbelaggning_m': 1.0, 'a_matt_m': 1.5,
   'genomforing_y_m': 4.0, 'taklutning_grader': 26.5,
   'vinkel_placering': 'takfot_hoger'}
  {'fall': 'med_amatt_1_5_bort_fran_nock', 'nvi_fall': 2,
   'nockhojd_m': 4.92, 'skorsten_topp_m': 4.51,
   'skorsten_over_nock_m': -0.41,
   'skorsten_over_takbelaggning_m': 1.2, 'a_matt_m': 1.5,
   'genomforing_y_m': 1.0, 'taklutning_grader': 26.5,
   'vinkel_placering': 'takfot_hoger'}
```

Commit och push:

```
[main 1945b09] Fasad: vinkel vid takfot, rokkanal schematisk (565c)
 5 files changed, 391 insertions(+), 37 deletions(-)
 create mode 100644 scripts/bilder_565c.py
To https://github.com/MaxWallin/StartKlart.git
   dd48fae..1945b09  main -> main
```

Nyckelord: SAMLAT. Status: OK

## Forslag

- Lagga en inline-helpare for att hamta vinkelns slutliga etikettbbox
  ur figuren (nu rakna om via geometri i scripts/bilder_565c.py). Da
  blir sammanfattning.json garanterat trogen det matplotlib faktiskt
  ritade; nuvarande losning baseras pa samma `_duger`-regel som
  generatorn.
- Pulpettak har bara en takfot. Om pulpettaks "laga" takfot ligger pa
  vanstersidan triggar fallback alltid (mattkedjor). Fallback-grafiken
  bor granskas visuellt av Max i ett riktigt pulpettaksfall.
- Hjalplinjen fran eldstadens mitt till pilens start (AKS2 "tunn
  streckad hjalplinje ... om det behovs") implementerades inte;
  nuvarande losning laser bara in start/fot sidleds och sa lange
  shift < _ELD_W/2 ligger start fortfarande innanfor eldstaden, sa det
  ar tydligt utan hjalplinje. Lagg till om Max beder om det.

## HEAD

Lokalt (main):        1945b09
origin/main EFTER push: 1945b09
(VPS ej kontrollerad.)

SAMLAT: OK
