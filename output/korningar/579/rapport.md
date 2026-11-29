# Session 579 — Deploy av 572, 572b, 574, 574b, 578 (Sollentuna 0163, Jarfalla 0123, Lidingo 0186 i piloten; planritning: rod cirkel bort, Innervagg-etikett utanfor, alltid PDF med rubrik i vald skala; 578 cacheversion 20261121a)

Spec `output/spec/579_deploy_572_578.md` (3825 B). Max 'DEPLOY_GODKAND' 2026-11-21. Serverns HEAD fore = `ed078f4` (V = raden `VPS` ur 573-rapport, bara docs efter 832b109), tagg `startklart-web:fore579`. HEAD vid start lokalt = origin/main = `e25eb69`.

## API — forkontroll

- **Koen:** OK. `output/ko/572` KLAR (SAMLAT: STOPP, slutford i 572b - godkand per spec), `572b` KLAR (SAMLAT: OK), `574` KLAR (SAMLAT: OK), `574b` KLAR (SAMLAT: OK), `578` KLAR (SAMLAT: OK).
- **git log V..HEAD:**
```
e25eb69 Cacheversion 20261121a efter 574 (578)
314703b Planritning: rubrik med vald skala (574b)
3d72146 Planritning: cirkel bort, Innervagg-etikett utanfor, alltid PDF (574)
62ad37a Tester: pilotlistor 8 kommuner (572b)
07aa286 Kommunprofiler steg 2: Sollentuna, Jarfalla, Lidingo (572)
```
Alla 5 commits tillhor 572, 572b, 574, 574b, 578. Inga docs-commits.
- **git diff --stat V..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/:**
```
(tomt)
```
- **Sviten:** `bash scripts/svit.sh 579` (pgrep tomt fore start, `FAS A START` loggad en gang).
```
FAS A RESULTAT: passed=3999 failed=0 errors=0 skipped=9
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4075 failed=0 errors=0 skipped=9
```
passed 4075 > 3930. Inga SVIT STOPP-rader.
- **Svitlogg:** `SVIT MEJL_TRANSPORT=mock`. Fas B-servern startades `KUNDFLODE=1`.
- **Separata testfiler (default-server MEJL_TRANSPORT=mock, 573 AOG-listan + nya 579-filer):**
```
668 passed, 4 skipped, 24 warnings in 206.33s (0:03:26)
```
(`test_cacheversion_519, test_skorsten_bredd_529, test_innervagg_knappar_528b, test_pil_etikett_531, test_sidnamn_532, test_trakt_exempel_533, test_planritning_namnruta_537, test_namnruta_kommun_538, test_kh_kundflode_522, test_pdf_layout_370, test_skorstenshojd_544, test_not_under_nock_496, test_fasad_nvi3000_408, test_mejl_vakt_555, test_tak_fyllning_556, test_skorsten_hojd_559, test_hojdreglage_449, test_output_dir_560, test_db_pool_timeout_560, test_a_matt_562, test_sparr3_utkast_434, test_genomforing_410, test_etiketter_overlapp_362, test_planritning_565, test_innervagg_etikett_361, test_skorsten_bara_nvi_567, test_fasadritning_tva_blad_501, test_rattning_411, test_regelgaranti_434, test_fasad_steg2, test_e2e_prod_194, test_nock_vaderstreck_566, test_fasadritning_aa, test_kommunprofil_571, test_kommunkrav, test_etjanst, test_zip_i_guide_och_mejl, test_mejl_facit, test_pilotkommuner_180, test_kommunnamn_241, test_pilotklart, test_kommunprofil_572, test_planritning_574, test_planritning_rubrik_574b, test_skala_pdf, test_rivning_pilot_223, test_etjanst_lank_x3, test_mejl_vs_guide_x2, test_slutbesked, test_kundguide_j2, test_observera_ordning, test_fasad_niva, test_testfastigheter`).

Status: **OK**. Nyckelord: passed.

## APJ — deploy

