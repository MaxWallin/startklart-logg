# Session 600 — Deploy av samlad 589-599 + natt/svit.sh-vagran

Spec `output/spec/600_deploy_589_599.md` (4598 B). Max 'DEPLOY_GODKAND' 2026-11-22. Serverns HEAD fore = `ebff6aa` (V = raden `VPS` ur 585-rapport, bara docs efter f90089d). Tagg `startklart-web:fore600`. HEAD vid start lokalt = origin/main = `7ed4ec6`.

## ARZ — forkontroll

- **Koen:** OK. `output/ko/588,589,590,591,592,597,599` KLAR; rapportens sista rad `SAMLAT: OK` for 588/589/590/591/592/597/599. `output/ko/593,598` KLAR med rapportens status `Status: **STOPP**` (ersatta av denna, godkanda per spec; 593 avbrots av `test_frontend_kontrakt.py::test_alle_eldstad_params_i_js` som 597 ratte, 598 avbrots av `test_skorsten_nock_475.py::test_playwright_nvi_rad_fylls_med_taktackningen_dator` som 599 ratte).
- **git log V..HEAD (`ebff6aa..7ed4ec6`):**
```
7ed4ec6 Test 475 stabil / NVI-rad (599)
31c2aa2 Kontraktstest: 591 bakatkompatibla montorfalt (597)
e5321be Produktinfo: doktyp produktblad + skordare (592)
65c7ff1 Entreprenor: bara foretagsnamn (591)
488b1fc Fasad: A-matt projicerat per fasad (590)
ec7fbd0 Fasadvarningen visar varfor (589)
7034fee Natt: svit.sh vagrar vid KUNDFLODE=1-server (587)
```
7 commits, alla tillhor 587 (natt), 589, 590, 591, 592, 597 eller 599. Inga docs-commits.
- **git diff --stat V..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/:**
```
 migrations/006_doktyp_produktblad.sql | 10 ++++++++++
 1 file changed, 10 insertions(+)
```
Exakt `migrations/006_doktyp_produktblad.sql` (ny), som spec vantar. Spec sager kors INTE i denna session.
- **Auto-migrationskontroll:** `grep migrate` i `Dockerfile` (ingen trafftext) och `startklart/server.py:48` (bara `_log.error('OKORDA MIGRATIONER ...')`). Ingen auto-migration vid start.
- **git stash list:**
```
(tomt)
```
- **Sviten:** `bash scripts/svit.sh 600` (en gang; `FAS A START`-rad loggad en gang per grep).
```
FAS A RESULTAT: passed=4041 failed=0 errors=0 skipped=9
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4117 failed=0 errors=0 skipped=9
```
passed 4117 > 3930, failed=0. STOPP-regeln uppfylls (failed == 0). Svitlogg `SVIT MEJL_TRANSPORT=mock`.
- **Separata icke-kundflodestester (default-server, MEJL_TRANSPORT=mock; 585 APX-listan + nya 600-filer `test_frontend_kontrakt, test_fasadvarning_varfor_589, test_fasad_a_matt_590, test_entreprenor_bara_namn_591, test_montor_tilluft, test_max_justeringar_273`):**
```
809 passed, 4 skipped, 24 warnings in 350.56s (0:05:50)
```
- **Seriella kundflodesfiler med KUNDFLODE=1-server (`test_skorsten_nock_475.py, test_kundflode_falt.py, test_kundflode_installator.py`):**
```
20 passed, 1 warning in 60.60s (0:01:00)
```

Status: **OK**. Nyckelord: passed.

## ASA — deploy

