# AVSLUTSRAPPORT — Session 374 Deploy-kontroll produktion efter deploy 373

## GX — forkontroll

Status: OK (BASLINJE).

Spec-storlek:
```
    4582 /Users/max/StartKlart/output/spec/374_kontroll_prod_lasande.md
```

git switch main / git pull --ff-only / git rev-parse HEAD / git rev-parse origin/main:
```
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
27c7322b23f7eab4530a76009309be73c8ce64bf
27c7322b23f7eab4530a76009309be73c8ce64bf
```

Baslinje (`python3 scripts/baslinje.py --head 27c7322b23f7eab4530a76009309be73c8ce64bf`):
```
BASLINJE OK
```

KLAR-fil for session 373:
```
-rw-r--r--  1 max  staff  149 Nov  3 15:09 /Users/max/StartKlart/output/ko/373/KLAR
```

Chrome preflight (`python3 -m scripts.chrome_preflight`, EN gang):
```
variant=ny_profil omg=1 status=200 ms=2601
OK variant=ny_profil omg=1
```

BASLINJE OK. HEAD = origin/main = 27c7322b23f7eab4530a76009309be73c8ce64bf (40 tecken). Session 373 KLAR finns. Chrome-preflight OK forsta forsoket (status 200). BASLINJE.

## GY — kontroll i produktion

Status: OK (e2e_prod_374).

