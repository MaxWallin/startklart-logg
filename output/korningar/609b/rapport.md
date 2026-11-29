Avslutsrapport 609b - Regelgaranti: NVI 3000-texten blir kand forekomst
Gren main. Ingen deploy.

## ATT - Regelgarantin

Status: OK

Diff av `data/regler/_sparrar/kanda_forekomster.json`:

```
diff --git a/data/regler/_sparrar/kanda_forekomster.json b/data/regler/_sparrar/kanda_forekomster.json
index 8888c88..0034874 100644
--- a/data/regler/_sparrar/kanda_forekomster.json
+++ b/data/regler/_sparrar/kanda_forekomster.json
@@ -16,7 +16,7 @@
     "EN 1xxx",
     "GDPR"
   ],
-  "antal": 83,
+  "antal": 85,
   "traffar": [
     {
       "fil": "startklart/actions/__init__.py",
@@ -174,6 +174,18 @@
       "rad": 156,
       "citat_norm": "'(krav >= 4.5 m enligt pbl 9 kap 4a).' % avstand_vag)"
     },
+    {
+      "fil": "startklart/routes/eldstad.py",
+      "monster": "NVI",
+      "rad": 1181,
+      "citat_norm": "'ritningen f\\u00f6ljer branschstandarden nvi 3000 och '"
+    },
+    {
+      "fil": "startklart/routes/eldstad.py",
+      "monster": "NVI",
+      "rad": 1474,
+      "citat_norm": "'ritningen f\\u00f6ljer branschstandarden nvi 3000 och '"
+    },
     {
       "fil": "startklart/rules/dop_val.py",
       "monster": "EN 1xxx",
```

Falt, normalisering och sortering foljer befintliga poster: fil/monster/rad/citat_norm, normalisering `re.sub('\s+',' ').strip().lower()`, insatta efter `routes/attefall.py` fore `rules/dop_val.py`. Kalla for andringen: 'Max beslut 2026-11-18 NVI 3000, regelandring godkand 2026-11-23'. Nyckelord: kanda_forekomster.

Testkorning `tests/test_regelgaranti_434.py`:

```
tests/test_regelgaranti_434.py::test_sparr1_inga_okanda_regelforekomster PASSED [ 10%]
tests/test_regelgaranti_434.py::test_sparr1_listan_har_rimlig_storlek PASSED [ 20%]
tests/test_regelgaranti_434.py::test_sparr2_schema_validering[kontrollplan_eldstad] PASSED [ 30%]
tests/test_regelgaranti_434.py::test_sparr2_schema_validering[skorstenshojd_nvi3000] PASSED [ 40%]
tests/test_regelgaranti_434.py::test_sparr2_schema_validering[skorsten_genomforing] PASSED [ 50%]
tests/test_regelgaranti_434.py::test_sparr2_kontrollerad_av_per_regel PASSED [ 60%]
tests/test_regelgaranti_434.py::test_sparr2_saknas_kalla_dokument_ger_fel PASSED [ 70%]
tests/test_regelgaranti_434.py::test_sparr2_saknas_kontrollerad_av_ger_fel PASSED [ 80%]
tests/test_regelgaranti_434.py::test_sparr2_dokument_utanfor_docs_regler_ger_fel PASSED [ 90%]
tests/test_regelgaranti_434.py::test_sparr3_ingen_utkast_i_kundhandling_utan_undantag PASSED [100%]

============================== 10 passed in 0.81s ==============================
```

Inget annat regelgaranti-test finns (`ls tests/ | grep regelgaranti` -> endast `test_regelgaranti_434.py`).

## ATU - Avslut

Status: OK

Commit + push:

```
[main c9f9202] Regelgaranti: NVI 3000-text kand forekomst (609b)
 1 file changed, 13 insertions(+), 1 deletion(-)
To https://github.com/MaxWallin/StartKlart.git
   074f5ce..c9f9202  main -> main
```

granska.py:

```
SKREV /Users/max/StartKlart/output/granskning/609b.md
```

## Forslag

- Det finns i dag inget regelgaranti-test utanfor `test_regelgaranti_434.py`. Promptens glob `tests/test_regelgaranti*.py` trader i kraft forst nar fler filer tillkommer; ingen atgard nu.
- `rules/nvi3000.py` sitter alfabetiskt fel bland `generators/*`-poster i `kanda_forekomster.json`. Inte denna sessions scope, men om sorteringen stramas upp bor den flyttas.

## Referenser

- HEAD main: `c9f920207ae8f69c61bb986bd547da1ee88c5c28`
- origin/main: `c9f920207ae8f69c61bb986bd547da1ee88c5c28`
- git branch --show-current: `main`
- git status: rent (inga utestaende andringar)
- VPS ej kontrollerad.

SAMLAT: OK
