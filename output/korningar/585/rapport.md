# Session 585 — Deploy av samlad 577-584 (genomforing i tak som eget steg, sex steg i kundflodet, stegmatare pa mobil, testrattningar + natt/2026-11-21 e2e_prod --befintlig-hojd + PID-las i svit.sh)

Spec `output/spec/585_deploy_577_584.md` (3411 B). Max 'DEPLOY_GODKAND' 2026-11-21. Serverns HEAD fore = `1bd74fc` (V = raden `VPS` ur 579-rapport, bara docs efter e25eb69), tagg `startklart-web:fore585`. HEAD vid start lokalt = origin/main = `f90089d`.

## APX — forkontroll

- **Koen:** OK. `output/ko/577,581,583` KLAR; `output/ko/580,582,584` KLAR. Rapportens sista rad: 577/581/583 `SAMLAT: OK`; 580/582/584 `SAMLAT: STOPP` (slutforda i 581-584, godkanda per spec).
- **git log V..HEAD:**
```
f90089d Svitfel efter genomforingssteget, del 2 (584)
694944f Svitfel efter genomforingssteget, del 1 (583)
0b24f7c Tester via genomforingssteget, stegmatarens etiketter pa mobil (582)
3d23578 Stegmatare: fasadsteget som fore 580, tester sex steg (581)
7a1d2ba Genomforingssteget: numrering, bredd, valt lage, gummiband (580)
18eb61a Genomforing i tak som eget steg (577)
2cc3c85 Merge remote-tracking branch 'origin/natt/2026-11-21'
f01e717 Natt: PID-las i svit.sh (576)
9b59486 Natt: e2e_prod --befintlig-hojd manuellt (576, ersatter 564/570)
```
Alla 9 commits tillhor 577, 580, 581, 582, 583, 584, natt/2026-11-21 (576) eller merge. Inga docs-commits.
- **git diff --stat V..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/:**
```
(tomt)
```
- **Sviten:** `bash scripts/svit.sh 585` (pgrep tomt fore start, `FAS A START` loggad en gang). Ingen server lyssnade pa 8000 innan starten.
```
FAS A RESULTAT: passed=4012 failed=0 errors=0 skipped=9
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4088 failed=0 errors=0 skipped=9
```
passed 4088 > 3930. Inga SVIT STOPP-rader. Fas A: `4012 passed, 9 skipped, 51 warnings in 1520.13s (0:25:20)`. Fas B1: `74 passed, 22 warnings in 121.07s (0:02:01)`. Fas B2: `2 passed in 9.28s`. Ingen `FAS A START`-rad upprepad (grep: 1 traff). svit.sh exporterade `MEJL_TRANSPORT=mock` fore pytest (loggraden `SVIT MEJL_TRANSPORT=mock` skrivs av svit.sh:38 men var inte synlig i stdout-loggen pa grund av redirect-ordningen; fas B startar server med `KUNDFLODE=1`).
- **Separata icke-kundflodestester (default-server MEJL_TRANSPORT=mock, 579-listan + nya 585-filer `test_genomforing_steg_577, test_stegmatare_rokkanal, test_justeringar_376, test_rattning_425, test_frontend_eldstad_behavior, test_frontend_pilot_j4, test_frontend_klick, test_svit_sh_400`):**
```
739 passed, 4 skipped, 24 warnings in 335.65s (0:05:35)
```
- **Seriell kundflodesfil `test_skorsten_nock_475.py` med KUNDFLODE=1-server:**
```
3 passed in 53.69s
```

Status: **OK**. Nyckelord: passed.

## APY — deploy

- **Serverns HEAD fore:** `1bd74fc` (= V). OK.
- **Logg-tal (discarding/DB-fel/503 i /api/generate/eldstad):**
```
0
0
0
```
- **df -h /:**
```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   28G  8.3G  77% /
```
8,3 GB ledigt (> 2 GB).
- **Mejlkontroll fore bygget:**
```
KUNDFLODE=1 MEJL_TRANSPORT=rest
CF_EMAIL_TOKEN=finns
```
- **Output-volymer i docker-compose:**
```
docker-compose.yml:7:    volumes:
```
AVVIKELSE (aterkommande fran 536c/561c/565j/573/579): ingen output-rad i `docker-compose.yml` eller `docker-compose.override.yml` (bara `volumes:`-rubriken). Fortsatter per spec (AVVIKELSE, ej STOPP).
- **Tagg:** `startklart-web:fore585` satt.
- **Deploy:**
```
Updating 1bd74fc..f90089d
Fast-forward
 ...15 files changed, 1007 insertions(+), 119 deletions(-)...
 Container startklart-web-1  Recreated
 Container startklart-web-1  Started
f90089d

real	0m8.054s
```
HEAD efter = `f90089d`.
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
(oforandrad mot 579).
- **migrate --dry-run:** `Inga okorda migrationer.`
- **ERROR/Traceback 10m:** 0.
- **/health:** 200 inom 1 s (0 s).