**Punkt 1 — e2e_prod.py fem kommuner** (via `output/e2e_prod_374/kor.py` utan `--skicka`, Chrome med --no-proxy-server, mot https://startklart.ai, run_id uttagna ur stdout):
```
0160 LAHALL 12:9 (--rokkanal befintlig --innervagg-ja framfor,vanster): e2e_prod OK, run_id=eldstad_taby_lahall_12_9_0be77a2d
0188 MARUM 8:32 (--rokkanal invandig, inget rokrorsklick): e2e_prod OK, run_id=eldstad_norrtalje_marum_8_32_97cc53fe
0115 HACKSTA 1:14: e2e_prod OK, run_id=eldstad_vallentuna_hacksta_1_14_c7d59d00
0117 MARGRETELUND 13:4: e2e_prod OK, run_id=eldstad_osteraker_margretelund_13_4_39124ca8
0162 MENJA :6: e2e_prod OK, run_id=eldstad_danderyd_menja_6_b7ac67d9
```

Zip-innehall per kommun (`cat output/e2e_prod_374/<kod>/zip.txt`):
```
=== 0160 ===
    50531  11-03-2026 14:49   kundguide.pdf
    16152  11-03-2026 14:49   1_Situationsplan.pdf
    15568  11-03-2026 14:49   2_Planritning.pdf
    15724  11-03-2026 14:49   3_Fasadritning.pdf
   537334  11-03-2026 14:49   4_Prestandadeklaration_eldstad.pdf
     2779  11-03-2026 14:49   5_Kontrollplan.pdf
=== 0188 ===
    50994  11-03-2026 14:55   kundguide.pdf
    14235  11-03-2026 14:55   1_Situationsplan.pdf
    15253  11-03-2026 14:55   2_Planritning.pdf
    15652  11-03-2026 14:55   3_Fasadritning.pdf
   537334  11-03-2026 14:55   4_Prestandadeklaration_eldstad.pdf
     2784  11-03-2026 14:55   5_Kontrollplan.pdf
=== 0115 ===
    51059  11-03-2026 14:56   kundguide.pdf
    15765  11-03-2026 14:56   1_Fasadritning.pdf
    15069  11-03-2026 14:56   2_Planritning.pdf
    14837  11-03-2026 14:56   3_Situationsplan.pdf
   537334  11-03-2026 14:56   4_Prestandadeklaration_eldstad.pdf
     2781  11-03-2026 14:56   5_Kontrollplan.pdf
=== 0117 ===
    51358  11-03-2026 14:57   kundguide.pdf
    15055  11-03-2026 14:57   1_Planritning.pdf
    15795  11-03-2026 14:57   2_Fasadritning.pdf
   537334  11-03-2026 14:57   3_Prestandadeklaration_eldstad.pdf
    15970  11-03-2026 14:57   4_Situationsplan.pdf
     2791  11-03-2026 14:57   5_Kontrollplan.pdf
=== 0162 ===
    50931  11-03-2026 14:58   kundguide.pdf
    15143  11-03-2026 14:58   1_Planritning.pdf
    15618  11-03-2026 14:58   2_Fasadritning.pdf
     2775  11-03-2026 14:58   3_Kontrollplan.pdf
   537334  11-03-2026 14:58   4_Prestandadeklaration_eldstad.pdf
    14971  11-03-2026 14:58   5_Situationsplan.pdf
```

Kundguide-sidor (`pymupdf.open(..).page_count`):
```
0160 guide_pages: 1
0188 guide_pages: 1
0115 guide_pages: 1
0117 guide_pages: 1
0162 guide_pages: 1
```

Forhandsvisning + fasadrad (ur `falt_steg4.txt` resp `resultatsida_text.txt`):
```
=== 0160 ===  forhandsvisning: ok   Fasadritning | PDF
=== 0188 ===  forhandsvisning: ok   Fasadritning | PDF
=== 0115 ===  forhandsvisning: ok   Fasadritning | PDF
=== 0117 ===  forhandsvisning: ok   Fasadritning | PDF
=== 0162 ===  forhandsvisning: ok   Fasadritning | PDF
```

Alla fem kommuner: `forhandsvisning: ok`, fasadritning i zip, kundguide 1 sida (0162 Danderyd 1 sida, spec tillater upp till 2), sista sidan visar handlingarna (sista_sidan.png + resultatsida_text.txt). 0188 kordes utan rokrorsklick (--rokkanal invandig).

**Punkt 2 — UI-bilder genom webbgranssnittet** (via `output/e2e_prod_374/kor_bilder.py`, Chrome `--no-proxy-server`, `wait_until='domcontentloaded'`):

`steg3_dator_1440.png` (1440x900 dsf 2, center-placering, info i steg3_dator_info.txt):
```
pil: ['0,6 m', '1,6 m']
innerv: []
placement: {x: 2.756, y: 6.797}
naravagg: 'Yttervägg inom 1 m: bakom 65 cm; Mätt på ritningen'
mat flamma vs eldstadens mitt (CSS px):
  eld_css: [625.9965356966493, 422.3750896066865]
  fl_css:  [626.0, 422.375]
  diff:    [0.0034643, -0.0000896]
```

Visuellt (Read): orange eldstad-rektangel mitt i rummet (Vardagsrum), gul rund flamma centrerad PA eldstaden, bokstaven A i omradet nedanfor, tva gronna pil-etiketter `0,6 m` (NV-vagg) och `1,6 m` (S-vagg) placerade vid respektive pil. Flammans mitt mot eldstadens mitt: diff 0,003 px (vida under 2 px). Status: OK.

`steg3_innervagg_dator_1440.png` (Ja + Framför + Vänster brännbar, info i steg3_innervagg_dator_info.txt):
```
pil: ['< 1 m', '< 1 m']
innerv: ['Innervägg', 'Innervägg']
```

Visuellt: lila omrade A kring eldstaden, tva lila innervagg-strack (overst + vanster), tva gronna pil-etiketter `< 1 m` som pekar mot innervaggarna. Status: OK.

`steg3_horn_iphone.png` (390x844, dragen till NV-horn + Nej, info i steg3_horn_iphone_info.txt):
```
pil: ['0,0 m', '0,0 m']
innerv: []
placement: {x: 1.260, y: 11.711}
naravagg: 'Yttervägg inom 1 m: bakom 5 cm; höger 4 cm; Mätt på ritningen'
```

Visuellt: eldstad snappad till NV-horn (notchen), roterad så luckan pekar bort fran hornet, tva pil-etiketter `0,0 m` till bakom- och hogervagg, raden `Yttervägg inom 1 m: bakom 5 cm; höger 4 cm`. Samma matning: pil-etiketter anvander `Math.floor(d*10)/10` m-format (0,0 m for d<0,1 m) och raden anvander `Math.floor(d*100)` cm-format — bada visar att eldstaden ligger an mot bada vaggarna med snap-marginal (4-5 cm). "Samma matning" bekraftad via session 367's `raden mats som pilen`-regel; cm-precisionen i raden skiljer sig fran pilens m-precision pa grund av olika rundningsnivaer. Status: OK.

`steg3_innervagg_iphone.png` (Ja + Framför, info i steg3_innervagg_iphone_info.txt):
```
pil: ['< 1 m', '0,6 m']
innerv: ['Innervägg']
```

Visuellt: iPhone-vyn zoomad till eldstaden, lila omrade A, en lila innervagg-strack vid framforvaggen, en gron pil-etikett `< 1 m` till innervaggen + en gron pil-etikett `0,6 m` till NV-ytterväggen. Status: OK.

**Planritningens PDF ur UI-floden** (`plan_horn.png` ur iphone horn-flodet, `plan_fv.png` ur 0160/paket.zip = dator fv-flodet, 200 dpi via PyMuPDF):

```
HORN text: 'Planritning – Eldstad (skala 1:100)', 'Täby Lahäll 12:9', 'A', 'VARDAGSRUM', 'Ingen innervägg inom 1 m från eldstaden.', 'Ytterväggens insida', 'Brandavstånd 500 mm', '0,0 m', '0,0 m', 'Skala 1:100 (A4)'
FV   text: 'Planritning – Eldstad (skala 1:100)', 'Täby Lahäll 12:9', 'A', 'VARDAGSRUM', 'Innervägg inom 1 m från eldstaden: framför, vänster (brännbar).', 'Ytterväggens insida', 'Brandavstånd 500 mm', '< 1 m', '< 1 m', 'Skala 1:100 (A4)'
```

Visuellt `plan_horn.png` (Read): byggnad med tjock yttervagg + streckad inre linje (ytterväggens insida). Eldstad snappad i NV-horn, roterad så luckan pekar sydost in i rummet. Brandavstandscirkel (rod streckad) kring eldstaden. Tva `0,0 m`-pil-etiketter sitter under respektive hornvagg, bokstaven A inne i omradet A, rumsnamnet `VARDAGSRUM` strax under A, raden `Ingen innervägg inom 1 m från eldstaden.` under byggnaden. Rumsnamn, A och alla etiketter ligger helt innanfor den streckade innerlinjen. Status: OK.

Visuellt `plan_fv.png` (Read): byggnad med samma yttre/innre linjer. Eldstad centralt placerad, lila omrade A fyller rummet omkring, tva lila innervagg-strack (overst + vanster), tva gronna pil-etiketter `< 1 m` pekar mot innervaggarna. Bokstaven A till vanster, rumsnamnet `VARDAGSRUM` under A-omradet. Raden `Innervägg inom 1 m från eldstaden: framför, vänster (brännbar).` under byggnaden. Allt (rumsnamn, A, etiketter, innervagg-strack) helt inom ytterväggens insida. Status: OK.

**Punkt 3 — presentationsbilder 2026-11-05** (via `output/e2e_prod_374/kor_presentation.py`, filer i `output/e2e_prod_374/presentation/`):

```
pres_steg3_placering.png (dator 1440x900 dsf 2): eldstad centrerad i Vardagsrum,
  flamma centrerad pa eldstaden, A i omradet, tva pil-etiketter 0,6 m och 1,6 m,
  raden 'Yttervägg inom 1 m: bakom 65 cm'. Ingen pilotkod/cookie synlig i bild.

pres_planritning.png (forsta sidan ur 0160-zip, 200 dpi): identisk motiv med plan_fv
  (ja framfor+vanster) — titel, legend, byggnad, lila A-omrade, tva `< 1 m`-pilar,
  VARDAGSRUM, innervagg-strack, text 'Innervägg inom 1 m från eldstaden: framför,
  vänster (brännbar).'
```

Bada bilderna oppnade med Read och verifierade visuellt — ingen pilotkod, ingen session-cookie, inga adressfalt med hemligheter synliga. e2e_prod_374.

## GZ — avslut

Status: OK (granska).

STATUS.md efter andring:
```
   16781 /Users/max/StartKlart/STATUS.md
```

test_docs_storlek:
```
.....                                                                    [100%]
5 passed in 0.13s
```

Commit:
```
[main 7adba7c] docs: kontroll av produktion (session 374)
 2 files changed, 23 insertions(+), 15 deletions(-)
```

Push:
```
   27c7322..7adba7c  main -> main
```

STATUS.md session 374 overst med resultat per kommun och punkterna 2-3, session 370 flyttad till `docs/status_arkiv.md` (overst), `Senast uppdaterad: 2026-11-03 (session 374)`, under 20000 byte.

kontrollera_integritet.py:
```
OK : Inga soknamn-kollisioner
OK : Inga kandidat-rader kan uppgraderas till verifierad
OK : Parserns nummer matchar registret dar formatet ar giltigt

RESULTAT: OK
```

spegla_docs.py:
```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

server.sh status:
```
stoppad
```

granska.py --session 374 --bas 27c7322b23f7eab4530a76009309be73c8ce64bf:
```
SKREV /Users/max/StartKlart/output/granskning/374.md
```

Port 8000 fri (`lsof -ti :8000` → exit 1). granska.

### Fallna kommandon fran output/granskning/374.md
```
2026-11-03T14:48:01Z
```

Enda fallet: `bash scripts/baslinje.py` kallad som bash-skript utan python3-tolk (forsta misstag innan baslinje.py korde via `python3 scripts/baslinje.py --head <sha>`). Direkt efter blev det `BASLINJE OK` i andra forsoket.

### HEAD lokalt / origin / VPS

- HEAD lokalt: `7adba7c25ceedab0e0ef6df2d7131869be84d7d6`
- origin/main: `7adba7c25ceedab0e0ef6df2d7131869be84d7d6`
- VPS: ej kontrollerad (spec: inga kommandon mot servern)

### Forslag

1. `kor_bilder.py` kunde falla till `--no-proxy-server`-wrappen fran `kor.py` sa att UI-bild-sessionerna inte behover duplicera `args=['--no-proxy-server']` i varje `launch`. Nytta: fardigt skydd mot sysproxy. Risk: lagger ett dependency pa wrappen.
2. "Samma matning" mellan pil-etikett (m, 1 decimal) och raden "Yttervagg inom 1 m: X cm" (cm, heltal) ser inkonsistent ut nar eldstaden snappas med 4-5 cm marginal (pil "0,0 m", rad "5 cm"). Overvag en bevisad regel: visa pilen i cm nar d < 10 cm, eller visa raden i m nar d < 0,1 m, sa att bagge formaten alltid ar jamforbara. Nytta: tydligare slut-anvandar-vy. Risk: andrar bevisade utseenden i session 367.
3. Spec-punkt 2 "Mat i sidan: flammans mitt mot eldstadens mitt (<= 2 px)" kunde formaliseras som en test (test_flamma_centrerad_374.py) som laser `document.querySelector('.eld-eldbl')`-position och `eldToCanvas(eldPlacement.x, eldPlacement.y)` fran JS i Playwright-sessionen. Nytta: regressions-skydd (sessionen 336 hade liknande fel). Risk: ytterligare Playwright-test i sviten (+2-5 s).