- **Serverns HEAD fore:** `ebff6aa` (= V). OK.
- **Logg-tal (discarding/DB-fel/503 i /api/generate/eldstad):**
```
0
0
0
```
- **df -h /:**
```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   28G  8.2G  78% /
```
8,2 GB ledigt (> 2 GB).
- **Mejlkontroll fore bygget:**
```
KUNDFLODE=1 MEJL_TRANSPORT=rest
CF_EMAIL_TOKEN=finns
```
- **Output-volymer i docker-compose:**
```
docker-compose.yml:7:    volumes:
```
AVVIKELSE (aterkommande sedan 536c): ingen `output`-rad i `docker-compose.yml` eller `docker-compose.override.yml` (bara `volumes:`-rubriken). Fortsatter per spec.
- **Tagg:** `startklart-web:fore600` satt.
- **Deploy (`git pull && docker compose up -d --build`):**
```
Updating ebff6aa..7ed4ec6
Fast-forward
 24 files changed, 1111 insertions(+), 186 deletions(-)
 create mode 100644 migrations/006_doktyp_produktblad.sql
 create mode 100644 scripts/korningar/590_render.py
 create mode 100644 scripts/skorda_produktinfo.py
 create mode 100644 tests/test_entreprenor_bara_namn_591.py
 create mode 100644 tests/test_fasad_a_matt_590.py
 create mode 100644 tests/test_fasadvarning_varfor_589.py
 create mode 100644 tests/test_migration_produktblad_592.py
 create mode 100644 tests/test_skorda_produktinfo_592.py
 Container startklart-web-1  Recreated
 Container startklart-web-1  Started

real	0m9.045s
7ed4ec6
```
HEAD efter = `7ed4ec6`.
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
(oforandrat mot 585).
- **migrate --dry-run:**
```
Okorda migrationer (1):
  006_doktyp_produktblad.sql
```
Vantat; kors INTE i denna session (spec).
- **ERROR/Traceback 10m:**
```
1
```
AVVIKELSE (585 hade 0). Bara raknat, inte oppnat per spec "Fel: redovisa, ratta inte".
- **/health:** `HTTP 200 tid 0.623700s` inom femminuters fristen.

Status: **OK** (AVVIKELSE: output-volym saknas i compose, aterkommande; ERROR/Traceback 10m = 1 - inte oppnad). Nyckelord: migrations.

## ASB — kontroll efter deploy (requests, inga mejl, ingen webblasare)

`output/e2e_prod_600/kor.py` (requests). Cacheversionen lases ur `main:s static/index.html` (ingen hardkodning).

- **(a-ab) OK** som 585 (undantag (h)/(k)/(l) AVVIKELSE som aterkommer).
  - **(a)** preview Lahall cc=3,66; PNG 2480x3506; varmup+generate 200; 9 /health-svar alla < 0,41 s; zip 6 filer; fasadritningen 2 A3; cc PDF=preview (diff 0,0000).
  - **(e)** `?v=20261122b` overensstammer mellan server och lokal.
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
  - **(r)** Fraga `Går skorstenen rakt upp ovanför eldstaden?` + Ja-knapp `aria-pressed='true'`.
  - **(s)** utan genomforing: fasad har `Rökkanal (invändig, schematisk)` + `Eldstad`, inte `Skorsten över nock 1,00`.
  - **(t)** `skorsten_over_nock_m=1,0` ignoreras.
  - **(u)** `eld-skorsten-over-nock` saknas i index.html.
  - **(v)** Lahall utan genomforing: fasad blad 1 `FASAD MOT VÄSTER` (Langsida), blad 2 `FASAD MOT SÖDER` (Gavel); ingen (A)/(B)/vyriktning.
  - **(w)** 5 gamla pilotkommuner alla `status=200`.
  - **(x)** `0180`: `status=422` `{"detail":"StartKlart finns i piloten bara för Danderyd, Järfälla, Lidingö, Norrtälje, Sollentuna, Täby, Vallentuna och Österåker."}`.
  - **(y)** 3 nya pilotkommuner alla `status=200`; 0186 rubrik `skala 1:125` = namnruta `1:125 (A3)`.
  - **(z)** `?v=20261122b` + 8 PILOTKOMMUNER.
  - **(aa)** index.html har `eldp3g`, `eld-canvas-g`, `eld-rakt-ovanfor` och fragan; `?v=20261122b` lika.
  - **(ab)** `0160 LAHALL 12:9` placement=6.2/2.5 genomforing=7.7/2.5: `status=200 tid=4,73s`, zip 7 filer; fasad blad 1 renderat.

- **(ac) OK.** GET /: `index.html` har `eld-skorsten-motivering` och `eld-befintlig-motivering`; entreprenor har `eld-montor-firma` men INTE `eld-montor-orgnr`/`eld-montor-namn`/`eld-montor-telefon`/`eld-montor-epost`; `?v=20261122b` overensstammer med lokal `static/index.html`.

- **(ad) OK.** POST `/api/eldstad/fasad_forhandsvisning` 0160 LAHALL 12:9 sadeltak 27 grader: `meta.nvi_fall=2`, `meta.motivering='Taket lutar 27 grader (mer än 25 grader), därför måste mynningen nå minst 1,2 m över taktäckningen (2,3 m horisontellt x tan 27) (NVI 3000 fall 2).'` innehaller `NVI 3000 fall 2`.

