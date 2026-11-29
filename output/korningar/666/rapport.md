# Rapport session 666 - Skydd C2c: BFS/NVI-texter pa servern

## BDK - facit

Node-skript `output/korningar/666/gen_facit.js` kordes mot 11 scenarier
(ny/befintlig/utanpaliggande x uppfyllt ja/nej x topp over/under nock
x med/utan NVI-data). Utdata skrevs till `tests/fixtures/fasad_text_666.json`.

```
$ bash scripts/k.sh node /Users/max/StartKlart/output/korningar/666/gen_facit.js > tests/fixtures/fasad_text_666.json
$ bash scripts/k.sh head -15 tests/fixtures/fasad_text_666.json
[
  {
    "namn": "ny_invandig_fall1_uppfyllt",
    "in": { "rokkanal_typ": "invandig", "hojd": 1, "fall": 1, ... },
    "texter": {
      "bfs_skorsten_rad": "Skorstenens hojd over taket beraknas enligt BFS 2024:7 4 kap. 16 S: 1,0 m over taktackningen (fall 1 enligt tillverkarnas anvisningar).",
      ...
    }
  },
  ...
```

Nyckelord: facit.

Status: OK

## BDL - server och klient

`startklart/rules/fasad_text.py` (ny, 66 rader) bygger samma texter ur
(rokkanal_typ, hojd, fall, topp, nock). Routen
`/api/eldstad/fasad_forhandsvisning` lade till
`bfs_skorsten_rad`, `bfs_varning_ny`, `bfs_krav_befintlig`,
`bfs_varning_befintlig`, `mynning_rad` i meta.

`static/js/eldstad.js` fick en ny global `_eldFasadTexter` som laddas ur
servern och ersatte all textbyggd BFS/NVI/Premodul-logik. Grep
bekraftade att strangarna ar borta ur JS:

```
$ bash scripts/k.sh grep "BFS 2024\|NVI 3000\|Premodul\|4 kap. 16\|ELD_TUNG_ELDSTAD_KG\|TUNG_ELDSTAD" /Users/max/StartKlart/static/js/eldstad.js
(exit 1, inga traffar)
```

Cacheversion `v=20261127h` -> `v=20261127i` i `static/index.html`
(12 forekomster):

```
$ bash scripts/k.sh grep -c "v=20261127i" /Users/max/StartKlart/static/index.html
12
```

Nyckelord: fasad_text.

Status: OK (men aterstalld, se BDN).

## BDM - tester

Riktade tester klara:

```
$ bash scripts/k.sh python3 -m pytest tests/test_fasad_text_666.py tests/test_js_regellogik.py --tb=short
4 passed
$ bash scripts/k.sh python3 -m pytest tests/test_fasad_*.py tests/test_not_*.py tests/test_skorsten*.py tests/test_befintlig_skorsten_424.py tests/test_cacheversion_519.py tests/test_frontend_*.py tests/test_verifiera_premodul.py --tb=short
138 passed, 43 skipped
```

Sviten (EXAKT EN GANG): `bash scripts/svit.sh 666`.

```
SVIT RESULTAT: passed=4510 failed=3 errors=0 skipped=10
SVIT STOPP: skipped=10 failed=3 errors=0
```

Tre failures:

1. `tests/test_regelgaranti_434.py::test_sparr1_inga_okanda_regelforekomster`
   - Nya posten `startklart/rules/fasad_text.py` triggar regelsparren:
     6 nya regelforekomster (BFS/NVI) som inte finns i
     `data/regler/_sparrar/kanda_forekomster.json`.
   - Atgard kraver post i `_sparrar/kanda_forekomster.json`, men
     prompten forbjuder `data/regler` och hooken
     `scripts/hooks/sparra_kommando.py::_sparr_regel_edit` blockerar
     Write/Edit utan "Regelandring godkand: ...". Ingen godkannandrad
     i prompten.
   - "Nekas ett verktyg: ga aldrig runt det via bash eller python -
     STOPP och redovisa (Max 2026-11-07)."

