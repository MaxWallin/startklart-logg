# Session 616 — Deploy av 605-615c (Are 2321 + blankett, formulering A, Jotul-skordare)

Spec: `output/spec/616_deploy_605_615c.md` (5173 B). Max DEPLOY_GODKAND i chatten.
Lokal HEAD vid start: `1b9edf2`. Serverns HEAD fore: `bd34168` (V).

## AVA — forkontroll

Status: **OK**. Nyckelord: passed.

`git log --oneline bd34168..HEAD` (7 commits, bara 605-615c eller mergarna):
```
1b9edf2 Slutfor 614b, Are blankett + LIEN 3:18 (615c)
6111455 Kommunprofil Åre 2321 (615)
73a722d Merge dag/606 (606, 607 Jotul)
9b069fb Merge natt/2026-11-23 (605)
bdbcb65 Jotul: forsakran ej produktblad, bara SE/EN, hela katalogen (607)
35f06d4 Jotul produktblad (606)
eeee0bf Natt: granskning visar natt-grenens commits (605)
```

`git diff --stat bd34168..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/` (bara regelandringen 614b):
```
 data/regler/_sparrar/kanda_forekomster.json | 346 ++++++----------------------
 data/regler/kontrollplan_eldstad.json       |   4 +-
 2 files changed, 76 insertions(+), 274 deletions(-)
```

`grep migrate` i `Dockerfile`/`startklart/server.py`: ingen auto-korning (server.py:48 loggar bara okorda via lifespan).

`git stash list`: tom.

`bash scripts/svit.sh 616` (EXAKT EN GANG, nohup & disown + sleep i forgrunden):
```
1 failed, 4194 passed, 10 skipped, 51 warnings in 1579.61s (0:26:19)
FAS A RESULTAT: passed=4194 failed=1 errors=0 skipped=10
74 passed, 22 warnings in 118.92s (0:01:58)
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
2 passed in 9.34s
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4270 failed=1 errors=0 skipped=10
```

Fallet test: `tests/test_etiketter_overlapp_362.py::test_iphone_oinzoomat_vast_doljer_innervagg` (tillatet per STOPP-regel). Omkorning seriellt mot KUNDFLODE=1-server:
```
.                                                                        [100%]
1 passed in 13.08s
```

passed=4270 > 3930. `FAS A START` loggad 1 gang.

Separata grona med KUNDFLODE=1-server (`test_kundflode_falt, test_kundflode_installator, test_skorsten_nock_475, test_entreprenor_bara_namn_591`):
```
25 passed, 1 warning in 74.03s (0:01:14)
```

Separata grona mot default-server (mock; `test_frontend_kontrakt, test_kommunprofil_2321_615, test_kommunprofil_2380_595, test_kommunprofil_2580_596, test_kommunprofil_571, test_pilotkommuner_180, test_regelgaranti_434, test_fasad_nvi3000_408, test_fasadvarning_varfor_589, test_befintlig_skorsten_424, test_kontrollplan_layout_450, test_jotul_produktblad_606, test_kundguide_j2`):
```
192 passed, 1 skipped, 24 warnings in 107.11s (0:01:47)
```

## AVB — deploy

Status: **OK** (AVVIKELSE: 1 ERROR/Traceback i 10m, konstant sedan 600 enligt 610b; `docker-compose.override.yml` har fortfarande ingen `output`-rad, aterkommande sedan 536c). Nyckelord: migrations.

Serverns HEAD fore = `bd34168` (matchar V).

Logg-tal (discarding/DB-fel/503):
```
0
0
0
```

`df -h /`:
```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   28G  7.7G  79% /
```
7,7 GB ledigt (> 2 GB).

Env fore bygget (mejlkontroll: MEJL_TRANSPORT=rest, inte mock/tom):
```
KUNDFLODE=1 MEJL_TRANSPORT=rest
CF_EMAIL_TOKEN=finns
```

Output-volymer i docker-compose:
```
docker-compose.yml:7:    volumes:
```
AVVIKELSE (aterkommande sedan 536c): ingen `output`-rad i docker-compose.

Tagg `startklart-web:fore616` satt.

`git pull && docker compose up -d --build`: FF `bd34168..1b9edf2` (51 filer, 1782+/439-):
```
Updating bd34168..1b9edf2
Fast-forward
 ... 51 files changed, 1782 insertions(+), 439 deletions(-) ...
 Container startklart-web-1  Recreate
 Container startklart-web-1  Recreated
 Container startklart-web-1  Starting
1b9edf2
 Container startklart-web-1  Started

real	0m8.632s
```
HEAD efter = `1b9edf2`.

Env efter bygget (oforandrat):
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

ERROR/Traceback 10m efter bygget: `1` (raknat per spec; "Fel: redovisa, ratta inte"). Konstant sedan 600 per 610b-rapporten; de forsta tre raderna lastes inte (ordagrant-regeln begransar AVB-kommandon).

