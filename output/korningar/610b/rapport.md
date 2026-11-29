# Session 610b — Deploy av samlad 594-609b

Spec: `output/spec/610b_deploy_594_609b.md` (6650 B). Max DEPLOY_GODKAND i chatten.
Lokal HEAD vid start: `c9f9202`. Serverns HEAD fore: `ae3138f` (V).

## ATV — forkontroll

Status: **OK**. Nyckelord: passed.

Koen 609b KLAR + sista raden SAMLAT: OK. 609 STOPP by design (ATL flyttad till 609b per spec).

```
KLAR
KOR
PAGAR
fortsatt.md
prompt.md
```

```
- git branch --show-current: `main`
- git status: rent (inga utestaende andringar)
- VPS ej kontrollerad.

SAMLAT: OK
```

`git log --oneline ae3138f..HEAD` (12 commits, bara 594-609b eller docs):
```
c9f9202 Regelgaranti: NVI 3000-text kand forekomst (609b)
074f5ce Rivningsguide: officiellt kommunnamn (609)
47e10f5 Svit gron efter 594-603 (608)
812438e docs: uppdatera CLAUDE.md och STATUS.md
49e740e Produktblad: kallor + lokal modellmatchning (594)
fadc208 Planritning: rotera vid strikt skala (602c)
70daf3f Lulea planritning 1:100 (602b)
e09278a Sparrhook: tillatna testandringar, stada dod kod (603)
c9d9427 Kommunspecifika handlingar (602)
54b60f7 Kommunprofil Lulea 2580 (596)
47e32d3 Officiellt kommunnamn + Ostersund bilder (595b)
1068d8b Kommunprofil Ostersund 2380 (595)
```

`git diff --stat ae3138f..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/` (bara 603 + 609b):
```
 data/regler/_sparrar/kanda_forekomster.json | 14 +++++-
 scripts/hooks/sparra_kommando.py            | 71 ++++++++++++++++++++++++++++-
 2 files changed, 82 insertions(+), 3 deletions(-)
```

`grep migrate` i `Dockerfile`/`startklart/server.py`: ingen auto-korning (server.py:48 loggar bara okorda via lifespan).

`git stash list`: tom.

`bash scripts/svit.sh 610b` (EXAKT EN GANG, nohup & disown + sleep):
```
4147 passed, 10 skipped, 51 warnings in 1554.03s (0:25:54)
FAS A RESULTAT: passed=4147 failed=0 errors=0 skipped=10
74 passed, 22 warnings in 118.72s (0:01:58)
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
2 passed in 9.32s
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4223 failed=0 errors=0 skipped=10
```
passed=4223 > 3930. `FAS A START` loggad 1 gang.

Separata icke-kundflodestester (default-server, mock; 585 APX-listan + nya 610b-filer):
```
438 passed, 1 skipped, 6 warnings in 218.55s (0:03:38)
```

Seriella kundflodesfiler med KUNDFLODE=1-server (`test_innervagg_knappar_528b, test_genomforing_steg_577, test_stegmatare_rokkanal, test_justeringar_376, test_rattning_425, test_skorsten_nock_475, test_entreprenor_bara_namn_591, test_kundflode_falt, test_kundflode_installator, test_max_justeringar_273`):
```
73 passed, 6 warnings in 433.55s (0:07:13)
```

## ATW — deploy

Status: **OK** (AVVIKELSE: ingen `output`-rad i `docker-compose.override.yml`, aterkommande sedan 536c). Nyckelord: migrations.

Serverns HEAD fore = `ae3138f` (matchar V).

Logg-tal (discarding/DB-fel/503 for `/api/generate/eldstad`):
```
0
0
0
```

`df -h /`:
```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   28G  8.0G  78% /
```
8,0 GB ledigt (> 2 GB).

Env fore bygget:
```
KUNDFLODE=1 MEJL_TRANSPORT=rest
CF_EMAIL_TOKEN=finns
```