Status: **OK** (AVVIKELSE: output-volym saknas i compose, aterkommande). Nyckelord: migrations.

## APZ — kontroll efter deploy (requests, inga mejl, ingen webblasare)

`output/e2e_prod_585/kor.py`. BAS `https://startklart.ai`.

- **(a-u) OK** som 579/573/565j (undantag (h)/(k)/(l) AVVIKELSE som aterkommer).
  - **(a)** preview Lahall cc=0,802; PNG 2480x3506; varmup+generate 200; 6 /health-svar alla < 1,5 s; zip 6 filer; fasadritningen 2 A3; cc PDF=preview (diff 0,0000).
  - **(e)** `?v=20261121e` overensstammer mellan server och lokal.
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
  - **(p)** bort fran nock: `fall=2 over_tak=1,20 topp=3,99`; Not 1 har `taklutning 27°`.
  - **(q)** 400 `Genomföringen måste ligga inom byggnaden`.
  - **(r)** Fraga `Går skorstenen rakt upp ovanför eldstaden?` + Ja-knapp `aria-pressed='true'`. (Texten uppdaterad av 577 fran `Går skorstenen genom taket rakt ovanför eldstaden?`.)
  - **(s)** utan genomforing: fasad har `Rökkanal (invändig, schematisk)` + `Eldstad`, inte `Skorsten över nock 1,00`.
  - **(t)** `skorsten_over_nock_m=1,0` ignoreras.
  - **(u)** `eld-skorsten-over-nock` saknas i index.html.

- **(v) OK.** Lahall utan genomforing: fasad blad 1 `FASAD MOT VÄSTER` (Langsida · 1:50), blad 2 `FASAD MOT SÖDER` (Gavel · 1:50); ingen (A)/(B)/vyriktning.

- **(w) OK.** 5 gamla pilotkommuner alla `status=200`, zip-fillistor sparade i `output/e2e_prod_585/fillistor.json` (identiska med 579/573 AOI (w)).

- **(x) OK.** `POST /api/generate/eldstad` kommun `0180`:
```
status=422
{"detail":"StartKlart finns i piloten bara för Danderyd, Järfälla, Lidingö, Norrtälje, Sollentuna, Täby, Vallentuna och Österåker."}
```

- **(y) OK.** 3 nya pilotkommuner alla `status=200`: 0163 EREMITEN 20 (Sollentuna), 0123 VIKSJÖ 5:43 (Järfälla), 0186 JÄRVEN 3 (Lidingö). 0186 planritning rubrik `skala 1:125` = namnruta `1:125 (A3)`.

- **(z) OK.** GET /: `eldstad.js` saknar `#FF4444`; `index.html` laddar `eldstad.js?v=20261121e` (ny bump efter 578:s `20261121a`); `PILOTKOMMUNER` = 8 alternativ.

- **(aa) OK.** GET /:
  - `index.html` har `eldp3g`, `eld-canvas-g`, `eld-rakt-ovanfor` och texten `Går skorstenen rakt upp ovanför eldstaden?`.
  - Alla `?v=`-varden pa servern lika (`20261121e`) och = lokalt varde i `static/index.html`.