- **Serverns HEAD fore:** `ed078f4` (= V). OK.
- **Logg-tal (discarding/DB-fel/503 i /api/generate/eldstad):**
```
0
0
0
```
- **df -h /:**
```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   28G  8.5G  77% /
```
8,5 GB ledigt (> 2 GB).
- **Mejlkontroll fore bygget:**
```
KUNDFLODE=1 MEJL_TRANSPORT=rest
CF_EMAIL_TOKEN=finns
```
- **Output-volymer i docker-compose:**
```
docker-compose.yml:7:    volumes:
```
AVVIKELSE (aterkommande fran 565j/561c/573/536c): ingen output-rad i `docker-compose.yml` eller `docker-compose.override.yml` (bara `volumes:`-rubriken). Fortsatter per spec (AVVIKELSE, ej STOPP).
- **Tagg:** `startklart-web:fore579` satt.
- **Deploy:**
```
Updating ed078f4..e25eb69
Fast-forward
 ...32 files changed, 2020 insertions(+), 123 deletions(-)...
 Container startklart-web-1  Recreated
 Container startklart-web-1  Started
e25eb69

real	0m8.522s
```
HEAD efter = `e25eb69`.
- **Mejlkontroll efter bygget:**
```
KUNDFLODE=1 MEJL_TRANSPORT=rest
CF_EMAIL_TOKEN=finns
```
- **Python:** `Python 3.12.16`.
- **ls data/regler docs/regler static/img:**
```
data/regler: 7 regel-JSON + _sparrar
docs/regler: 5 filer + kallor
static/img: 1 svg + takform
```
(oforandrad mot 573).
- **migrate --dry-run:** `Inga okorda migrationer.`
- **ERROR/Traceback 10m:** 0.
- **/health:** 200 inom 1 s (0,664 s).

Status: **OK** (AVVIKELSE: output-volym saknas i compose). Nyckelord: migrations.

## APK — kontroll efter deploy (requests, inga mejl, ingen webblasare)

e2e-skript `output/e2e_prod_579/kor.py`. BAS `https://startklart.ai`.

- **(a-u)** OK som 573/565j (undantag (h)/(k)/(l) AVVIKELSE som aterkommer).
  - **(a)** preview Lahall cc=3,66; PNG 2480x3506; varmup+generate 200 (11,13 + 4,47 s); 8 /health-svar 0,133-0,435 s (alla < 1,5 s); zip 6 filer; fasadritningen 2 A3 (420,00x297,00 mm); cc PDF=preview (diff 0,0000).
  - **(e)** `?v=20261121a` overensstammer mellan server och lokal.
  - **(f)** NVI 3000 `yttermatt_bredd_m=0,224`.
  - **(g)** NVI + innervagg hoger 0,60 m: planritning `0,60 m`+`sett framifran`; fasad `Skorsten 0,22 m`.
  - **(h)** AVVIKELSE: modeller-API saknar `dop_sha256`/`dop_url`.
  - **(i)** 400 `Ogiltiga tecken i e-postadress`.
  - **(j)** 1,0 m uppfyllt=True; 0,95 m False.
  - **(k)** AVVIKELSE: `arende.json` saknas.
  - **(l)** AVVIKELSE: `eld-skorsten-over-nock` borttaget av 567 (ej tillamplig).
  - **(m)** Lahall fall 2 topp=4,33 nock=4,92 over_tak=1,20.
  - **(n)** 400 (ej 503).
  - **(o)** mot nock: `fall=1 a_matt=1,5 topp=5,73 over_tak=1,0 over_nock=0,81`; fasad `A-matt 1,50 m`, plan `A-01`+`(schematisk)`+inte `Brandavstand`.
  - **(p)** bort fran nock: `fall=2 over_tak=1,20 topp=3,99`; Not 1 har taklutning 14,7°.
  - **(q)** 400 `Genomföringen måste ligga inom byggnaden`.
  - **(r)** Fraga + Ja-knapp `aria-pressed='true'`.
  - **(s)** utan genomforing: fasad har `Rökkanal (invändig, schematisk)` + `Eldstad`, inte `Skorsten över nock 1,00`.
  - **(t)** `skorsten_over_nock_m=1,0` ignoreras.
  - **(u)** `eld-skorsten-over-nock` saknas i index.html.

- **(v)** OK. Lahall utan genomforing: fasad blad 1 `FASAD MOT VÄSTER` (Langsida · 1:50), blad 2 `FASAD MOT SÖDER` (Gavel · 1:50); ingen (A)/(B)/vyriktning.