- **(ae) OK.** generate 200 for 0160 LAHALL 12:9 placement=6.2/2.5 genomforing=7.7/2.5 med `montor_orgnr=556600-0600AE`, `montor_namn=AE Montor Testperson`, `montor_telefon=070-600-0600`, `montor_epost=ae-test-600@example.invalid`: inget av vardena forekommer i nagon fil i zip (7 filer: PDF-text + json/txt). Fasad blad 1 renderad 120 dpi (`3_Fasadritning_ae_sida1.png`): `FASAD MOT ÖSTER` (Langsida · 1:50); A-mattets etikett vid linjen = `0,29 m` (projicerad linjelangd pa langsida-fasaden, 590), medan anmarkningen anger `A-mått 1,50 m (horisontellt avstand eldstad–skorsten i plan)` = plan-avstandet. Etiketten `0,29 m` != plan-avstandet `1,50 m`, dvs 590-fixen ar i effekt. Bildkontroll via Read bekraftar.

Status: **OK** (med AVVIKELSE (h), (k), (l) som 585, aterkommande). Nyckelord: e2e_prod_600.

## ASC — dokumenten

- STATUS.md: lagt till session 600 overst, flyttat session 573 till `docs/status_arkiv.md`. `Nasta` uppdaterad: kundflode `KUNDFLODE=1` nu commit `7ed4ec6` sedan 2026-11-22 (session 600). `Tidigare deploys`-raden trunkerad till kort lista, resten pekas via `docs/status_arkiv.md`. CLAUDE.md: `Produktion kor commit` uppdaterad till `7ed4ec6` (var `f90089d`), noterar att migrationen `006_doktyp_produktblad.sql` vantar okord.
- `output/korningar/600/rapport.md` (den har filen) + `output/e2e_prod_600/` med `kor.py`, `log.txt`, `resultat.json`, `fillistor.json`, renderade PNG/PDF (inkl. `3_Fasadritning_ae_sida1.png`, `3_Fasadritning_ab_sida1.png`).
- Docs-commit (samlad) planeras heta `docs: uppdatera CLAUDE.md och STATUS.md`.

Nyckelord: COMMITS.

## ASD — avslut

- `scripts/granska.py --session 600 --bas V=ebff6aa` korning se nedan.

Nyckelord: granska.

## Forslag

- Output-volym saknas fortfarande i `docker-compose.yml`/`docker-compose.override.yml` pa servern (AVVIKELSE sedan 536c/561c/565j/573/579/585). Lagg till namngiven volym i compose sa `output/`-mappen overlever container-recreate.
- Migrationen `006_doktyp_produktblad.sql` ar nu deployad som kod men okord mot Neon. Nasta sessions deploy bor koras med kommando for migration (eller sarskild spec).
- ERROR/Traceback 10m = 1 (var 0 i 585). Orsaken inte oppnad per spec; lagg till en ASA-rad for att visa de forsta 3 raderna sa att felen kan foljas upp i nasta deploy.
- Specens STOPP-regel ("passed >= 3930 OCH ...") avser summa over faserna, men prompten namner ocksa separat omkorning av fail-test; nasta deploy-spec bor referera till 598's forslag: "failed == 0 ELLER (failed == 1 och namn == test_etiketter_overlapp_362)" sa att tolkningen inte behover goras i rapporten.
- 591 tog bort `eld-montor-orgnr/namn/telefon/epost`-faltena, 597 la in bakatkompatibilitet i kontraktstestet. Nasta sessions test bor granska `static/index.html` for kvarvarande referenser till de borttagna id:na ocksa i JS, sa att UI och tester ar koharenta.
- Cacheversionen las i 585-mallen hardkodat (`20261121[a-z]`-regex); 600-mallen lases nu ur `main:s static/index.html` dynamiskt. Rekommendation: anvand samma mall framover for att undvika regex-bump per deploy.

## HEAD

- HEAD lokalt (main): `ae3138f` (`ae3138f59cf400272eee0b575a96b620bb3deb27`) efter docs-commit.
- origin/main: `ae3138f` efter push.
- VPS: ASC `git pull` utdata `Updating 7ed4ec6..ae3138f  Fast-forward  CLAUDE.md|2 STATUS.md|33 docs/status_arkiv.md|14  3 files changed, 31 insertions(+), 18 deletions(-)` → serverns HEAD = `ae3138f` efter docs-pullen (f90089d → 7ed4ec6 vid deploy, sedan ae3138f vid docs-pull).
