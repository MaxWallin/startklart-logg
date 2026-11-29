# Session 481 — Deploy 459-480 (STOPP i WG)

## WG — förkontroll

**Status: STOPP** (svit failed > 0 även vid omkörning)

### git switch main + pull
```
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
HEAD: 25bad2c00176ca4f7567ed1ca565bd6934e6b6ee
origin/main: 25bad2c00176ca4f7567ed1ca565bd6934e6b6ee
```

### KLAR-kontroll output/ko/
```
KLAR KOR PAGAR fortsatt.md prompt.md  [459]
KLAR KOR PAGAR fortsatt.md prompt.md  [461]
KLAR KOR PAGAR fortsatt.md prompt.md  [462]
KLAR KOR PAGAR fortsatt.md prompt.md  [463]
KLAR KOR PAGAR fortsatt.md prompt.md  [465]
KLAR KOR PAGAR fortsatt.md prompt.md  [466]
KLAR KOR PAGAR fortsatt.md prompt.md  [469]
KLAR KOR PAGAR fortsatt.md prompt.md  [470]
KLAR KOR PAGAR fortsatt.md prompt.md  [472]
KLAR KOR PAGAR fortsatt.md prompt.md  [473]
AVBRUTEN KOR PAGAR fortsatt.md prompt.md  [475]  (commit 79548a3 finns)
KLAR KOR PAGAR fortsatt.md prompt.md  [476]
KLAR KOR PAGAR fortsatt.md prompt.md  [477]
KLAR KOR PAGAR fortsatt.md prompt.md  [479]
KLAR KOR PAGAR fortsatt.md prompt.md  [480]
```
OK per spec (475 AVBRUTEN godtas, 79548a3 bekräftad i git log).

### beslutslogg 'granskad'-rader
OK — 459, 461, 462, 463, 466, 469, 470, 472, 473, 475, 476, 477, 479, 480 alla med 'granskad, godkänd'.

### git log bd66412..HEAD
```
25bad2c 480: innervagg i steg 3 klipps mot inre polygonen pa klient och i planritningens generator
240dd21 docs: utredning skydd mot kopiering (session 479)
3d8de89 477: tradsaker TokenManager med lock + TLS-token, lazy-init las i db/storage
94c7e56 476: generators-routar kors i tradpool sa servern inte blockerar /health under generering
79548a3 475: dolt faltet speglas inte nar skorsten_over_nock_m ar utanfor [0,3; 3,0] (KUNDFLODE=1)
99e0465 473: ren skorstenssektion efter registerval i kundflodet (KUNDFLODE=1)
a6cbde5 472: visa skorstensinformation i kundflodet som las-rad (KUNDFLODE=1)
d6cb2b2 470: visa fastighetstyp och avstand fran LM som las-text i kundflodet
ee0fc3b 469: fastighetstyp fran LM + tilluft lika for de tre rokkanaltyperna (KUNDFLODE=1)
8b44ba5 docs: utredning LM och tilluft (session 467)
a5641ba 466: paket A - enklare eldstadsflode i kundflodet (KUNDFLODE=1), lika for invandig och befintlig
85512e1 docs: rattning efter 463 (session 465)
3c9cd0e docs: kartlaggning invandig rokkanal (session 464)
01c88e5 463: fasadstegets forhandsvisning klampar taklutning klientsidan + doljer brutet bildikon vid 400
47d4623 462: hooken slapper _sparrar-filer med godkannande + rivningens underrubrik i linje
855d71d docs: kontroll av produktion (session 460)
5984e18 461: ratta rivningens banner-rubrik nar area saknas + STATUS-dokumentation
2839bfb 459: firmanamn ut ur kundens handlingar + modern bock + rivningstext
8c1199b 456: ratta 15 fallna tester efter deploy 454 (LASER GODKAND ANDRING)
```
OK — alla commits tillhör 456-480 eller är 'docs:'.

### Skyddade filer (migrations/, requirements.txt, docker-compose.yml, Dockerfile, .dockerignore)
```
(tom utdata — alla orörda)
```
OK.

### Svit (bash scripts/svit.sh 481)
```
8 failed, 3612 passed, 9 skipped, 51 warnings in 1647.29s (0:27:27)
SVIT RESULTAT: passed=3612 failed=8 errors=0 skipped=9
SVIT STOPP: skipped=9 failed=8 errors=0
```
Jämförelse: passed=3612 >= 3533 (OK); skipped=9 <= 10 (OK); errors=0 (OK); failed=8 > 0 (kräver omkörning per spec).

