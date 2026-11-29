# 567f — AVSLUTSRAPPORT

## ANH — orsak 475 — Status: OK

Fallet: (a). Testets namn forutsatte det borttagna hojdreglaget/dolda faltet.
Testet (dator) kontrollerar i forsta hand reglagets intervall; dator-fallet
har dessutom en avslutande assertion om att NVI-raden i steg 4 innehaller
'takt\u00e4ckningen'. Reglaget och det dolda faltet ar redan nollade pa
klienten (559), sa de forsta tva assertions blev doda. Den avslutande
assertion var meningsfull men foll pa tajming: `fasad_forhandsvisning`
svarar ~4,8 s medan testet vantar 3 s.

Server-sida ratt: `_eldFasadNvi` sattes korrekt och `_eldFasadUppdateraRadtexter`
skriver 'Skorstenens h\u00f6jd \u00f6ver taket ber\u00e4knas enligt
branschstandard: 1,2 m \u00f6ver takt\u00e4ckningen (fall 2).' sa fort svaret
kommer. Ingen regression i `static/js/eldstad.js`.

Atgard: testet dopt om till `test_playwright_nvi_rad_fylls_med_taktackningen_dator`,
doda reglage-asserts borttagna, lagt in `wait_for_function` som vantar till
`fasad_forhandsvisning`-svaret har `meta.nvi_fall` innan `_laes_reglagetillstand`
las. iPhone-testet rors inte (passerar redan).

Andrade testrader (tests/test_skorsten_nock_475.py):
- rad 220: `def test_playwright_dolt_falt_haller_sig_inom_reglagets_intervall_dator():` -> `def test_playwright_nvi_rad_fylls_med_taktackningen_dator():`
- efter `_kor_till_fasadsteget(...)`: insatt `p.wait_for_function(...)` (60s) plus `p.wait_for_timeout(300)` fore `_laes_reglagetillstand`
- raderat kommentar + `dolt`/`reg`-assertioner (rad 232-241 i gamla filen)

Manuell kontroll via Playwright (bada KUNDFLODE), `output/korningar/567f/steg4.png`
(KUNDFLODE=1, extra wait 10 s):

```
state= {'dolt_text': None, 'reglage': None,
 'rad_text': 'Skorstenens h\u00f6jd \u00f6ver taket ber\u00e4knas enligt branschstandard: 1,2 m \u00f6ver takt\u00e4ckningen (fall 2).',
 'rad_hidden': False, 'aktivt_steg': 'eldp4f', 'fv_responses': 2,
 'fv_times': [{'t_ms': 4800, ...}, {'t_ms': 4776, ...}],
 'senaste_meta_nvi_fall': 2, 'senaste_meta_hojd': 1.2,
 '_eldFasadNvi': {'fall': 2, 'hojd': 1.2, 'uppfyllt': True}}
```

KUNDFLODE=0 (ingen fasad_forhandsvisning triggas pa denna vag; steg visas pa annan form):

```
state= {'dolt_text': None, 'reglage': None,
 'rad_text': 'Ber\u00e4knas n\u00e4r eldstaden \u00e4r placerad.',
 'rad_hidden': True, 'aktivt_steg': 'eldp4', 'fv_responses': 0, ...}
```

Skarmbild: /Users/max/StartKlart/output/korningar/567f/steg4.png. Fasadsteget
(eldp4f, kundflode) visar FASADRITNING, JUSTERA TAK (takform-kort),
JUSTERA SKORSTEN med raderna "V\u00e4ggh\u00f6jd 2,7 m (standard)", "Taklutning 27\u00b0
(standard)", "Nockh\u00f6jd 6,8 m (ber\u00e4knad)", "Skorstenens bredd 0,25 m
(standardm\u00e5tt)" och lagst "Skorstenens h\u00f6jd \u00f6ver taket ber\u00e4knas enligt
branschstandard: 1,2 m \u00f6ver takt\u00e4ckningen (fall 2). Avst\u00e5nd cc
skorsten-nock 2,94 m." Tva fasadritningsbilder i fv-kolumnen.

