# Session 738 - Natt: rotorsak for instabila tester

Gren: natt/2026-12-02 (korda tester) -> main (slut). Ingen kod/test/config andrad.

## BLL - omkorning - Status: OK

### test_ordning_steg3_284.py (3 ganger, SVIT_FILER + svit.sh 738)

Rond 1 (ur output/korningar/738/svit_284_r1.log):

```
=== FAS A START ===
bringing up nodes...
bringing up nodes...

...........                                                              [100%]
11 passed, 1 warning in 95.43s (0:01:35)
FAS A RESULTAT: passed=11 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=11 failed=0 errors=0 skipped=0
```

Rond 2 (ur output/korningar/738/svit_284_r2.log):

```
...........                                                              [100%]
11 passed, 1 warning in 81.69s (0:01:21)
FAS A RESULTAT: passed=11 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=11 failed=0 errors=0 skipped=0
```

Rond 3 (ur output/korningar/738/svit_284_r3.log):

```
...........                                                              [100%]
11 passed, 1 warning in 81.94s (0:01:21)
FAS A RESULTAT: passed=11 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=11 failed=0 errors=0 skipped=0
```

Resultat 284 x 3: passed=11 per rond, failed=0, skipped=0. Total tid 95.43+81.69+81.94 = 259.06 s. Tester per fil: 11 (2 statiska HTML + 2 Playwright[test_i20_syns] + 4 Playwright[test_sektionsordning] + 2 extra + 1 integration via TestClient). Alla passerar seriellt pa denna fil - felet i 734 repas INTE nar filen kors ensam (bekraftar den flaky-diagnos som 734-rapporten namnde).

### test_ag2_pilotrutan.py (3 ganger, SVIT_FILER + svit.sh 738)

Rond 1 (ur output/korningar/738/svit_ag2_r1.log):

```
=== FAS A START ===
bringing up nodes...
bringing up nodes...

......                                                                   [100%]
6 passed in 27.74s
FAS A RESULTAT: passed=6 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=6 failed=0 errors=0 skipped=0
```

Rond 2 (ur output/korningar/738/svit_ag2_r2.log):

```
......                                                                   [100%]
6 passed in 27.87s
FAS A RESULTAT: passed=6 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=6 failed=0 errors=0 skipped=0
```

Rond 3 (ur output/korningar/738/svit_ag2_r3.log):

```
......                                                                   [100%]
6 passed in 28.10s
FAS A RESULTAT: passed=6 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=6 failed=0 errors=0 skipped=0
```

Resultat ag2 x 3: passed=6 per rond, failed=0, skipped=0. Totalt 83.71 s. Tester: 4 statiska HTML/JS + 2 Playwright (test_ag2_kundflode_pilotruta_pa_alla_fyra_steg, test_ag2_montor_pilotruta_oforandrad_och_eld_pilot_dold). Alla passerar seriellt pa denna fil - 729c-felet repas INTE isolerat.

Nyckelord: SVIT RESULTAT.

## BLM - rotorsak och forslag - Status: OK

### Rotorsak test_ordning_steg3_284

Felet i 734 var `test_sektionsordning_steg3_visuellt[viewport1-True]` + `test_f_kundflode_0_samma_beteende_som_a` under xdist -n 4. Bada hangde pa:

- `tests/test_ordning_steg3_284.py:118`: `p.wait_for_function('ELD_VARUMARKEN && ELD_VARUMARKEN.length > 0')` utan egen timeout (default 30000 ms).
- JS: `static/js/eldstad.js:4008` `eldLaddaVarumarken()` anropar `fetch(API + '/api/produkter/eldstad/varumarken')`.
- Rutt: `startklart/routes/produkter.py:127-136` kor en live-SELECT mot Neon (DISTINCT varumarke FROM produkt).

Under xdist -n 4 kor flera workers (gw0, gw3 i 734-loggen) samtidigt och gor samma Neon-SELECT via fas A-servern. Neon-poolen eller kallstart kan slo over 30 s vid tunga workers. Testet anropar `_mock()` som bara ruttar `/api/mejl/status`, INTE `/api/produkter/eldstad/varumarken`. Seriellt (testet ensamt eller -p no:xdist) raknar sig DB-anropet pa <2 s och testerna passerar (11/11 i 734 omkorning och 3/3 i 738).