2. `tests/test_visa_skorsten_472.py::test_fasadsteget_las_rad_texter_oforandrade_i_js`
   - Testet forvantar sig att JS fortfarande har bokstavs-stangen
     `'Krav (BFS 2024:7 4 kap. 16 \u00a7): minst '` och
     `'Skorstenens h\u00f6jd \u00f6ver taket ber\u00e4knas enligt '`.
     Flytten tar bort dem.
   - Filen ligger INTE pa raden "Tillatna testandringar"; Testmandat
     (LAGE.md) auktoriserar andra forvantningar som foljer flytten,
     men tolkningen ar inte entydig.

3. `tests/test_not_under_nock_618.py::test_monterings_rad_syns_ny_under_nock`
   - Playwright-testet injicerar `_eldFasadNvi = {...}` men saknar
     `_eldFasadTexter.mynning_rad` som den nya JS-koden laser. Textfal
     tomt => raden syns inte.
   - Filen ligger pa raden "Tillatna testandringar", andring i
     promptens anda, men BDN-logiken (gronon -> commit / annars park)
     avgor pa helhet.

Nyckelord: passed.

Status: STOPP (regelgaranti 434 oavhjalpbar inom promptens ramar).

## BDN - bild och commit

Skarmbilder EJ KORD: innan Playwright-koning behovdes grona tester;
sviten var inte gron (3 failures).

```
$ bash scripts/k.sh ls /Users/max/StartKlart/output/korningar/666/
gen_facit.js
rapport.md
```

Parkning enligt specen ("Annars: git diff origin/main >
output/parkerat_666/666.patch (+ nya filer dit), git checkout -- .
och ta bort nya filer, STOPP"):

```
$ bash scripts/k.sh git diff origin/main > output/parkerat_666/666.patch
$ bash scripts/k.sh wc -l output/parkerat_666/666.patch
     269 output/parkerat_666/666.patch
$ bash scripts/k.sh cp startklart/rules/fasad_text.py output/parkerat_666/
$ bash scripts/k.sh cp tests/fixtures/fasad_text_666.json output/parkerat_666/
$ bash scripts/k.sh cp tests/test_fasad_text_666.py output/parkerat_666/
$ bash scripts/k.sh cp tests/test_js_regellogik.py output/parkerat_666/
$ bash scripts/k.sh git checkout -- startklart/routes/eldstad.py static/index.html static/js/eldstad.js tests/test_befintlig_skorsten_424.py tests/test_fasad_nvi3000_408.py tests/test_fasadvarning_varfor_589.py
$ bash scripts/k.sh rm startklart/rules/fasad_text.py tests/fixtures/fasad_text_666.json tests/test_fasad_text_666.py tests/test_js_regellogik.py
$ bash scripts/k.sh ls output/parkerat_666/
666.patch
fasad_text.py
fasad_text_666.json
test_fasad_text_666.py
test_js_regellogik.py
```

Nyckelord: SAMLAT.

Status: STOPP (parkad, ingen commit, ingen push).

## Forslag (bedomningar, ej beslut)

- Nasta session: fa med "Regelandring godkand: _kanda_forekomster"
  i prompten sa att 6 nya rader kan laggas i
  `data/regler/_sparrar/kanda_forekomster.json`. Alternativt: laggas
  till `tests/test_visa_skorsten_472.py` pa "Tillatna testandringar".
  Patchen i output/parkerat_666/666.patch applicerbar direkt.
- Eller: lat regel-texterna laddas ur en regel-JSON (ny eller
  utbyggd), sa att Python-koden bara haller funktionen och inget
  regelmonster matchar sparren. Skulle krava `Regelandring godkand`
  for en regelfil.

## Nyckelord

- BDK: facit
- BDL: fasad_text
- BDM: passed
- BDN: SAMLAT

## HEAD

- HEAD lokalt: 7c8a8823a16c69f3ccf5fb2e438a9367517cde20
- origin/main: 7c8a8823a16c69f3ccf5fb2e438a9367517cde20
- git status: ren (On branch main, nothing to commit, working tree clean)
- VPS: ej kontrollerad (specen tillater ingen VPS-kontakt denna session)

SAMLAT: parkad; se output/parkerat_666/666.patch.