Output-volymer i docker-compose:
```
docker-compose.yml:7:    volumes:
```
AVVIKELSE (aterkommande sedan 536c): ingen `output`-rad i docker-compose.

Tagg `startklart-web:fore610b` satt.

`git pull && docker compose up -d --build`: FF `ae3138f..c9f9202` (61 filer, 3282+/174-):
```
Updating ae3138f..c9f9202
Fast-forward
 ... 61 files changed, 3282 insertions(+), 174 deletions(-) ...
 Container startklart-web-1  Recreate
 Container startklart-web-1  Recreated
 Container startklart-web-1  Starting
c9f9202
 Container startklart-web-1  Started

real	0m8.646s
```
HEAD efter = `c9f9202`.

Env efter bygget:
```
KUNDFLODE=1 MEJL_TRANSPORT=rest
CF_EMAIL_TOKEN=finns
```

Python i container: `Python 3.12.16`.

`ls data/regler docs/regler static/img`:
```
data/regler:
_sparrar
kontrollplan_eldstad.json
pbf_6_1_anmalan_eldstad.json
pbf_6_1_anmalan_rivning.json
pbl_9_34_grans.json
rivningsregler.json
skorsten_genomforing.json
skorstenshojd_nvi3000.json

docs/regler:
kallor
kontrollplan_akersberga_foto_2026-11-05.jpg
kontrollplan_eldstad_akersberga.md
nvi3000_skorstenshojd_foto_2026-11-05.jpg
skorsten_genomforing.md
skorstenshojd_nvi3000.md

static/img:
skorstenshojd_branschstandard.svg
takform
```

`migrate.py --dry-run`:
```
Okorda migrationer (1):
  006_doktyp_produktblad.sql
```
(vantat, kors INTE i denna session; uppflyttad fran 600.)

ERROR/Traceback 10m efter bygget: `1` (raknat per spec; "Fel: redovisa, ratta inte"). Spec ATW-raden visar grep -c; de forsta tre raderna lastes inte (ordagrant-regeln). 600 hade ocksa 1.

## ATX — kontroll efter deploy

Status: **OK** ((h), (k), (l) AVVIKELSE som i 585). Nyckelord: e2e_prod_610b.

`output/e2e_prod_610b/kor.py` (requests, cacheversion dynamisk ur `main:s static/index.html` = `20261122e`).

(a)-(ab) som 585, samma resultat (samma kanda AVVIKELSE h/k/l):
- (a) preview + generate 0160 LAHALL 12:9: `preview avstand_cc_nock_m = 1.675`, PDF 2 sidor A3 (420x297 mm), cc-diff 0.005 m.
- (c) /health polling under generate: alla < 1,5 s.
- (f) NVI 3000 yttermatt_bredd_m = 0.224.
- (g) planritning har `PLANRITNING`, `A-01`, `Taby kommun`, `0,60 m`, `sett framifran`.
- (h) AVVIKELSE: inget `dop_sha256`/`dop_url` i modeller-API (kant fran 585).
- (k) AVVIKELSE: `arende.json` saknas i zip (kant fran 585).
- (l) AVVIKELSE: faltet `eld-skorsten-over-nock` borttaget av 567 (kant fran 585).
- (m) Lahall fall 2: `topp=4.33 nock=4.92 over_tak=1.20`.
- (o) genomforing mot nock: `fall=1 a_matt=1.5 topp=5.73 != nock+1,0=5.92`.
- (p) genomforing bort fran nock: `fall=2 over_tak=1.20` Not 1 har lutning.
- (q) genomforing utanfor byggnaden: `400 "Genomföringen måste ligga inom byggnaden"`.
- (v) 0160 LAHALL fasad: blad 1 `FASAD MOT VÄSTER`, blad 2 `FASAD MOT SÖDER`.
- (w) 5 pilotkommuner (0115, 0117, 0160, 0162, 0188) alla `status=200`.
- (x) 0180: `status=422` med 10-kommunerlistan.
- (y) 0163, 0123, 0186 alla `status=200`, 0186 rubrik_skala `1:125` = namnruta `1:125 (A3)`.
- (z) cacheversion `20261122e` lika mellan server och lokal `static/index.html`; PILOTKOMMUNER har 10 alternativ.
- (aa) `index.html` har `eldp3g`, `eld-canvas-g`, `eld-rakt-ovanfor` och fragan.
- (ab) `0160 LAHALL 12:9` placement `6.2/2.5` genomforing `7.7/2.5`: zip 7 filer, fasad blad 1+2 renderade 120 dpi.