Rotorsak: samtidiga Playwright-fliker som alla fetchar `/api/produkter/eldstad/varumarken` konkurrerar om samma Neon-pool genom servern utan mock.

### Rotorsak test_ag2_pilotrutan

Felet i 729c var `test_ag2_kundflode_pilotruta_pa_alla_fyra_steg` i fas A. Pilotrutan blev inte synlig innan asserten korde. Flodet:

- `tests/test_ag2_pilotrutan.py:66-77` `_rutta_och_init`: `p.route('**/api/mejl/status', ...)` mockar till kundflode=True, sedan `p.goto(_URL, wait_until='networkidle')` + `p.wait_for_timeout(400)`.
- `static/js/eldstad.js:1-55` `eldKundflodeSidtexter()` kors pa DOMContentLoaded och gor `fetch('/api/mejl/status')` (nu mockad). Vid kundflode=True kors pa rad 37-38: `ePilot.classList.remove('hidden')`.
- `tests/test_ag2_pilotrutan.py:96-108` assertar `r['synlig']` for steg 1-4 utan explicit wait pa `eld-pilot-info.offsetParent !== null`.

Mellan mocksvaret och assertionen finns bara 400 ms (`wait_for_timeout(400)`). `networkidle` + 400 ms borde racka men under xdist-parallellism (flera Playwright-kontextar + servrar som hostar varumarken/kommunkrav DB-queries samtidigt) kan `eldKundflodeSidtexter` promise-kedjan ta >400 ms att sta klar. Nar den missar fonstret ar `eld-pilot-info` fortfarande `hidden` vid steg 1 och `offsetParent === null`.

Rotorsak: 400 ms fast timeout utan synkronisering mot `eld-pilot-info.offsetParent !== null` (eller mot `window._KUNDFLODE === true`). Under last racker inte fonstret.

Nyckelord: rotorsak.

### Forslag (genomfors INTE)

- test_ordning_steg3_284: minsta rattning utan att latta villkor = mocka `/api/produkter/eldstad/varumarken` i `_mock()` (rad 94-97, samma monster som `test_fasad_forhandsvisning_463.py`) sa testet aldrig beror Neon under xdist. Lyft INTE 30 s-timeouten utan skal - det doljer rotorsaken. Filen bor INTE in bland kanda instabila; fixen ar en mock, inte en resignation.
- test_ag2_pilotrutan: minsta rattning = byt `p.wait_for_timeout(400)` (rad 77) mot `p.wait_for_function("document.getElementById('eld-pilot-info') && !document.getElementById('eld-pilot-info').classList.contains('hidden')", timeout=10000)`. Samma for `test_ag2_montor_pilotruta_oforandrad_och_eld_pilot_dold` (rad 117) men vantar pa att `window._KUNDFLODE === false` (redan satt av mocken). Ta INTE bort asserts eller inf skip. Filen bor INTE in bland kanda instabila; fixen ar explicit wait, inte en resignation.
- Ingen `kanda_instabila`-lista finns i dag i `scripts/svit.sh` eller spec. Framgangsvag ar att atgarda bada med mockar/explicit wait i egen session (inte 738, som bara ar analys).

## HEAD lokalt / origin / status

```
HEAD lokalt : 74a04cd8aa1dc7f1bcc159036e65a0c204992f0e
origin/main : 74a04cd8aa1dc7f1bcc159036e65a0c204992f0e
status      : On branch main, Your branch is up to date with 'origin/main'. Untracked: logs/server.pid
branch      : main
```

VPS ej kontrollerad.

## Forslag

- Kor en separat session som (a) mockar `/api/produkter/eldstad/varumarken` i `test_ordning_steg3_284._mock` och (b) ersatter `wait_for_timeout(400)` i `test_ag2_pilotrutan._rutta_och_init` med `wait_for_function` pa `eld-pilot-info`-synlighet. Dessa ar de smalaste rattningarna som tar bort rotorsaken utan att latta nagot villkor eller doja fel.
- Overvag att avvakta xdist-paralellism for Playwright-tyngda filer: kor de tyngsta separat i en tredje fas (likt `test_samtidighet_476`), eller kor dem med `--dist=loadfile` + lagre `-n`, tills mockarna ar pa plats. Hor INTE till 738.