### Skipped-rader (-rs)
```
SKIPPED [4] tests/test_pdf_layout_370.py:255: ingen innervagg
SKIPPED [1] tests/test_kundguide_r5.py:115: qrcode-paketet installerat men ska ej användas
SKIPPED [1] tests/test_rivning_karta_238.py:240: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karta_238.py:256: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_pilot_laddning_257.py:112: laddning_syns_och_doljs provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karttext_260.py:35: session 268: HTML-table-default ar gratt; "gult"-texten satts dynamiskt av map.js vid KARTBAKGRUND=flygbild
```

### Omkörning av fallna testfiler (lokal server igång)
Testfiler: tests/test_steg3_355.py, tests/test_skorsten_ren_473.py, tests/test_skorsten_nock_475.py, tests/test_samtidighet_476.py
```
FAILED tests/test_skorsten_ren_473.py::test_efter_registerval_inga_manuella_falt
FAILED tests/test_skorsten_ren_473.py::test_efter_registerval_inga_ur_registret_badges_synliga
FAILED tests/test_skorsten_ren_473.py::test_min_modell_finns_inte_visar_manuella_och_dop
FAILED tests/test_skorsten_ren_473.py::test_initialt_inga_dop_eller_manual_sec
FAILED tests/test_skorsten_nock_475.py::test_playwright_dolt_falt_haller_sig_inom_reglagets_intervall_dator
FAILED tests/test_samtidighet_476.py::test_halt_blockerar_inte_health_under_generering
FAILED tests/test_samtidighet_476.py::test_tva_samtidiga_genereringar_ger_samma_zip
=================== 7 failed, 16 passed in 289.96s (0:04:49) ===================
```
7 av 8 föll igen vid omkörning (test_steg3_355:test_klick_utanfor_inner_men_innanfor_ytter_snappar_till_inner blev grön — instabil). Per spec: "faller nagon igen: STOPP — inget mot servern, bara WK."

Rotorsak (observerad, ej åtgärdad): test_skorsten_ren_473 väntar på `window._KUNDFLODE === true` (timeout 5s) men svit.sh startar servern utan KUNDFLODE=1 per spec. Samma gäller test_samtidighet_476 (400 'Entreprenörens namn saknas' = KUNDFLODE-körning förväntad). Tests förutsätter KUNDFLODE=1-servern; specen kräver uttryckligen INTE KUNDFLODE=1.

Nyckelord: passed — hittat (3612 passed).

## WH — deploy

**Status: EJ KÖRD** (orsak: WG STOPP, inget mot servern).

## WI — kontroll efter deploy

**Status: EJ KÖRD** (orsak: WH ej körd).

## WJ — dokumenten

**Status: EJ KÖRD** (orsak: ingen deploy skedd — dokument ska inte markera 459-480 deployade).

## WK — avslut

**Status: OK**

### pilotklart
```
Totalt: 5/5 PASS
```

### sok_personnummer
```
Inga personnummer hittade.
```

### kontrollera_integritet
```
RESULTAT: OK
```

### spegla_docs
```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

### server status
```
stoppad
```

### granska
```
SKREV /Users/max/StartKlart/output/granskning/481.md
```

Nyckelord: granska — hittat.

## Förslag

- Två alternativ för att få fram deployen:
  1. Spec 482 som startar lokala servern med KUNDFLODE=1 i svit-körningen (ersätter 481). Rättning i svit.sh + spec. Backlog B-481-A.
  2. Spec 482 som rättar test_skorsten_ren_473, test_skorsten_nock_475 och test_samtidighet_476 så att de SKIPPAR när `window._KUNDFLODE !== true` vid uppstart (precis som dagens `_SKIP` bara kollar att servern är uppe). Backlog B-481-B. Produktionskoden orörd.
- Rekommendation: alternativ 2. De fyra fall som påverkas av test_skorsten_ren_473 är redan byggda för KUNDFLODE och motiverar inte en global miljöändring i sviten; en skippsymbol håller sviten ren oavsett env.
- Produktion oförändrad: VPS kvar på bd66412 (deploy 454, kod 80311b8); ingen taggning (fore481), inget build, ingen git pull på servern, inget /health-anrop.
- Veckogränsen: ingen ny deploy innan rättning. B-481 (DEPLOY_GODKAND) förbrukad av försöket.

## HEAD

- Lokal: 25bad2c
- origin/main: 25bad2c
- VPS: bd66412 (kvar, ej ändrad — WJ-kommandot ej kört)
