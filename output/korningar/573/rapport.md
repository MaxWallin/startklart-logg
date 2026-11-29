# Session 573 — Deploy av 566, 566b, 566c, 571 (fasader bara vaderstreck utan A/B, test 501q-zon, kommunprofiler steg 1 utan beteendeandring)

Spec `output/spec/573_deploy_566_571.md` (3489 B). Max 'DEPLOY_GODKAND' 2026-11-20. Serverns HEAD fore = `bc817fc` (V = raden `VPS` ur 565j-rapport, bara docs efter 573dfe9), tagg `startklart-web:fore573`.

## AOG — forkontroll

- **Koen:** OK. `output/ko/566` KLAR, `566b` KLAR, `566c` AVBRUTEN, `571` KLAR. Rapportens sista rad: 566 `SAMLAT: STOPP`, 566b `SAMLAT: STOPP` (bada slutforda i 566c per spec, godkanda); 566c `SAMLAT: OK`; 571 `SAMLAT: OK`.
- **git log V..HEAD:**
```
832b109 Test 501q: zon = nyckelplanens ruta (566c)
c31fa72 Kommunprofiler steg 1: profilformat + loader, pilotkommunerna flyttade utan beteendeandring (571)
b1035c7 Tester: A/B bort i aa, hjalplinje 501q (566b)
37c9948 Ritningar: vaderstreck ur verklig orientering, A/B bort (566)
```
Alla 4 commits tillhor 566, 566b, 571, 566c. Inga docs-commits.
- **git diff --stat V..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/:**
```
(tomt)
```
- **Sviten:** `bash scripts/svit.sh 573` (pgrep tomt fore start, `FAS A START` loggad en gang).
```
FAS A RESULTAT: passed=3918 failed=0 errors=0 skipped=9
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=3994 failed=0 errors=0 skipped=9
```
passed 3994 > 3930. Inga SVIT STOPP-rader.
- **Svitlogg:** `SVIT MEJL_TRANSPORT=mock`. Fas B-servern startades `KUNDFLODE=1`.
- **Separata testfiler (default-server MEJL_TRANSPORT=mock, 565j ANC-listan + nya 573-filer):**
```
478 passed, 4 skipped, 6 warnings in 538.81s (0:08:58)
```
(`test_cacheversion_519, test_skorsten_bredd_529, test_innervagg_knappar_528b, test_pil_etikett_531, test_sidnamn_532, test_trakt_exempel_533, test_planritning_namnruta_537, test_namnruta_kommun_538, test_kh_kundflode_522, test_pdf_layout_370, test_skorstenshojd_544, test_not_under_nock_496, test_fasad_nvi3000_408, test_mejl_vakt_555, test_tak_fyllning_556, test_skorsten_hojd_559, test_hojdreglage_449, test_output_dir_560, test_db_pool_timeout_560, test_a_matt_562, test_sparr3_utkast_434, test_genomforing_410, test_etiketter_overlapp_362, test_planritning_565, test_innervagg_etikett_361, test_skorsten_bara_nvi_567, test_fasadritning_tva_blad_501, test_rattning_411, test_regelgaranti_434, test_fasad_steg2, test_e2e_prod_194, test_nock_vaderstreck_566, test_fasadritning_aa, test_kommunprofil_571, test_kommunkrav, test_etjanst, test_zip_i_guide_och_mejl, test_mejl_facit, test_pilotkommuner_180, test_kommunnamn_241, test_pilotklart`).
- **KUNDFLODE=1-server (MEJL_TRANSPORT=mock):**
```
45 passed, 6 warnings in 171.63s (0:02:51)
```
(`test_mejl_kund_541, test_mejl_kund_541_playwright, test_mejl_kund_542, test_matpunkt_546, test_amne_548, test_skorsten_nock_475`).

Status: **OK**. Nyckelord: passed.

## AOH — deploy

