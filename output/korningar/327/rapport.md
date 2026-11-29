# AVSLUTSRAPPORT session 327

## AZ — rattning
Status: OK
Nyckelord: BASLINJE

`git switch main` + `git pull --ff-only` + HEAD-kontroll:
```
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
75f1efad1b9639bf722eb18787b2438a08dc8530
75f1efad1b9639bf722eb18787b2438a08dc8530
```

`baslinje.py`:
```
BASLINJE anvander HEAD 75f1efad1b9639bf722eb18787b2438a08dc8530
BASLINJE OK
```

Server start:
```
SERVER OK
```

Fore andring, `pytest tests/test_frontend_kontrakt.py`:
```
........F                                                                [100%]
=================================== FAILURES ===================================
________________________ test_alle_eldstad_params_i_js _________________________
E       AssertionError: Saknade fd.append i JS for eldstadrouten: ['vagg_bak_finns', 'vagg_bak_cm', 'vagg_bak_brannbar', 'vagg_vanster_finns', 'vagg_vanster_cm', 'vagg_vanster_brannbar', 'vagg_hoger_finns', 'vagg_hoger_cm', 'vagg_hoger_brannbar']
tests/test_frontend_kontrakt.py:108: AssertionError
1 failed, 8 passed in 1.85s
```

Diff `static/js/eldstad.js` (forEach -> nio bokstavliga anrop):
```
@@ -1409,12 +1409,18 @@ function eldGenerate() {
     var _rg = (eldRiktningGrad !== null) ? eldRiktningGrad
               : eldAutoRiktning(eldPlacement.x, eldPlacement.y);
     fd.append('eld_riktning_grad', String(_rg));
-    ['bak', 'vanster', 'hoger'].forEach(function(k) {
-      var a = eldZonerSvar[k] || {};
-      if (a.finns) fd.append('vagg_' + k + '_finns', a.finns);
-      if (a.cm) fd.append('vagg_' + k + '_cm', String(a.cm));
-      if (a.brannbar) fd.append('vagg_' + k + '_brannbar', a.brannbar);
-    });
+    var _zb = eldZonerSvar.bak || {};
+    if (_zb.finns) fd.append('vagg_bak_finns', _zb.finns);
+    if (_zb.cm) fd.append('vagg_bak_cm', String(_zb.cm));
+    if (_zb.brannbar) fd.append('vagg_bak_brannbar', _zb.brannbar);
+    var _zv = eldZonerSvar.vanster || {};
+    if (_zv.finns) fd.append('vagg_vanster_finns', _zv.finns);
+    if (_zv.cm) fd.append('vagg_vanster_cm', String(_zv.cm));
+    if (_zv.brannbar) fd.append('vagg_vanster_brannbar', _zv.brannbar);
+    var _zh = eldZonerSvar.hoger || {};
+    if (_zh.finns) fd.append('vagg_hoger_finns', _zh.finns);
+    if (_zh.cm) fd.append('vagg_hoger_cm', String(_zh.cm));
+    if (_zh.brannbar) fd.append('vagg_hoger_brannbar', _zh.brannbar);
     if (eldYttervMaterial) fd.append('ytterv_material', eldYttervMaterial);
   }
```

Berorda tester (`test_frontend_kontrakt.py` + `test_placering_zoner_ui_319.py` + `test_placering_zoner_319.py` + `test_rattning_320.py` + `test_dolj_vaggruta_324.py` + `test_frontend_eldstad_behavior.py` + `test_docs_storlek.py`):
```
73 passed, 5 warnings in 240.27s (0:04:00)
```
0 failed, 0 skipped.

## BA — avslut
Status: OK
Nyckelord: granska

STATUS.md 327 overst + Senast uppdaterad 327. Session 322 flyttad till docs/status_arkiv.md (overst). test_docs_storlek:
```
5 passed in 0.11s
```

Commit + push:
```
[main a285c83] fix(session327): bokstavliga fd.append for vaggfalten
 3 files changed, 33 insertions(+), 17 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   75f1efa..a285c83  main -> main
```

spegla_docs.py:
```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

Server stop + status:
```
stoppad
```

granska.py --session 327 --bas 75f1efa:
```
SKREV /Users/max/StartKlart/output/granskning/327.md
```

Fallna kommandon (ur `output/granskning/327.md`):
```
- 2026-10-30T08:49:35Z  exit=1  python3 -m pytest tests/test_frontend_kontrakt.py::test_alle_eldstad_params_i_js -q  (fore rattning)
- 2026-10-30T08:49:55Z  exit=1  lsof -iTCP:8000 -sTCP:LISTEN  (port 8000 fri)
- 2026-10-30T09:08:54Z  exit=1  python3 -m pytest tests/test_frontend_kontrakt.py -q -rs  (fore rattning, visade felet)
- 2026-10-30T09:17:22Z  exit=1  lsof -i :8000  (port 8000 fri)
```

VPS: ej kontrollerad.

## Forslag
1. `scripts/granska.py` kunde markera `lsof -i :<port>` som "forvantad miss" (exit=1 nar porten ar fri) sa att listan Fallna kommandon bara innehaller riktiga problem.
2. `tests/test_frontend_kontrakt.py` kunde kora i pre-commit-hook mot `static/js/eldstad.js` sa att dynamisk `fd.append('x' + k, ...)` upptacks fore push.

HEAD lokalt: `a285c83e3f830299794a3d2f59478c28965dbc7a`
origin/main: `a285c83e3f830299794a3d2f59478c28965dbc7a`
VPS: ej kontrollerad.
