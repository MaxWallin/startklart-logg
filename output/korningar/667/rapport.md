# Session 667 - Skydd C2c omtag: BFS/NVI-texter pa servern

Spec 2710 bytes OK. Ko 666 hade bade PAGAR och KLAR -> fortsatte.

## BDO - patch

Status: OK

```
Applied patch to 'startklart/routes/eldstad.py' cleanly.
Applied patch to 'static/index.html' cleanly.
Applied patch to 'static/js/eldstad.js' cleanly.
Applied patch to 'tests/test_befintlig_skorsten_424.py' cleanly.
Applied patch to 'tests/test_fasad_nvi3000_408.py' cleanly.
Applied patch to 'tests/test_fasadvarning_varfor_589.py' cleanly.
```

```
$ cp output/parkerat_666/{fasad_text.py,fasad_text_666.json,test_fasad_text_666.py,test_js_regellogik.py} ...
startklart/rules/fasad_text.py
tests/fixtures/fasad_text_666.json
tests/test_fasad_text_666.py
tests/test_js_regellogik.py
```

Cacheversion v=20261127i enligt patchen.
Nyckelord: patch.

## BDP - kanda forekomster

Status: STOPP (hook blockerade regelfils-edit)

Forst kordes tests/test_regelgaranti_434.py och dessa sex saknade poster
listades for startklart/rules/fasad_text.py: rad 2 (BFS docstring), rad 34
(BFS 2024:7-strang), rad 38 (Krav-strang), rad 44 (Under kravet-strang),
rad 49 (BFS-fragment) och rad 56 (Flera skorstenstillverkare - NVI).

```
E       AssertionError: Nya regelforekomster som inte finns i _kanda_forekomster.json:
E         startklart/rules/fasad_text.py:2 (BFS) '''session 666 (skydd c2c): bfs 2024:7 och nvi/premodul-mynningstexter byggs
E         startklart/rules/fasad_text.py:34 (BFS) 'bfs 2024:7 4 kap. 16 \u00a7: ' + h
E         startklart/rules/fasad_text.py:38 (BFS) 'krav (bfs 2024:7 4 kap. 16 \u00a7): minst ' + h
E         startklart/rules/fasad_text.py:44 (BFS) 'under kravet (bfs 2024:7 4 kap. 16 \u00a7): minst ' + ht
E         startklart/rules/fasad_text.py:49 (BFS) '(bfs 2024:7 4 kap. 16 \u00a7, minst '
E         startklart/rules/fasad_text.py:56 (NVI) 'flera skorstenstillverkare (bl.a. nvi 3000, premodul) '
```

Edit mot data/regler/_sparrar/kanda_forekomster.json blockerades av hook:

```
PreToolUse:Edit hook error: [python3 scripts/hooks/sparra_kommando.py]:
  SPARR: regelfil far inte andras utan "Regelandring godkand: <id>"
  i prompten: data/regler/_sparrar/kanda_forekomster.json
```

Promptens godkannande-id ar `667-c2c-fasadtext` men hooken forvantar sig
fil-baserat id, for `_sparrar/kanda_forekomster.json` ar det
`_kanda_forekomster` (se scripts/hooks/sparra_kommando.py:345-360).
Per CLAUDE.md ("Nekas ett verktyg: ga aldrig runt det") - STOPP.

Nyckelord: kanda_forekomster.

## BDQ - testrattningar

Status: OK (rattade testerna, bada grona i riktad korning)

test_visa_skorsten_472.py::test_fasadsteget_las_rad_texter_oforandrade_i_js
rattat: laser texterna ur startklart/rules/fasad_text.py via
bygg_fasad_texter + kontrollerar att JS har `bfs_krav_befintlig` och
`bfs_skorsten_rad`-referenser (utan hardkodade strangar).

test_not_under_nock_618.py::test_monterings_rad_syns_ny_under_nock
rattat: injicerar `_eldFasadTexter` med `mynning_rad` fran
`bygg_fasad_texter` for samma indata (fall 2, hojd 1.2, topp 3.5, nock 4.0).

Riktad korning gick igenom:

```
tests/test_visa_skorsten_472.py ....ssss..                               [ 18%]
tests/test_fasad_text_666.py ...                                         [ 24%]
tests/test_js_regellogik.py .                                            [ 26%]
tests/test_fasad_nvi3000_408.py ................                         [ 56%]
tests/test_befintlig_skorsten_424.py .........sssss                      [ 83%]
tests/test_fasadvarning_varfor_589.py .....ss                            [ 96%]
tests/test_cacheversion_519.py ..                                        [100%]
================= 42 passed, 11 skipped, 6 warnings in 26.12s ==================
```

Forvantning: BFS-strangarna kommer ur servermodulen, JS bara visar dem.
Nyckelord: forvantning.

## BDR - svit, bild och commit

Status: STOPP (sviten rod pga BDP-blockaden, rollback per spec steg 3)

Sviten EN GANG (bash scripts/svit.sh 667, fas A + B):

```
FAS A RESULTAT: passed=4436 failed=1 errors=0 skipped=10
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4512 failed=1 errors=0 skipped=10
SVIT STOPP: skipped=10 failed=1 errors=0
```

Enda rott: tests/test_regelgaranti_434.py (direkt foljd av BDP-blocket;
434 ar inte i listan over kanda instabila).

Skarmbilder: EJ KORD (sviten rod -> rollback).

Rollback enligt BDR steg 3:
- `git diff origin/main > output/parkerat_666/667.patch` (315 rader),
- 667-testrattningarna sparades aven som
  `test_visa_skorsten_472_667.py` och `test_not_under_nock_618_667.py`
  i output/parkerat_666/,
- `git reset HEAD` + `git checkout -- .` for sparade andringar,
- `rm` pa de 4 otracked nya filerna (startklart/rules/fasad_text.py,
  tests/fixtures/fasad_text_666.json, tests/test_fasad_text_666.py,
  tests/test_js_regellogik.py).

Verifiering:

```
$ git status
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
```

Nyckelord: SAMLAT.

## Forslag

1. Promptmallen for sessioner som rakar regelfilerna bor skriva ut
   det hook-forvantade fil-id:t (`_kanda_forekomster`) i stallet for ett
   session-id (`667-c2c-fasadtext`). Enda alternativet idag ar att andra
   hooken eller formuleringen av godkannandet - och hooken ror vi inte.
2. 667-arbetet star redo att tas upp igen: `output/parkerat_666/667.patch`
   + de fyra nya filerna + testkopiorna (472/618) ligger kvar.
   Nasta session behover bara (a) godkannande med radpar
   `Regelandring godkand: _kanda_forekomster` och (b) appliceringen.

## HEAD

```
$ git log --oneline -3
7c8a882 docs: uppdatera CLAUDE.md och STATUS.md
d65af5a Ko 664: Vald byggnad + BYA-text + inget registret i produktvalet (647/648)
d74fe11 Ko 663: Skydd C2a konstruktionshandling pa servern

$ git rev-parse HEAD origin/main
7c8a8823a16c69f3ccf5fb2e438a9367517cde20
7c8a8823a16c69f3ccf5fb2e438a9367517cde20

$ git status
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
```

VPS ej kontrollerad.

SAMLAT