## AVC — kontroll efter deploy

Status: **OK** ((h), (k), (l) AVVIKELSE som 585; (ac) AVVIKELSE: `branschstandard` finns kvar som filnamn i SVG-lanken i `static/index.html:902`). Nyckelord: e2e_prod_616.

`output/e2e_prod_616/kor.py` (requests, cacheversion dynamisk ur `main:s static/index.html` = `20261123b`).

(a)-(ab) som 585, samma resultat (samma kanda AVVIKELSE h/k/l):
- (a) preview + generate 0160 LAHALL 12:9: `preview avstand_cc_nock_m = 3.66`, PDF 2 sidor A3 (420x297 mm), cc-diff 0.0000.
- (c) /health polling under generate: alla < 1,5 s (10 svar, max 0.407 s).
- (f) NVI 3000 yttermatt_bredd_m = 0.224.
- (g) planritning har `PLANRITNING`, `A-01`, `Taby kommun`, `0,60 m`, `sett framifran`.
- (h) AVVIKELSE: inget `dop_sha256`/`dop_url` i modeller-API (kant fran 585).
- (k) AVVIKELSE: `arende.json` saknas i zip (kant fran 585).
- (l) AVVIKELSE: faltet `eld-skorsten-over-nock` borttaget av 567 (kant fran 585).
- (m) Lahall fall 2: `topp=4.33 nock=4.92 over_tak=1.20`.
- (o) genomforing mot nock: `fall=1 a_matt=1.5 topp=5.73 != nock+1,0=5.92`.
- (p) genomforing bort fran nock: `fall=2 over_tak=1.20` Not 1 har lutning.
- (q) genomforing utanfor byggnaden: `400 "Genomforingen maste ligga inom byggnaden"`.
- (v) 0160 LAHALL fasad: blad 1 `FASAD MOT VASTER`, blad 2 `FASAD MOT SODER`.
- (w) 5 pilotkommuner (0115, 0117, 0160, 0162, 0188) alla `status=200`.
- (x) 0180: `status=422` med 11-kommunerlistan (full kontroll i (ag)).
- (y) 0163, 0123, 0186 alla `status=200`, 0186 rubrik_skala `1:125` = namnruta `1:125 (A3)`.
- (z) cacheversion `20261123b` lika mellan server och lokal `static/index.html`; PILOTKOMMUNER har 11 alternativ.
- (aa) `index.html` har `eldp3g`, `eld-canvas-g`, `eld-rakt-ovanfor` och fragan.
- (ab) `0160 LAHALL 12:9` placement `6.2/2.5` genomforing `7.7/2.5`: zip 7 filer, fasad blad 1+2 renderade 120 dpi.

(ac) GET /: `index.html` har id `eld-skorsten-motivering` och `eld-befintlig-motivering`, INTE `eld-montor-orgnr/namn/telefon/epost`; texten `Visa detaljer om skorstenens hojd` finns; `?v=20261123b` lika med main:s static/index.html.
- AVVIKELSE: `branschstandard` finns kvar i `static/index.html:902` som filnamn `skorstenshojd_branschstandard.svg` i href/src. Kravet "finns inte" bokstavligt uppfyllt gar inte att grena fran filnamnet i denna deploy.

(ad) POST `/api/eldstad/fasad_forhandsvisning` 0160 LAHALL 12:9 sadeltak 27 grader: motivering innehaller `fall 2 enligt tillverkarnas anvisningar` och inte `NVI 3000`:
```
Taket lutar 27 grader (mer än 25 grader), därför måste mynningen nå minst 1,2 m över taktäckningen (2,3 m horisontellt x tan 27) (fall 2 enligt tillverkarnas anvisningar).
```

(ae) generate 200 for 0160 LAHALL 12:9 som (ab): fasadens PDF-text innehaller `BFS 2024:7 4 kap. 16 §` (med radbrytning: `BFS 2024:7\n4 kap. 16 §`) och `tillverkarnas anvisningar`, 0 `NVI 3000`, 0 `branschstandard`; kontrollplanens PDF-text innehaller `BFS 2024:7` och inte `NVI 3000`. Fasad blad 1 renderad 120 dpi (`3_Fasadritning_ae_sida1.png`, oppnad med Read):
```
FASAD MOT ÖSTER (Långsida · Skala 1:50)
Namnruta: Lahäll 12:9 / Täby kommun / 1:50 (A3)
ANMÄRKNINGAR / Skorsten:
  Skorstenen mynnar minst 1,0 m över taktäckningen (BFS 2024:7 4 kap. 16 §).
  Höjden över nock följer tillverkarnas anvisningar (bl.a. Premodul, NVI).
  Krav i detta fall: minst 1,2 m över taktäckningen (fall 1).
```