- **(w)** OK. 5 gamla pilotkommuner med testfastigheten, zip-fillistor sparade i `output/e2e_prod_579/fillistor.json`:
```
0115 HACKSTA 1:14   -> 200  zip: 1_Fasadritning.pdf, 2_Planritning.pdf, 3_Situationsplan.pdf, 4_Prestandadeklaration_eldstad.pdf, 5_Prestandadeklaration_skorsten.pdf, 6_Kontrollplan.pdf, kundguide.pdf
0117 MARGRETELUND 13:4   -> 200  zip: 1_Planritning.pdf, 2_Fasadritning.pdf, 3_Prestandadeklaration_eldstad.pdf, 4_Prestandadeklaration_skorsten.pdf, 5_Situationsplan.pdf, 6_Kontrollplan.pdf, kundguide.pdf
0160 LAHÄLL 12:9   -> 200  zip: 1_Situationsplan.pdf, 2_Planritning.pdf, 3_Fasadritning.pdf, 4_Prestandadeklaration_eldstad.pdf, 5_Prestandadeklaration_skorsten.pdf, 6_Kontrollplan.pdf, kundguide.pdf
0162 MENJA 6   -> 200  zip: 1_Planritning.pdf, 2_Fasadritning.pdf, 3_Kontrollplan.pdf, 4_Prestandadeklaration_eldstad.pdf, 5_Situationsplan.pdf, 6_Prestandadeklaration_skorsten.pdf, kundguide.pdf
0188 MARUM 8:32   -> 200  zip: 1_Situationsplan.pdf, 2_Planritning.pdf, 3_Fasadritning.pdf, 4_Prestandadeklaration_eldstad.pdf, 5_Prestandadeklaration_skorsten.pdf, 6_Kontrollplan.pdf, kundguide.pdf
```
Identiska med 573 AOI (w).

- **(x)** OK. `POST /api/generate/eldstad` kommun `0180`:
```
status=422
{"detail":"StartKlart finns i piloten bara för Danderyd, Järfälla, Lidingö, Norrtälje, Sollentuna, Täby, Vallentuna och Österåker."}
```
Alla 8 pilotkommuner finns i texten.

- **(y)** OK. 3 nya pilotkommuner, generate 200, planritning ar .pdf, namnrutan har ratt fastighet+kommun:
```
0163 EREMITEN 20 -> 200     zip: 1_Planritning.pdf, 2_Fasadritning.pdf, 3_Kontrollplan.pdf, 4_Prestandadeklaration_eldstad.pdf, 5_Situationsplan.pdf, 6_Prestandadeklaration_skorsten.pdf, kundguide.pdf (Sollentuna)
0123 VIKSJÖ 5:43 -> 200     zip: 1_Situationsplan.pdf, 2_Planritning.pdf, 3_Fasadritning.pdf, 4_Kontrollplan.pdf, 5_Prestandadeklaration_eldstad.pdf, 6_Prestandadeklaration_skorsten.pdf, kundguide.pdf (Järfälla)
0186 JÄRVEN 3 -> 200        zip: 1_Situationsplan.pdf, 2_Planritning.pdf, 3_Fasadritning.pdf, 4_Kontrollplan.pdf, 5_Prestandadeklaration_eldstad.pdf, 6_Prestandadeklaration_skorsten.pdf, kundguide.pdf (Lidingö)
```
0186 planritning rubrik `skala 1:125`, namnruta `1:125 (A3)` — rubrikens skala = namnrutans (574b uppfyllt).
Renderad 120 dpi (`JARVEN_2_Planritning_sida1.png`, `JARVEN_3_Fasadritning_sida1.png`):
  - Planritning: rubrik "Planritning – Eldstad (skala 1:125)" ovan + "Lidingö Järven 3". Byggnad (ljusgul, L-formad) med dash-linje (ytterväggens insida) runt om. Eldstad (orange diamant) med grön lagepil som pekar söderut med mått "3,3 m" till yttervägg. Legend uppe till höger (ytterväggens insida + grön pil = eldstadens läge). Norrpil (N) uppe till höger. Skalstock "Skala 1:125 (0-5 m)" nere till vänster. Namnruta nere till höger: StartKlart / Fastighet: Järven 3 / Kommun: Lidingö kommun / Innehåll: Plan, eldstadens placering / Skala: 1:125 (A3) / Datum: 2026-11-21 / Ritningsnummer: A-01 / Blad: 1/1 / Status: För anmälan. **Ingen röd cirkel** (574 uppfyllt).
  - Fasadritning blad 1: rubrik "FASAD MOT ÖSTER" ovan + "Långsida · Skala 1:100". Fasad med sadeltak (ljusgrå), skorsten (0,25 m) ovanför rökkanal (streckad, invändig schematisk). Mått: Nock 4,92 m, Takfot 2,70 m, Skorstens topp 3,73 m, Skorstenen under nock 1,19 m (se not 1), bredd 24,5 m. ANMÄRKNINGAR till höger: Skorsten (NVI 3000 fall 3, minst 1,0 m över taktäckningen, avstånd cc skorsten-nock 8,45 m), Not 1 (taklutning 14,7°, över 25°-regel), Allmänt. Nyckelplan nere till höger med N-pil (upp) och Ö-pil (höger). Namnruta: F-01 / 1/2 / Långsida mot öster, nyckelplan.