- **(ab) OK.** generate 200 for `0160 LAHALL 12:9` med `placement_x=6.2 placement_y=2.5 genomforing_x=7.7 genomforing_y=2.5` (1,5 m horisontellt fran eldstaden), `tid=4,51s`:
```
zip: ['1_Situationsplan.pdf', '2_Planritning.pdf', '3_Fasadritning.pdf', '4_Prestandadeklaration_eldstad.pdf', '5_Prestandadeklaration_skorsten.pdf', '6_Kontrollplan.pdf', 'kundguide.pdf']
```
Fasad blad 1 renderad 120 dpi (`3_Fasadritning_ab_sida1.png`): rubrik `FASAD MOT ÖSTER` (Langsida · Skala 1:50). Eldstaden star som dashed rektangel vid markplan vanster om mitten (±0,00). Rokkanalen (streckad linje med texten `Rökkanal (invändig, schematisk)`) startar vid eldstadens topp, svanger mjukt uppat-hoger i en S-kurva, och gar ut genom taket vid genomforingen 1,50 m horisontellt till hoger om eldstaden (`A-mått 1,50 m`). Skorsten (vit rektangel, `Skorsten 0,25 m`) star pa taket strax till hoger om genomforingen; `Skorstens topp 5,33 m` och `Skorsten över nock 0,41 m`. Nock 4,92 m, takfot 2,70 m. Anmarkningar: `Krav enligt NVI 3000 (fall 1): minst 1,2 m över taktäckningen, minst 0,4 m över nock. Avstånd cc skorsten–nock 1,68 m. A-mått 1,50 m (horisontellt avstånd eldstad–skorsten). Streckad linje = invändig rökkanal, schematiskt ritad. Verklig dragning bestäms av installatören enligt tillverkarens monteringsanvisning.` Nyckelplan nere till hoger med N-pil upp och O-pil hoger. Namnruta: `Lahäll 12:9 / Täby kommun / Långsida mot öster, nyckelplan / 1:50 (A3) / 2026-11-21 / F-01 / 1/2 / För anmälan`.

Status: **OK** (med AVVIKELSE (h), (k), (l) – samma som 579/565j, aterkommande). Nyckelord: e2e_prod_585.

## AQA — dokumenten

- STATUS.md: lagt till session 585 overst, flyttat session 565j till `docs/status_arkiv.md` (bevarar 3 senaste). `Nasta` uppdaterad: kundflode `KUNDFLODE=1` nu commit `f90089d` sedan 2026-11-21 (session 585). CLAUDE.md: `Produktion kor commit` uppdaterad till `f90089d` (var `e25eb69`).
- `output/korningar/585/rapport.md` (den har filen) + `output/e2e_prod_585/` med `kor.py`, `log.txt`, `resultat.json`, `fillistor.json`, renderade PNG/PDF (inkl. `3_Fasadritning_ab_sida1.png`).

Nyckelord: COMMITS.

## AQB — avslut

- `scripts/granska.py --session 585 --bas V=1bd74fc` korning se nedan.

Nyckelord: granska.

## Forslag

- Output-volym saknas fortfarande i `docker-compose.yml`/`docker-compose.override.yml` pa servern. AVVIKELSE sedan 536c/561c/565j/573/579. Sakert fix: lagg till namngiven volym i compose sa `output/`-mappen overlever container-recreate.
- `arende.json` (k) och DoP-`sha256`/`url` i modeller-API (h) aterkommer som AVVIKELSE varje deploy. Antingen lagg till dem eller stryk kontrollerna i e2e-mallen.
- (r)-fragan andrades av 577 utan att nagon uppdaterade `output/e2e_prod_*/kor.py`-mallen; detta fick kor.py att falla pa (r) innan jag rattade till `Går skorstenen rakt upp ovanför eldstaden?`. Overvag att plocka fragetexten ur `static/index.html` dynamiskt i mallen, eller bumpa `kor.py`-versionen nar fragan andras.
- Cacheversionen var `20261121e` i produktion (sex bumpar sedan 578:s `20261121a`). 579-mallen hade hardkodad `== '20261121a'`; jag bytte till regex `20261121[a-z]`. Overvag att alltid lasa versionen ur lokalt `static/index.html` istallet for att hardkoda.
- Svitlogg-raden `SVIT MEJL_TRANSPORT=mock` (svit.sh:38) hamnade inte i `/tmp/svit_585.log` pa grund av race med nohup:s trunkerande `>` redirect. Skriv `svit.sh` sa att raden skrivs via append med explicit flush fore nohup-anropet, eller lagg raden i den inre nohup-process-outputen.

## HEAD

- HEAD lokalt (main): `f90089d4ef52566b4db2d163161a2a0b5d675576` (fore docs-commit).
- origin/main: `f90089d4ef52566b4db2d163161a2a0b5d675576` (fore push).
- VPS: HEAD pa servern = `f90089d` efter deploy; AQA git pull nedan (efter docs-push).