(ac) GET /: `index.html` har id `eld-skorsten-motivering` och `eld-befintlig-motivering`; entreprenor har `eld-montor-firma` men INTE `eld-montor-orgnr`/`eld-montor-namn`/`eld-montor-telefon`/`eld-montor-epost`.

(ad) POST `/api/eldstad/fasad_forhandsvisning` 0160 LAHALL 12:9 sadeltak 27 grader: motivering innehaller `NVI 3000 fall 2`:
```
Taket lutar 27 grader (mer än 25 grader), därför måste mynningen nå minst 1,2 m över taktäckningen (2,3 m horisontellt x tan 27) (NVI 3000 fall 2).
```

(ae) generate 200 for 0160 LAHALL 12:9 med `montor_orgnr=AE610B-ORGNR-999`, `montor_namn=AE610B-NAMN-ZZZ`, `montor_telefon=AE610B-TEL-000`, `montor_epost=ae610b-epost@exempel-610b.test`: inget av vardena forekommer i nagon fil i zip (7 filer). Fasad blad 1 renderad 120 dpi (`3_Fasadritning_ae_sida1.png`, oppnad med Read): `FASAD MOT ÖSTER` (Langsida · 1:50); A-mattets etikett vid linjen = `A-mått 0,29 m` (projicerad linjelangd), anmarkning = `A-mått 1,50 m (horisontellt avstånd eldstad–skorsten i plan)`. Alla A-matt-forekomster i PDF: `['0,29', '1,50', '1,47', '1,50']`.

(af) generate 200 i produktion:
- `2380 MASEN 6` placement `5.0/5.0`: zip `['1_Planritning.pdf', '2_Fasadritning.pdf', '3_Situationsplan.pdf', '4_Prestandadeklaration_eldstad.pdf', '5_Prestandadeklaration_skorsten.pdf', 'kundguide.pdf']` (inget `6_Kontrollplan.pdf`). Kundguide namner `Östersunds kommun`. Fasad blad 1 renderad 120 dpi (`3_Fasadritning_2380_sida1.png`, oppnad): `FASAD MOT SYDVÄST` (Langsida · 1:100), namnruta `Måsen 6 / Östersunds kommun / 1:100 (A3)`. Planritning (`2_Planritning_2380_sida1.png`, oppnad): `Planritning – Eldstad (skala 1:100) / Östersund Måsen 6`, namnruta `Måsen 6 / Östersunds kommun / 1:100 (A3)`.
- `2580 ERSNAS 18:22` placement `14.0/15.0`: zip `['1_Planritning.pdf', '2_Fasadritning.pdf', '3_Prestandadeklaration_eldstad.pdf', '4_Prestandadeklaration_skorsten.pdf', 'kundguide.pdf']` (inget kontrollplan, inget situationsplan). Kundguide `Luleå kommun · Ersnäs 18:22` + `ERSNÄS 18:22 (versaler)`. Fasad blad 1 renderad 120 dpi (`3_Fasadritning_2580_sida1.png`, oppnad): `FASAD MOT SYDVÄST` (Langsida · 1:100), namnruta `Ersnäs 18:22 / Luleå kommun / 1:100 (A3)`. Planritning (`2_Planritning_2580_sida1.png`, oppnad): `Planritning – Eldstad (skala 1:100) / Luleå Ersnäs 18:22`, namnruta `Ersnäs 18:22 / Luleå kommun / 1:100 (A3)`.
- 0160 LAHALL har kontrollplan kvar (7 filer med `6_Kontrollplan.pdf`).