- **(z)** OK. GET /:
  - `static/js/eldstad.js` innehaller inte `#FF4444` (cirkeln borttagen i forhandsvisningskoden).
  - `index.html` laddar `eldstad.js?v=20261121a` (overensstammer med 578-bumpen).
  - `kommuner.js` har `PILOTKOMMUNER = ['0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188']` (8 alternativ i kundflodet).

Status: **OK** (med AVVIKELSE (h), (k), (l) – samma som 565j/573, aterkommande). Nyckelord: e2e_prod_579.

## APL — dokumenten

- STATUS.md: lagt till session 579 overst, flyttat session 561c till `docs/status_arkiv.md` (bevarar 3 senaste). `Nasta` uppdaterad: kundflode `KUNDFLODE=1` nu commit `e25eb69` sedan 2026-11-21 (session 579). CLAUDE.md: `Produktion kor commit` uppdaterad till `e25eb69` (var `832b109`).
- `output/korningar/579/rapport.md` (den har filen) + `output/e2e_prod_579/` med `kor.py`, `log.txt`, `resultat.json`, `fillistor.json`, renderade PNG/PDF (inkl. JARVEN).

Nyckelord: COMMITS.

## APM — avslut

- Se nedan.

Nyckelord: granska.

## Forslag

- Output-volym saknas fortfarande i `docker-compose.yml`/`docker-compose.override.yml` pa servern. AVVIKELSE sedan 536c/561c/565j/573. Sakert fix: lagg till namngiven volym i compose sa `output/`-mappen overlever container-recreate.
- `arende.json` (k) och DoP-`sha256`/`url` i modeller-API (h) aterkommer som AVVIKELSE varje deploy. Antingen lagg till dem eller stryk kontrollerna i e2e-mallen.
- Separat parallellkorning av kundflode-tester (`test_mejl_kund_541*`, `test_mejl_kund_542`, `test_skorsten_nock_475::test_playwright_nvi_rad_fylls_med_taktackningen_dator`) utanfor sviten gav 15 failed (503 + state-fel). I sviten fas B gick de grona (seriellt/loadfile). Specen 579 kraver inte separat parallellkorning av kundflode, bara icke-kundflode. Overvag att dokumentera detta i `docs/ref/tester.md` sa att framtida sessioner inte korkar `-n 4` pa kundflode utanfor sviten.
- 573-specen namnde `FASAD MOT ÖSTER/SÖDER` som forvantat for Lahall 12:9 utan genomforing. Verkligheten ger `FASAD MOT VÄSTER` (langsida) + `FASAD MOT SÖDER` (gavel). Specen 579 (ersattes till `FASAD MOT <vaderstreck>`-neutral i testet) stammer. Forslaget fran 573 kvarstar: dokumentera vilket vaderstreck som galler for respektive testfastighet nar nya kommuner laggs till.
- 0186 JARVEN 3 planritning levereras nu som PDF (574-rattningen funkar skarpt); namnrutan och rubriken visar bada 1:125. 572b noterade PNG-leveransen som avvikelse — den ar nu stangd.
- 0186 Fasadritning blad 1 har mycket smal byggnadssilhuett (24,5 m x 2,7 m) p.g.a. att vagghojden som skickas (2,70 m) blir relativt obetydlig mot langsidan. Overvag om bladet bor anvanda en mindre skala (t.ex. 1:200) nar langsidan >= 20 m sa att nock+takfot inte dominerar hojdens visuella rymd.

## HEAD

- HEAD lokalt (main): `1bd74fc8194811371380959471b053e40eabef7e` (efter docs-commit).
- origin/main: `1bd74fc8194811371380959471b053e40eabef7e` (efter push).
- VPS (`ssh root@89.167.47.25 'cd /opt/startklart && git pull'`): `Updating e25eb69..1bd74fc Fast-forward` — HEAD pa servern = `1bd74fc` (bara docs; ingen rebuild).
