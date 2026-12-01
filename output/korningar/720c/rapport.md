# Rapport 720c - Hela sviten en gang pa main 422daa2

## BJQ - hela sviten

Status: STOPP (SVIT STOPP utlost av scripts/svit.sh pga failed=6 errors=9)

Specen tillater omkorning seriellt for Playwright 362/473/475/541 och live_server-timeouter. Omkorning kordes INTE — flera av felen ligger utanfor den listan ("Annat fel: redovisa, ingen rattning").

### Fas-resultat

Fas A:

```
6 failed, 4597 passed, 10 skipped, 52 warnings, 9 errors in 1580.13s (0:26:20)
FAS A RESULTAT: passed=4597 failed=6 errors=9 skipped=10
```

Fas B1:

```
74 passed, 22 warnings in 119.88s (0:01:59)
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
```

Fas B2:

```
2 passed in 9.38s
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
```

### Svitens slutrad

```
SVIT RESULTAT: passed=4673 failed=6 errors=9 skipped=10
SVIT STOPP: skipped=10 failed=6 errors=9
```

Forvantat failed=0 errors=0. Fick failed=6 errors=9.

### Errors (9) — alla inom spec-tillaten flaky-kategori (live_server-timeouter)

Alla 9 kommer fran `tests/test_rivning_ui_439.py` modulfixture `live_server`, med `RuntimeError: live_server /health svarade inte inom 30 s` (tests/test_rivning_ui_439.py:57):

```
ERROR at setup of test_utanfor_40_ger_varken_lov_eller_anmalan
ERROR at setup of test_utanfor_60_ger_anmalan_med_pbf
ERROR at setup of test_inom_plan_ger_rivningslov_med_pbl_43
ERROR at setup of test_inom_plan_lovfri_ger_undantag_med_45
ERROR at setup of test_vet_ej_ber_kontakta_kommunen
ERROR at setup of test_area_saknas_rubrik_blir_valj_byggnad_och_tom_brodtext[ja]
ERROR at setup of test_area_saknas_rubrik_blir_valj_byggnad_och_tom_brodtext[nej]
ERROR at setup of test_ingen_handlaggningstid_eller_giltighetstid_i_banner
ERROR at setup of test_ui_och_server_ger_samma_bedomning
```

Dessa ar "live_server-timeouter" per spec och far koras om seriellt — ingen omkorning gjord denna session eftersom FAILED-punkten utanfor listan anda triggar STOPP.

### Failures (6) — utanfor spec-tillaten flaky-kategori

1. `tests/test_admin.py::test_godkann_grupp_fel_antal` (gw1): `assert 503 == 400`. Bakomliggande orsak `psycopg_pool.PoolTimeout: couldn't get a connection after 30.00 sec` mot Neon (3.126.61.52:5432 "No route to host"; IPv6 "Network is unreachable"). Natverksfel mot Neon, inte 362/473/475/541 och inte live_server.
2. `tests/test_rokror_stos150_282.py::test_1_510_style_visar_raden_i_faktaruta_och_doljer_sektionen` (gw3): `playwright._impl._errors.TimeoutError: Page.wait_for_function: Timeout 30000ms exceeded.` (test 282, inte i listan 362/473/475/541).
3. `tests/test_rokror_stos150_282.py::test_3_jotul_f305b_doljer_sektionen_och_visar_faktaruta` (gw3): samma Playwright-timeout (test 282).
4. `tests/test_rokror_stos150_282.py::test_4_i51_utan_registervarde_visar_tomt_falt_och_uppgift_saknas` (gw3): samma Playwright-timeout (test 282).
5. `tests/test_rokror_stos150_282.py::test_5_manuellt_lage_oforandrat` (gw3): samma Playwright-timeout (test 282).
6. `tests/test_rattning_425.py::test_steg_4_aktivt_via_riktigt_flode` (gw2): `playwright._impl._errors.TimeoutError: Page.wait_for_selector: Timeout 15000ms exceeded.` pa `#eld-brand-grid .brand-card:not(.brand-card-annan)` (test 425, inte i listan).

Inga rattningar gjorda. Ingen commit. Ingen deploy.

Nyckelord: SVIT RESULTAT.

## Forslag

- 282-felen (4 st) och 425-felet forekom i senaste sviten ocksa som instabila — overvag att lagga till 282 och 425 i listan over kanda instabila Playwright-tester (eller utreda varfor `ELD_VARUMARKEN`-laddningen inte hinner klart inom 30 s under xdist).
- test_admin.py-felet berodde pa att Neon-poolen inte kunde na servern under korningen (natverksproblem fran denna klient). Kan ha varit tillfalligt; en seriell omkorning av tests/test_admin.py skulle visa om det ar en flaky-kategori eller strukturell.
- Nio live_server-fel i test_rivning_ui_439.py pekar pa att module-scope `live_server`-fixtures konkurrerar om portar/startresurser under xdist; samma monster som i tidigare rapporter. Overvag session-scope eller en seriell markering i filen.

## Slut

HEAD main: `422daa2 Ko 720: produktbladsregeln (DoP dar inget separat DoP-falt, Lidingo monteringsanvisning) + kundguiden en sida for alla 10`

origin/main: `422daa2 Ko 720: produktbladsregeln (DoP dar inget separat DoP-falt, Lidingo monteringsanvisning) + kundguiden en sida for alla 10`

git status:

```
(ren)
```

VPS ej kontrollerad.