Isolerad korning efter andring:
```
tests/test_skorsten_nock_475.py::test_lahall_invandig_nara_vagg_ger_negativ_over_nock PASSED [ 33%]
tests/test_skorsten_nock_475.py::test_playwright_nvi_rad_fylls_med_taktackningen_dator PASSED [ 66%]
tests/test_skorsten_nock_475.py::test_playwright_dolt_falt_haller_sig_inom_reglagets_intervall_iphone PASSED [100%]
============================== 3 passed in 58.74s ==============================
```

## ANI — 463 — Status: OK

Korde `tests/test_fasad_forhandsvisning_463.py` tre ganger isolerat. Testet
rorts ej. 4/4 PASSED var gang.

Run 1:
```
tests/test_fasad_forhandsvisning_463.py::test_inget_anrop_med_taklutning_0_vid_oppet_steg PASSED [ 25%]
tests/test_fasad_forhandsvisning_463.py::test_bild_laddas_inom_5s_och_nockhojd_har_siffra PASSED [ 50%]
tests/test_fasad_forhandsvisning_463.py::test_400_svar_doljer_img_och_visar_errbox PASSED [ 75%]
tests/test_fasad_forhandsvisning_463.py::test_nytt_varde_triggar_ny_begaran PASSED [100%]
============================== 4 passed in 58.67s ==============================
```

Run 2:
```
============================== 4 passed in 58.83s ==============================
```

Run 3:
```
============================== 4 passed in 58.94s ==============================
```

I stor korning (nedan) foll 463 inte. Den foll inte heller nar 475 rattats
(forsta forsoket med timeout=20 s gav 1 failed pa 475, inte 463). Efter
timeout-okning till 60 s pa 475: 272 passed i grupp 1 (som inkluderar 463),
inga belastningsfel.

## ANJ — tester, avslut — Status: OK

Tva separata pytest-korningar efter andringen:

Grupp 1 — `tests/test_skorsten*.py tests/test_fasad*.py` (inkluderar test_skorsten_nock_475.py och test_fasad_forhandsvisning_463.py):
```
================= 272 passed, 6 warnings in 771.99s (0:12:51) ==================
```

Grupp 2 — `tests/test_hojdreglage_449.py tests/test_e2e_prod_194.py`:
```
tests/test_hojdreglage_449.py ...                                        [ 50%]
tests/test_e2e_prod_194.py ...                                           [100%]
============================== 6 passed in 16.60s ==============================
```

0 failed i bada korningarna. Inga nya skip. 463 foll inte. HELA SVITEN KORS INTE.

Playwright-slutrad: ingen separat Playwright-svit kordes (inget `tests/test_e2e_*.py`
krav i spec). De Playwright-styrda testerna ingar i grupp 1 (via @_SKIP) och
grupp 2 (194).

Commit + push:
```
[main 573dfe9] NVI-rad i fasadsteget / test 475 (567f)
 1 file changed, 6 insertions(+), 11 deletions(-)
```
```
To https://github.com/MaxWallin/StartKlart.git
   52bcc43..573dfe9  main -> main
```

## Forslag

- Namnet pa iPhone-testet `test_playwright_dolt_falt_haller_sig_inom_reglagets_intervall_iphone`
  ar nu missvisande (reglaget finns inte langre) och testet ar en tautologi
  (bade `dolt` och `reg` ar `None`, sa inga assertions utloses). Overvag att
  antingen dopa om det och lagga till samma rad_text-check som dator-testet
  far, eller ta bort det helt.
- Modulens docstring (rad 2-4) refererar fortfarande till reglaget. Kan
  skrivas om till att beskriva NVI-raden + enhetstestet for fall 2.

## Sist

HEAD lokalt (main): 573dfe94fb48f4e254af2cfedf89e9a4dd9f7af8
origin/main EFTER push: 573dfe94fb48f4e254af2cfedf89e9a4dd9f7af8
VPS ej kontrollerad

SAMLAT: OK