(af) generate 200 i produktion:
- `2321 LIEN 3:18` (Are, ny skorsten, placement 5.0/5.0): zip `['1_Situationsplan.pdf','2_Planritning.pdf','3_Fasadritning.pdf','4_Prestandadeklaration_eldstad.pdf','5_Prestandadeklaration_skorsten.pdf','kundguide.pdf']` utan kontrollplan. Kundguide namner `Åre kommun`, `Öppna blanketten`, `byggenheten@are.se`; inga `logga in`/`inloggning`-formuleringar. Fasad blad 1 (`3_Fasadritning_2321_sida1.png`, oppnad med Read): `FASAD MOT SÖDER` (Langsida · 1:100), namnruta `Lien 3:18 / Åre kommun / 1:100 (A3)`, ANMÄRKNINGAR har `BFS 2024:7 4 kap. 16 §` och `tillverkarnas anvisningar`.
- `2380 MÅSEN 6` (Ostersund, placement 5.0/5.0): zip utan kontrollplan som i 610b. Kundguide `Östersunds kommun`. Fasad namnruta `Östersunds kommun`.
- `2580 ERSNÄS 18:22` (Lulea, placement 14.0/15.0): zip utan kontrollplan och utan situationsplan som i 610b. Kundguide `Luleå kommun`. Fasad och plan i 1:100.
- `0160 LAHALL` har kontrollplan kvar (7 filer med `6_Kontrollplan.pdf`).

(ag) 0180: `status=422` med:
```
StartKlart finns i piloten bara för Danderyd, Järfälla, Lidingö, Luleå, Norrtälje, Sollentuna, Täby, Vallentuna, Åre, Östersund och Österåker.
```
Alla 11 kommunerna listade (inkl Åre). `static/js/kommuner.js` PILOTKOMMUNER = `['0115','0117','0123','0160','0162','0163','0186','0188','2321','2380','2580']` (11 alternativ).

Fillistor sparade i `output/e2e_prod_616/fillistor.json`.

## AVD — dokumenten

Status: **OK**. Nyckelord: COMMITS.

`CLAUDE.md`: hashen pa raden `Produktion kör commit` uppdaterad till `1b9edf2 sedan 2026-11-23 (session 616)`. `STATUS.md`: session 616 overst med rapport, 610b och 604 kvar som kortade summeringar, 600 flyttad till `docs/status_arkiv.md` (var tidigare bara som summering sedan 610b). 610b-rapporten och 604 i full form flyttade till `docs/status_arkiv.md` overst. Docs-storlek OK (STATUS 17041 B < 20000, CLAUDE 8674 B < 30000). `tests/test_docs_storlek.py`: 5 passed.

```
[main 38ba23d] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 32 insertions(+), 24 deletions(-)
```

```
To https://github.com/MaxWallin/StartKlart.git
   1b9edf2..38ba23d  main -> main
```

Server `git pull`:
```
Updating 1b9edf2..38ba23d
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 36 +++++++++++++-----------------------
 docs/status_arkiv.md | 18 ++++++++++++++++++
 3 files changed, 32 insertions(+), 24 deletions(-)
From https://github.com/MaxWallin/StartKlart
   1b9edf2..38ba23d  main       -> origin/main
```

## AVE — avslut

Status: **OK**. Nyckelord: granska.

`python3 scripts/pilotklart.py`: `Totalt: 5/11 PASS` (2321/2380/2580/0123/0186/0163 flaggas okand kommun_kod i MATRIS men zip genereras; ovriga mismatch samma struktur som i 610b).
`python3 scripts/sok_personnummer.py`: `Inga personnummer hittade.`
`python3 scripts/kontrollera_integritet.py`: `RESULTAT: 3 FEL` (kant VARNING om 7 Schiedel PERMETER 25 reg-formater).
`python3 scripts/spegla_docs.py`: `Speglat 43 filer till /Users/max/StartKlart/output/docs`.
`bash scripts/server.sh status`: `stoppad`.
`python3 scripts/granska.py --session 616 --bas bd34168`: `SKREV /Users/max/StartKlart/output/granskning/616.md`.

## HEAD

- HEAD lokalt: `38ba23d` (`docs: uppdatera CLAUDE.md och STATUS.md`)
- origin/main: `38ba23d`
- VPS: `38ba23d` (ur AVD-kommandot `git pull` pa servern: `Updating 1b9edf2..38ba23d`)

## Forslag

- `branschstandard` ligger kvar som filnamn i `static/index.html:902` (`skorstenshojd_branschstandard.svg` href/src) trots 614b:s formulering A. Antingen bytes filnamnet eller sa vidgas formuleringen i 616-spec. Eget forslag till Max.
- Migration `006_doktyp_produktblad.sql` ar okord sedan 600; kors nar Max godkanner.
- ERROR/Traceback-raden i produktion (1 traff) har varit konstant sedan 600 — vard att lasa nasta session (kraver utokad AVB-kommandolista i spec).
- `output`-volymen saknas i `docker-compose.override.yml` sedan 536c; oppnet forslag kvar for egen session.

SAMLAT: OK