- **Serverns HEAD fore:** `bc817fc` (= V). OK.
- **Logg-tal (discarding/DB-fel/503 i /api/generate/eldstad):**
```
0
0
0
```
- **df -h /:**
```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   27G  9.0G  75% /
```
9,0 GB ledigt (> 2 GB).
- **Mejlkontroll fore bygget:**
```
KUNDFLODE=1 MEJL_TRANSPORT=rest
CF_EMAIL_TOKEN=finns
```
- **Output-volymer i docker-compose:**
```
docker-compose.yml:7:    volumes:
```
AVVIKELSE: ingen output-rad i `docker-compose.yml` eller `docker-compose.override.yml` (bara `volumes:`-rubriken pa rad 7). Fortsatter per spec (AVVIKELSE, ej STOPP) – aterkommer som 565j, 561c, 536c.
- **Tagg:** `startklart-web:fore573` satt.
- **Deploy:**
```
Updating bc817fc..832b109
Fast-forward
 ...17 files changed, 5076 insertions(+), 496 deletions(-)...
 Container startklart-web-1  Started
832b109

real	0m8.203s
```
HEAD efter = `832b109`.
- **Mejlkontroll efter bygget:**
```
KUNDFLODE=1 MEJL_TRANSPORT=rest
CF_EMAIL_TOKEN=finns
```
- **Python:** `Python 3.12.16`.
- **ls data/regler docs/regler static/img:** oforandrad (7 regel-JSON + `_sparrar`; `docs/regler` 5 filer + `kallor`; `static/img` 1 svg + `takform`).
- **migrate --dry-run:** `Inga okorda migrationer.`
- **ERROR/Traceback 10m:** 0.
- **/health:** 200 inom 1 s (0,68 s).

Status: **OK** (AVVIKELSE: output-volym saknas i compose). Nyckelord: migrations.

## AOI — kontroll efter deploy (requests, inga mejl, ingen webblasare)

e2e-skript `output/e2e_prod_573/kor.py`. BAS `https://startklart.ai`.

- **(a-u)** som 565j. Kort sammandrag: preview Lahall 12:9 Taby cc=3,66; PNG 2480x3506; varmup+generate 200 (10,17 + 4,55 s); 10 `/health`-svar 0,131-0,409 s (alla < 1,5 s); zip 6 filer; fasadritningen 2 A3 (420,00x297,00 mm), F-01/F-02; cc PDF=preview (diff 0,0000). `?v=20261119a`. NVI 3000 `yttermatt_bredd_m=0,224`. Innervagg hoger 0,60 m: planritning har `0,60 m` och `sett framifran`; fasad har `Skorsten 0,22 m`. (h) AVVIKELSE: modeller-API saknar `dop_sha256`/`dop_url`. (i) 400 svensk text. (j) 1,0 m uppfyllt=True; 0,95 m False. (k) AVVIKELSE: `arende.json` saknas. (l) AVVIKELSE: `eld-skorsten-over-nock` borttaget av 567. (m) Lahall fall 2 topp=4,33 nock=4,92 over_tak=1,20. (n) 400 (ej 503). (o) genomforing mot nock: `fall=1 a_matt=1,5 topp=5,73 over_tak=1,0 over_nock=0,81`, fasad `A-matt 1,50 m`, plan `A-01` + `(schematisk)` + inte `Brandavstand`. (p) bort fran nock: `fall=2 over_tak=1,20 topp=3,99`, Not 1 har taklutning 27°. (q) genomforing utanfor: 400 `Genomforingen maste ligga inom byggnaden`. (r) `GET /` har fragan + Ja-knapp `aria-pressed='true'`. (s) utan genomforing: fasad har `Rokkanal (invandig, schematisk)` + `Eldstad`, inte `Skorsten over nock 1,00`. (t) `skorsten_over_nock_m=1,0` ignoreras. (u) `eld-skorsten-over-nock` saknas i index.html.
- **(v)** OK. Lahall utan genomforing: fasad blad 1 `FASAD MOT V\u00c4STER` (Langsida · Skala 1:50), blad 2 `FASAD MOT S\u00d6DER` (Gavel · Skala 1:50); ingen `(A)`, `(B)` eller `vyriktning`. Renderad 120 dpi:
  - `3_Fasadritning_v_sida1.png`: rubrik `FASAD MOT V\u00c4STER` ovan, titelblock `Lahall 12:9 / Taby kommun / F-01 / 1/2 / Langsida mot vaster, nyckelplan`; nyckelplanen nere till hoger med liten karta av fastigheten, norrpil (`N` uppat) och vasterpil (`V` at hoger).
  - `3_Fasadritning_v_sida2.png`: rubrik `FASAD MOT S\u00d6DER` ovan, titelblock `... F-02 / 2/2 / Gavel mot soder, planskiss`; planskiss uppe till hoger med fastigheten, norrpil, vasterpil, soderpil och `Eldstad / skorsten`-symbol inuti huset. Takfotvinkel 27° markerad vid takfoten.