(ag) 0180: `status=422` med:
```
StartKlart finns i piloten bara för Danderyd, Järfälla, Lidingö, Luleå, Norrtälje, Sollentuna, Täby, Vallentuna, Östersund och Österåker.
```
Alla 10 kommunerna listade. 0186 JÄRVEN 3 fasad blad 1 har namnruta med `Lidingö stad`.

(ah) rivningens kundguide for 0162 MENJA 6: **EJ KORD**. `/api/generate/rivning` svarar `HTTP 405` i produktion (ingen endpoint for isolerat rivningspaket utan mejlflode). Per spec icke-krav.

Fillistor sparade i `output/e2e_prod_610b/fillistor.json`.

## ATY — dokumenten

Status: **OK**. Nyckelord: COMMITS.

`CLAUDE.md`: hashen pa raden `Produktion kör commit` uppdaterad till `c9f9202 sedan 2026-11-23 (session 610b)`. `STATUS.md`: session 610b overst med rapport, 604 och 600 kvar som nast-senaste, 594-609b markeras deployade. 585 flyttad till `docs/status_arkiv.md` (overst, innan 579). Docs-storlek OK (STATUS 17822 B < 20000, CLAUDE 8675 B < 30000).

```
[main bd34168] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 46 insertions(+), 27 deletions(-)
```

```
To https://github.com/MaxWallin/StartKlart.git
   c9f9202..bd34168  main -> main
```

Server `git pull`:
```
Updating c9f9202..bd34168
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 43 +++++++++++++++++--------------------------
 docs/status_arkiv.md | 28 ++++++++++++++++++++++++++++
 3 files changed, 46 insertions(+), 27 deletions(-)
From https://github.com/MaxWallin/StartKlart
   c9f9202..bd34168  main       -> origin/main
```

## ATZ — avslut

Status: **OK**. Nyckelord: granska.

`python3 scripts/pilotklart.py`: `Totalt: 5/10 PASS` (2380/2580 flaggas okand kommun_kod i MATRIS men zip genereras; ovriga 3 misslyckanden samma som fore).
`python3 scripts/sok_personnummer.py`: `Inga personnummer hittade.`
`python3 scripts/kontrollera_integritet.py`: `RESULTAT: 3 FEL` (kant VARNING om 7 Schiedel PERMETER 25 reg-formater).
`python3 scripts/spegla_docs.py`: `Speglat 42 filer till /Users/max/StartKlart/output/docs`.
`bash scripts/server.sh status`: `stoppad`.
`python3 scripts/granska.py --session 610b --bas ae3138f`: `SKREV /Users/max/StartKlart/output/granskning/610b.md`.

## HEAD

- HEAD lokalt: `bd34168` (`docs: uppdatera CLAUDE.md och STATUS.md`)
- origin/main: `bd34168`
- VPS: `bd34168` (ur ATY-kommandot `git pull` pa servern: `Updating c9f9202..bd34168`)

## Forslag

- Migration `006_doktyp_produktblad.sql` ar okord sedan 600; kors nar Max godkanner.
- ERROR/Traceback-raden i produktion (1 traff) har varit konstant sedan 600 — vard att lasa nasta session (kraver utokad ATW-kommandolista i spec).
- `output`-volymen saknas i `docker-compose.override.yml` sedan 536c; oppnet forslag kvar for egen session.
- Rivningens kundguide-endpoint (/api/generate/rivning) finns inte i produktion idag; 246/250-testerna gar via andra vagar. Om rivningen ska kunna atas av (ah) i framtida kontroller behover en isolerad endpoint eller befintlig vag dokumenteras.

SAMLAT: OK
