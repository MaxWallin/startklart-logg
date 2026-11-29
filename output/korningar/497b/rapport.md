# Avslutsrapport session 497b (2026-11-11) — Regelnamn ur kallan

Spec: `output/spec/497b_regelnamn_ur_kalla.md` (2524 B). Dagsession pa main, ingen deploy, inga mejl, inget mot produktionen.

HEAD vid start lokalt = origin/main = `ce2143b4aec242000a9e25eeb339c9b44626fe25`.

## YZ — rattning (test_regelgaranti_434)

Status: OK

`git switch main` + `git pull --ff-only`:

```
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
ce2143b4aec242000a9e25eeb339c9b44626fe25
```

Felet fore rattning (`python3 -m pytest tests/test_regelgaranti_434.py -x`):

```
FAILED tests/test_regelgaranti_434.py::test_sparr1_inga_okanda_regelforekomster
E       AssertionError: Nya regelforekomster som inte finns i _kanda_forekomster.json:
E         startklart/generators/fasadritning.py:360 (NVI) r_wrap = r_wrap.replace('nvi 3000', 'nvi' + ph + '3000')
E         startklart/generators/fasadritning.py:707 (NVI) + ' m. till\u00e5tet enligt branschstandard (nvi 3000, fall '
```

Hur den befintliga raden 'Krav enligt NVI 3000 (fall N)' far sitt namn: `startklart/generators/fasadritning.py:_bygg_befintlig_rader` (nu rad 714) skriver strangen 'Krav enligt NVI 3000 (fall %d)' direkt (den finns i `data/regler/_sparrar/kanda_forekomster.json` vid rader 646+665 fran basskannen). `_bygg_not1_text` lasser trosklarna via `startklart/rules/nvi3000.py:_parametrar()` som returnerar `_regel()['parametrar']` ur `data/regler/skorstenshojd_nvi3000.json`. Regelns namn finns dar i `kalla.utgivare` = 'NVI Industrier AB (NVI 3000)'. Ny publik hjalpare `startklart/rules/nvi3000.py:kortnamn()` returnerar namnet mellan sista `(`/`)` i utgivare → 'NVI 3000'. `kortnamn()` innehaller ingen bokstavsliteral 'NVI' och triggar inte `\bNVI\b`-regex.

Grep efter ovriga hardkodade regelnamn/trosklar i `git diff 888befc..HEAD -- startklart/` med monster `'2,3'|'1,0'|'0,4'|'25'|fall [123]` + `2\.3|2,3|1\.0|0\.4|== 25|==25`:

```
(regelvarden)  — inga tillkomna hardkodade trosklar
(1.0 forekomster)  —
+        x_topp = x_hr + 1.0
+        x_diff = x_hr + 1.0
-    _matt_v_right(ax, x_hr + 1.0, nock_m, sk_topp_m,
```

Alla 1.0-forekomster ar koordinatoffset i ritningens matt-layout (meter i axel-koordinater), inte regeltrosklar. `_bygg_not1_text` hamtar `nock_grans` (2.3), `lutning_grans` (25) och `min_over_taktackning_m` ur `_parametrar()`. `info['fall']` tas ur `_nvi.krav()`. Inget nytt att flytta till kallan.

Andring i `startklart/generators/fasadritning.py`:

```
@@ _wrap_rader ... @@
+    from startklart.rules import nvi3000 as _nvi
     ph = '\ue000'
+    namn = _nvi.kortnamn()
+    namn_nb = namn.replace(' ', ph)
     out = []
     for r in rader:
         r_wrap = re.sub(r'(\d+(?:[.,]\d+)?) m\b', r'\1' + ph + 'm', r)
-        r_wrap = r_wrap.replace('NVI 3000', 'NVI' + ph + '3000')
+        r_wrap = r_wrap.replace(namn, namn_nb)

@@ _bygg_not1_text ... @@
     p = _nvi._parametrar()
+    namn = _nvi.kortnamn()
     ...
     return ('Not 1: Skorstenen under nock ' + _fmt(under)
-            + ' m. Till\u00e5tet enligt branschstandard (NVI 3000, fall '
+            + ' m. Till\u00e5tet enligt branschstandard (' + namn + ', fall '
```

