# Session 690 - 689 igen: applicera parkerat_689-patchen, diagnos, svit EN gang

## BGL - diagnos: diagnos

Status: OK

Steg 1 - git status/log:

```
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
---
f75f165 Ko 687: A-matt hogst 6,0 m valideras pa servern
```

Steg 2 - lyssnande python-processer:

```
INGA python
```
Inga kvarstaende servrar pa svitens portar.

Steg 3 - 689-logg forsta fel:

```
/tmp/svit_689.log (115080 bytes)
/Users/max/StartKlart/output/korningar/689/svit.log  (pid=93123 logg=/tmp/svit_689.log)
```
Forsta felkalla: fixturen live_server (scope=module) i tests/test_rivning_ui_439.py startar in-process uvicorn mot startklart.server:app och poll:ar base + '/health' i 30 s. URL-vard: http://127.0.0.1:<slumpport> (observerade portar fran senare FAILEDs: 8766/8767/8792/8793/8795). Vid 30 s kastar fixturen RuntimeError('live_server /health svarade inte inom 30 s'). Loggen fran appens lifespan hinner dock skrivas:
`ERROR    startklart.server:server.py:55 OKORDA MIGRATIONER - kor scripts/migrate.py: 006_doktyp_produktblad.sql`
Det visar att lifespan kor kolla_migrationer() (DB-fraga mot Neon) FORE /health blir svarbar.

Steg 4 - conftest/miljovariabler (inte varden):

```
tests/conftest.py setdefault: STORAGE_BACKEND, ADMIN_ALLOW_LOCAL_BACKEND, PILOTSPARR.
Conftest pop:ar: R2_ACCOUNT_ID, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY, R2_BUCKET, R2_ENDPOINT.
NEON_DATABASE_URL lamnas urorord -> lifespan kor kolla_migrationer mot Neon.
.env sticks ut: NEON_DATABASE_URL, R2_ENDPOINT, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY, R2_BUCKET.
Blockering: autouse fixture _blockera_neon_skrivningar monkeypatchar db.execute och db.transaction (inte db.query).
```
Migrationskontrollen kraver inte lokal DB; den gar via query() mot Neon. Returnerar None om DatabaseUnavailable.

Steg 5 - bedomning: MILJOFEL. Orsak: fixturen live_servers in-process uvicorn startar app med lifespan som gor en psycopg-pool-connect + SELECT mot Neon (med 006 okord). Med pytest-xdist -n 4 kor 4 workers parallellt och 4 live_server-instanser vaknar samtidigt -> de rakar over 30 s-fonstret. Inga kvarstaende servrar pa svitens portar; alla efterfoljande FAILED-navigeringar till 127.0.0.1:87XX (Page.goto 60000 ms) ar samma symptom. Ingen STOPP-rapport om kvarstaende server behovs.

## BGM - applicera och riktat: tester

Status: OK

Steg 1 - git apply --check + git apply:

```
(ingen output - rent apply)
M startklart/routes/eldstad.py
 M tests/test_amatt_grans_687.py
```

Steg 2 - riktade tester (tests/test_amatt_grans_687.py + test_a_matt_562.py + test_fasad_a_matt_590.py + test_genomforing_steg_577.py + test_rattning_411.py + test_skorsten_hojd_559.py + test_planritning_565.py + test_rivning_ui_439.py):

```
86 passed, 13 skipped, 6 warnings, 9 errors in 73.14s (0:01:13)
```
De 9 errors ar alla `RuntimeError: live_server /health svarade inte inom 30 s` fran tests/test_rivning_ui_439.py (samma miljofel). Amatt-testerna (test_amatt_grans_687.py, test_a_matt_562.py, test_fasad_a_matt_590.py, test_rattning_411.py, test_skorsten_hojd_559.py, test_planritning_565.py) ar gorna. test_genomforing_steg_577.py: 13 skipped (kravs localhost:8000 KUNDFLODE=1 + playwright).

## BGN - svit och commit: SAMLAT

Status: STOPP (inte gronk - ingen commit, filerna aterstallda)

Steg 1 - sviten EXAKT EN GANG (bash scripts/svit.sh 690):

```
FAS A RESULTAT: passed=4126 failed=12 errors=9 skipped=375
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4202 failed=12 errors=9 skipped=375
SVIT STOPP: skipped=375 failed=12 errors=9
```

Steg 2 - inte gron -> git checkout filerna, STOPP, de fem forsta felens forsta felrad:

```
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
```

De fem forsta FAILEDs forsta felrad (alla FAILED + ERRORS ar samma miljofel):

```
1. test_startsidan_dator_visar_kodrutan
   E  playwright._impl._errors.TimeoutError: Page.goto: Timeout 60000ms exceeded. (http://127.0.0.1:8766/)
2. test_dator_utan_cookie_pilotruta_har_kodfalt_och_text
   E  playwright._impl._errors.TimeoutError: Page.goto: Timeout 60000ms exceeded. (http://127.0.0.1:8792/)
3. test_filter_tar_bort_materialinventering_nar_ej_i_zip
   E  playwright._impl._errors.TimeoutError: Page.goto: Timeout 60000ms exceeded. (http://127.0.0.1:8793/)
4. test_startsidan_iphone_och_eldstadkort_visar_kodrutan
   E  playwright._impl._errors.TimeoutError: Page.goto: Timeout 60000ms exceeded. (http://127.0.0.1:8766/)
5. test_utan_cookie_korten_syns_och_rutan_overst_dator
   E  playwright._impl._errors.TimeoutError: Page.goto: Timeout 60000ms exceeded. (http://127.0.0.1:8767/)
```
De 9 ERRORS ar alla test_rivning_ui_439.py live_server /health > 30 s. Samma miljofel som i 689.

## Forslag

- Miljofelet ar reproducerbart: live_server-fixturen (tests/test_rivning_ui_439.py och motsvarande fixtures bakom Page.goto 60 s timeouts) startar in-process uvicorn mot startklart.server:app, vars lifespan gor kolla_migrationer() mot Neon FORE /health blir svarbar. Med xdist -n 4 kor 4 uvicorn-lifespans samtidigt -> rakar over 30 s.
- Snabb atgard (kodandring utanfor denna sessions ram): satt NEON_DATABASE_URL='' i conftest.py innan kolla_migrationer importeras, eller lat kolla_migrationer bara koras om PILOTSPARR skulle kravd DB. Alternativt: late lifespan skippa DB-kontroll nar STARTKLART_OUTPUT_DIR ar satt (vilket conftest redan satter) sa testerna aldrig ar beroende av Neon.
- Alternativt (minsta kod): hoj fixturens frist fran 30 s till t.ex. 90 s, och Page.goto-timeouten i conftest fran 60 s - men det doljer bara symtomet.
- Patchen i output/parkerat_689/689_diff.patch ar korrekt: de 6 A-matt-relaterade testfilerna blir alla gorna (86 passed). Enbart miljofelet blockerar commit.

## HEAD

```
HEAD main (lokalt): f75f165 Ko 687: A-matt hogst 6,0 m valideras pa servern
origin/main:        f75f165 Ko 687: A-matt hogst 6,0 m valideras pa servern
git status: nothing to commit, working tree clean
VPS: ej kontrollerad
SAMLAT
```
