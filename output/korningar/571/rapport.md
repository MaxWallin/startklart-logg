# 571 — Kommunprofiler steg 1: profilformat + loader, pilotkommunerna utan beteendeandring

Specifikation: output/spec/571_kommunprofil_steg1.md (3624 bytes). Ingen deploy, bara main.

## ANV — kartlaggning och baslinje

Status: OK

Nyckelord: baslinje

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/571_kommunprofil_steg1.md
    3624 /Users/max/StartKlart/output/spec/571_kommunprofil_steg1.md

$ bash scripts/k.sh git status
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean

$ bash scripts/k.sh git log --oneline -3
b1035c7 Tester: A/B bort i aa, hjalplinje 501q (566b)
37c9948 Ritningar: vaderstreck ur verklig orientering, A/B bort (566)
bc817fc docs: uppdatera CLAUDE.md och STATUS.md
```

569-rapporten las. Bekraftade fil:rad:
- `startklart/config/__init__.py:40` PILOTKOMMUNER
- `startklart/config/__init__.py:41-42` PILOTKOMMUNER_TEXT
- `startklart/config/__init__.py:44-68` KOMMUNNAMN
- `startklart/rules/kommunkrav.py:773-788` `_KRAV` fore andringen (eldstad for 5 pilotkoder)
- `startklart/mejl/innehall.py:44-124` steg_lista
- `startklart/mejl/innehall.py:127-150` sokanderoll_steg
- `startklart/mejl/upload.py:354-370` etjanst_lank

Baslinjeskript `scripts/kommunprofil_baslinje_571.py` kort och dumpat.

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/tests/fixtures/kommunprofil_baslinje_571.json
  107952 /Users/max/StartKlart/tests/fixtures/kommunprofil_baslinje_571.json

$ bash scripts/k.sh shasum -a 256 /Users/max/StartKlart/tests/fixtures/kommunprofil_baslinje_571.json
1dc2a267740cc358a078bd1c7e5b142690e2c578e7db91d7a0815f2178a17318  /Users/max/StartKlart/tests/fixtures/kommunprofil_baslinje_571.json
```

## ANW — profilformat och loader

Status: OK

Nyckelord: las_profil

Skapat:
- `startklart/data/kommuner/<kod>.json` for 0115, 0117, 0160, 0162, 0188 (kod, namn, pilot=true, eldstad=innehall fran gamla `_KRAV['eldstad'][kod]`, byggr='<kod>.json', _meta).
- `startklart/kommuner/profil.py` med `las_profil(kod)`, `alla_profiler()`, cache, validering (obligatoriska nycklar, kod 4 siffror = filnamn, byggr .json). `ProfilFel` vid trasig fil.
- `startklart/kommuner/__init__.py`.

Andrat:
- `startklart/rules/kommunkrav.py`: `_KRAV['eldstad']` byggs via `_eldstad_ur_profiler()` fran `alla_profiler()`. Rivning/komplementbyggnad oforandrat. Fallback `_BILAGOR_DEFAULT_ELDSTAD` oforandrad. De gamla Python-dicts (_VALLENTUNA_ELDSTAD, _OSTERAKER_ELDSTAD, _TABY_ELDSTAD, _DANDERYD_ELDSTAD, _NORRTALJE_ELDSTAD, _BILAGOR_NORRTALJE_ELDSTAD, _BILAGOR_TABY_ELDSTAD) borttagna (okopplade efter flytt).
- `startklart/config/__init__.py`: PILOTKOMMUNER byggs fran profiler (pilot=true), KOMMUNNAMN genereras fran `_OVRIGA` + profilernas namn. PILOTKOMMUNER_TEXT oforandrad text (dynamisering parkerad).

Rors INTE enligt specifikationen:
- `static/js/kommuner.js:297` oforandrad (ska synkas i steg 2).
- `startklart/mejl/innehall.py` if-kedjor oforandrade (flyttas senare).
- `startklart/data/byggr/`, `data/regler/`, `docs/regler/`, hooken, `.claude/` orort.

```
$ bash scripts/k.sh ls /Users/max/StartKlart/startklart/data/kommuner/
0115.json
0117.json
0160.json
0162.json
0188.json

$ bash scripts/k.sh ls /Users/max/StartKlart/startklart/kommuner/
__init__.py
profil.py
```

## ANX — sparrtest

Status: OK

Nyckelord: identisk

Ny fil `tests/test_kommunprofil_571.py` med fyra testfall:
a) `test_baslinjen_ar_identisk` — jamfor dump mot fixturen (identisk).
b) `test_varje_profil_validerar` — alla fem profiler validerar.
c) `test_trasig_profil_ger_tydligt_fel` — trasig JSON i tmp_path ger `ProfilFel('ogiltig JSON...')`.
d) `test_pilotkommuner_och_text_ordagrant` — PILOTKOMMUNER och PILOTKOMMUNER_TEXT ordagrant.

Baslinjeskriptet kort igen EFTER andringen; diff mot fixturen:

```
$ bash scripts/k.sh python3 /Users/max/StartKlart/scripts/kommunprofil_baslinje_571.py > /tmp/571_slutkoll.json
$ bash scripts/k.sh diff /Users/max/StartKlart/tests/fixtures/kommunprofil_baslinje_571.json /tmp/571_slutkoll.json
DIFF TOM FORTFARANDE
```

## ANY — tester och avslut

Status: OK

Nyckelord: SAMLAT

```
$ bash scripts/k.sh python3 -m pytest tests/test_kommunprofil_571.py tests/test_kommunkrav.py tests/test_etjanst.py tests/test_zip_i_guide_och_mejl.py tests/test_mejl_facit.py tests/test_pilotkommuner_180.py tests/test_rivning_pilot_223.py tests/test_kommunnamn_241.py tests/test_etjanst_lank_x3.py tests/test_fasad_niva.py tests/test_pilotklart.py tests/test_kundguide_j2.py tests/test_observera_ordning.py -q
199 passed, 2 skipped, 1 warning in 11.93s
```

Hela sviten kors INTE enligt specifikationen.

Commit + push:

```
$ bash scripts/k.sh git commit -m "Kommunprofiler steg 1: profilformat + loader, pilotkommunerna flyttade utan beteendeandring (571)"
[main c31fa72] Kommunprofiler steg 1: profilformat + loader, pilotkommunerna flyttade utan beteendeandring (571)
 12 files changed, 4704 insertions(+), 473 deletions(-)

$ bash scripts/k.sh git push origin main
To https://github.com/MaxWallin/StartKlart.git
   b1035c7..c31fa72  main -> main
```

## Forslag

- Steg 2: synka `static/js/kommuner.js:297` PILOTKOMMUNER mot profilernas pilot=true (bygg vid startup eller statisk JSON).
- Steg 2: flytta if-kedjorna i `startklart/mejl/innehall.py::steg_lista` / `sokanderoll_steg` till profil `steg`-struktur.
- Steg 2: dynamisera `PILOTKOMMUNER_TEXT` ur `PILOTKOMMUNER` + `KOMMUNNAMN` sa att tre duplikat (config, test_pilotkommuner_180, test_etjanst) faller till en.

```
HEAD lokalt (main):  c31fa72fa64717a1ca879fa8b07cc964a8ea373f
origin/main EFTER push:  c31fa72fa64717a1ca879fa8b07cc964a8ea373f
```

VPS ej kontrollerad.

SAMLAT: OK