Andring i `startklart/rules/nvi3000.py`:

```
+def kortnamn():
+    utg = _regel()['kalla']['utgivare']
+    s = utg.rfind('(')
+    e = utg.rfind(')')
+    if s != -1 and e > s:
+        return utg[s + 1:e]
+    return utg
```

Tester efter rattning (`python3 -m pytest tests/test_regelgaranti_434.py tests/test_sparr3_utkast_434.py tests/test_sparr_saknad_m2m3.py tests/test_not_under_nock_496.py tests/test_cc_samma_ui_pdf_496.py tests/test_docs_storlek.py` + `tests/test_not_layout_496b.py` separat):

```
tests/test_regelgaranti_434.py ..........                                [ 30%]
tests/test_sparr3_utkast_434.py .....                                    [ 45%]
tests/test_sparr_saknad_m2m3.py ......                                   [ 63%]
tests/test_not_under_nock_496.py .....                                   [ 78%]
tests/test_cc_samma_ui_pdf_496.py ..                                     [ 84%]
tests/test_docs_storlek.py .....                                         [100%]
======================= 33 passed, 6 warnings in 10.74s ========================
```

```
tests/test_not_layout_496b.py ........                                   [100%]
======================== 8 passed, 5 warnings in 9.36s =========================
```

Jamforelse PDF-text for fall 2 (Lahall 12:9, 27°) och fall 3 (samma, 20°) fore/efter (`pymupdf.get_text()`):

```
diff output/korningar/497b/fall2_fore.txt output/korningar/497b/fall2_efter.txt  (exit 0)
diff output/korningar/497b/fall3_fore.txt output/korningar/497b/fall3_efter.txt  (exit 0)
```

Identisk PDF-text.

Nyckelord: test_regelgaranti_434.

## ZA — avslut

Status: OK

STATUS.md: ny rubrik '## Session 497b (2026-11-11) — Regelnamn ur kallan (regelgaranti)' overst, `Senast uppdaterad: 2026-11-11 (session 497b)`, 495 flyttad till `docs/status_arkiv.md` overst.

`wc -c STATUS.md`:

```
   14863 STATUS.md
```

`test_docs_storlek`:

```
tests/test_docs_storlek.py .....                                         [100%]
5 passed in 0.13s
```

Commit + push main:

```
[main 1005343] regelnamn ur kallan (session 497b)
 4 files changed, 30 insertions(+), 10 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   ce2143b..1005343  main -> main
```

`python3 scripts/spegla_docs.py`:

```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

`bash scripts/server.sh status`:

```
stoppad
```

`python3 scripts/granska.py --session 497b --bas ce2143b4aec242000a9e25eeb339c9b44626fe25`:

```
SKREV /Users/max/StartKlart/output/granskning/497b.md
```

Granskningsanteckning: FALLNA-posterna i `output/granskning/497b.md` ar tre korningar av `pytest tests/test_regelgaranti_434.py` under reproduktionen (den rode baslinjen som sessionen skulle ratta); testet ar grons efter rattning (10 passed). Granskningen listar ocksa PYTEST-slutrader fran tidigare svitkorningar (session 497) innan denna session startade — de ligger kvar i `logs/k.log`.

VPS: ej kontrollerad.

Nyckelord: granska.

## Forslag

- Enbart refaktor i den har sessionen; deploy 498 kan tas separat efter Max besked (ingen beteendeforandring, PDF-text identisk fore/efter).

## HEAD

- HEAD lokalt: `1005343dfb1b636832b7a3305b78131edece62a2`
- origin/main: `1005343dfb1b636832b7a3305b78131edece62a2`
- VPS: ej kontrollerad