- **(w)** OK. 5 pilotkommuner med testfastigheten (kommun_kod, fastighet, trakt/block/enhet, status, zip-fillista):
```
0115 HACKSTA 1:14   trakt=HACKSTA block=1 enhet=14   -> 200
     zip: 1_Fasadritning.pdf, 2_Planritning.pdf, 3_Situationsplan.pdf, 4_Prestandadeklaration_eldstad.pdf, 5_Prestandadeklaration_skorsten.pdf, 6_Kontrollplan.pdf, kundguide.pdf
0117 MARGRETELUND 13:4   trakt=MARGRETELUND block=13 enhet=4   -> 200
     zip: 1_Planritning.pdf, 2_Fasadritning.pdf, 3_Prestandadeklaration_eldstad.pdf, 4_Prestandadeklaration_skorsten.pdf, 5_Situationsplan.pdf, 6_Kontrollplan.pdf, kundguide.pdf
0160 LAHALL 12:9   trakt=LAHALL block=12 enhet=9   -> 200
     zip: 1_Situationsplan.pdf, 2_Planritning.pdf, 3_Fasadritning.pdf, 4_Prestandadeklaration_eldstad.pdf, 5_Prestandadeklaration_skorsten.pdf, 6_Kontrollplan.pdf, kundguide.pdf
0162 MENJA 6   trakt=MENJA block='' enhet=6   -> 200
     zip: 1_Planritning.pdf, 2_Fasadritning.pdf, 3_Kontrollplan.pdf, 4_Prestandadeklaration_eldstad.pdf, 5_Situationsplan.pdf, 6_Prestandadeklaration_skorsten.pdf, kundguide.pdf
0188 MARUM 8:32   trakt=MARUM block=8 enhet=32   -> 200
     zip: 1_Situationsplan.pdf, 2_Planritning.pdf, 3_Fasadritning.pdf, 4_Prestandadeklaration_eldstad.pdf, 5_Prestandadeklaration_skorsten.pdf, 6_Kontrollplan.pdf, kundguide.pdf
```
Per-kommun placement: 0115 10/10 (huvudbyggnad 20x19 m), ovriga 5/5. 565j sparade inte dessa zip-fillistor, lokalt pa V (bc817fc) inte korda; redovisas har.
- **(x)** OK. `POST /api/generate/eldstad` kommun `0180`:
```
status=422
{"detail":"StartKlart finns i piloten bara for Danderyd, Norrtalje, Taby, Vallentuna och Osteraker."}
```

Status: **OK** (med AVVIKELSE (h), (k), (l) – samma som 565j, aterkommande). Nyckelord: e2e_prod_573.

## AOJ — dokumenten

- STATUS.md: lagt till session 573 overst, flyttat session 560 till `docs/status_arkiv.md` (bevarar 3 senaste). `Nasta` uppdaterad: kundflode `KUNDFLODE=1` nu commit `832b109` sedan 2026-11-20 (session 573). CLAUDE.md: `Produktion kor commit` uppdaterad till `832b109` (var `2ff04bd`).
- `output/korningar/573/rapport.md` (den har filen) + `output/e2e_prod_573/` med `kor.py`, `log.txt`, `resultat.json`, renderade PNG/PDF.

Nyckelord: COMMITS.

## AOK — avslut

- Se nedan.

Nyckelord: granska.

## Forslag

- Output-volym saknas fortfarande i `docker-compose.yml`/`docker-compose.override.yml` pa servern. AVVIKELSE sedan 536c/561c/565j. Sakert fix: lagg till namngiven volym i compose sa `output/`-mappen overlever container-recreate.
- `arende.json` (k) och DoP-`sha256`/`url` i modeller-API (h) aterkommer som AVVIKELSE varje deploy. Antingen lagg till dem eller stryk kontrollerna i e2e-mallen.
- Spec (v) i 573 angav `FASAD MOT \u00d6STER`/`S\u00d6DER` som forvantat, men den verkliga orienteringen for Lahall 12:9 (session 566: vaderstreck ur verklig orientering) ger `FASAD MOT V\u00c4STER` (lagsida) + `FASAD MOT S\u00d6DER` (gavel). Testet accepterar nu valfritt vaderstreck men kraver att blad 1 och 2 har olika vaderstreck och att inga `(A)`/`(B)`/`vyriktning` finns. Specen bor uppdateras till 'FASAD MOT V\u00c4STER' + 'FASAD MOT S\u00d6DER' alternativt skriva om kravet som vaderstreck-neutralt.
- Spec (w) i 573 referar till zip-fillistor som 565j inte sparat – lokalt pa V (bc817fc) inte korda. Nasta deploy bor spara fillistor per kommun i `output/e2e_prod_<session>/` sa jamforelsen blir deterministisk.

## HEAD

- HEAD lokalt (main): `ed078f4`.
- origin/main: `ed078f4`.
- VPS (`ssh root@89.167.47.25 'cd /opt/startklart && git pull'`): `Updating 832b109..ed078f4 Fast-forward` — HEAD pa servern = `ed078f4` (bara docs; ingen rebuild).
