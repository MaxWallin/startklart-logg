# Rapport 619c — Deploy av 617-619b (Åre-kundguide blankett, neutral Not 1 + varning under nock)

Spec: `output/spec/619c_deploy_617_619b.md` (5453 B). Max `DEPLOY_GODKAND` 2026-11-23 i chatten.
Lokal HEAD vid start: `cbdd0c2`. Serverns HEAD före: `38ba23d` (V).

## AVV — förkontroll

Status: **OK**. Nyckelord: passed.

Kö-check: `output/ko/619b/KLAR` och `output/korningar/619b/rapport.md` slutar med `SAMLAT: OK`:
```
main         cbdd0c2 Tester foljer Not 1 (619b)
origin/main  cbdd0c2 Tester foljer Not 1 (619b)
```
`SAMLAT: OK`

`git log --oneline 38ba23d..HEAD` (3 commits, bara 617-619b):
```
cbdd0c2 Tester foljer Not 1 (619b)
c4ae37e Not 1 neutral + varning under nock (618)
6c8f49c Kundguide for blankettkommun (617)
```

`git diff --stat 38ba23d..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/` (bara regelspärr-tillägg 619b):
```
 data/regler/_sparrar/kanda_forekomster.json | 24 ++++++++++++++++------
 1 file changed, 18 insertions(+), 6 deletions(-)
```

`grep migrate` i `startklart/server.py`: ingen auto-körning (server.py:48 loggar bara okörda via lifespan).

`git stash list`: tom.

`bash scripts/svit.sh 619c` (EXAKT EN GÅNG, nohup & disown + sleep i förgrunden):
```
4205 passed, 10 skipped, 51 warnings in 1549.03s (0:25:49)
FAS A RESULTAT: passed=4205 failed=0 errors=0 skipped=10
74 passed in 118.?s
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
2 passed
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4281 failed=0 errors=0 skipped=10
```

Inga omkörningar behövdes (failed=0). `FAS A START` loggad 1 gång. passed=4281 > 3930.

Separata gröna mot KUNDFLODE=1-server, seriellt (`test_frontend_kontrakt, test_skorsten_nock_475, test_not_under_nock_618, test_not_under_nock_496, test_not_layout_496b, test_fasadvarning_varfor_589, test_visa_skorsten_472, test_kommunprofil_2321_615, test_kommunprofil_2380_595, test_kundguide_j2, test_regelgaranti_434, test_entreprenor_bara_namn_591, test_a_matt_562`):
```
160 passed, 1 skipped, 6 warnings in 238.27s (0:03:58)
```

## AVW — deploy

Status: **OK** (AVVIKELSE: 1 ERROR/Traceback i 10m efter bygget, konstant sedan 600 enligt 616-rapporten; `docker-compose.override.yml` saknar fortfarande `output`-rad, återkommande sedan 536c; de första 3 raderna av ERROR/Traceback inte lästa — ordagrant-regeln begränsar AVW-kommandon). Nyckelord: migrations.

Serverns HEAD före = `38ba23d` (matchar V).

Logg-tal (discarding/DB-fel/503):
```
0
0
0
```

`df -h /`:
```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   29G  7.5G  80% /
```
7,5 GB ledigt (> 2 GB).

Env före bygget (mejlkontroll: MEJL_TRANSPORT=rest, inte mock/tom):
```
KUNDFLODE=1 MEJL_TRANSPORT=rest
CF_EMAIL_TOKEN=finns
```

Output-volymer i docker-compose:
```
docker-compose.yml:7:    volumes:
```
AVVIKELSE (återkommande sedan 536c): ingen `output`-rad i `docker-compose.override.yml`.

Tagg `startklart-web:fore619c` satt.

`git pull && time docker compose up -d --build`: FF `38ba23d..cbdd0c2` (16 filer, 522+/119-):
```
Updating 38ba23d..cbdd0c2
Fast-forward
 data/regler/_sparrar/kanda_forekomster.json   |  24 +++-
 startklart/generators/fasadritning.py         |  23 +--
 startklart/generators/kundguide.py            | 101 +++++++++----
 startklart/generators/kundguide_layout.py     |   2 +
 startklart/mejl/innehall.py                   |  32 ++++-
 startklart/routes/eldstad.py                  |  53 ++++---
 static/index.html                             |  25 ++--
 static/js/eldstad.js                          |  18 +++
 tests/fixtures/kommunprofil_baslinje_571.json |  12 +-
 tests/test_a_matt_562.py                      |  10 +-
 tests/test_entreprenor_bara_namn_591.py       |   4 +-
 tests/test_kommunprofil_2321_615.py           |  90 ++++++++++++
 tests/test_kommunprofil_2380_595.py           |   9 +-
 tests/test_kundguide_j2.py                    |  18 ++-
 tests/test_not_under_nock_496.py              |  24 ++--
 tests/test_not_under_nock_618.py              | 196 +++++++++++++++++++++++++++
 16 files changed, 522 insertions(+), 119 deletions(-)
 create mode 100644 tests/test_not_under_nock_618.py

 Container startklart-web-1  Recreate
 Container startklart-web-1  Recreated
 Container startklart-web-1  Starting
cbdd0c2
 Container startklart-web-1  Started

real	0m8.785s
```
HEAD efter = `cbdd0c2`. Build CACHED (web/apt/pip/workdir/req), bara `COPY . .`-lagret byggt om.

Env efter bygget (oförändrat):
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
(väntat, körs INTE i denna session; uppflyttad från 600.)

ERROR/Traceback 10m efter bygget: `1` (räknat per spec; "Fel: redovisa, rätta inte"). Konstant sedan 600 per 616-rapporten; de första tre raderna lästes inte (ordagrant-regeln begränsar AVW-kommandon).

## AVX — kontroll efter deploy

Status: **OK** ((h), (k), (l) och (ac) AVVIKELSE som 616 — kända; (ah) nytt krav uppfyllt). Nyckelord: e2e_prod_619c.

`output/e2e_prod_619c/kor.py` (requests, cacheversion dynamisk ur `main:s static/index.html` = `20261123c`).

(a)-(ag) som 616, samma kända AVVIKELSE h/k/l; (ac) AVVIKELSE `branschstandard` kvar som filnamn i SVG-länk i `static/index.html:902`.

- (a)-(ab): OK — preview, generate, /health-polling < 1,5 s, NVI 3000, DoP, ogiltig e-post 400/4xx, Lahall fall 2, (ab) 0160 LAHALL 12:9 med genomföring 1,5 m från eldstaden: zip 7 filer med fasad + plan.
- (ac): `eld-skorsten-motivering` + `eld-befintlig-motivering` finns, INTE `eld-montor-orgnr/namn/telefon/epost`; `Visa detaljer om skorstenens höjd` finns. AVVIKELSE: `branschstandard` kvar i `static/index.html:902` som filnamn `skorstenshojd_branschstandard.svg`. `?v=20261123c` lika med main.
- (ad) POST `/api/eldstad/fasad_forhandsvisning` 0160 LAHALL 12:9 sadeltak 27°:
```
Taket lutar 27 grader (mer än 25 grader), därför måste mynningen nå minst 1,2 m över taktäckningen (2,3 m horisontellt x tan 27) (fall 2 enligt tillverkarnas anvisningar).
```
innehåller `fall 2 enligt tillverkarnas anvisningar` och inte `NVI 3000`.
- (ae) generate 200 för 0160 LAHALL 12:9 som (ab): fasad-PDF har `BFS 2024:7 4 kap. 16 §` + `tillverkarnas anvisningar`, 0 `NVI 3000`, 0 `branschstandard`; kontrollplan har `BFS 2024:7` och inte `NVI 3000`. Fasad blad 1 renderad 120 dpi.
- (af) 2321 LIEN 3:18 (Åre, ny skorsten, placement 5.0/5.0): zip `['1_Situationsplan.pdf','2_Planritning.pdf','3_Fasadritning.pdf','4_Prestandadeklaration_eldstad.pdf','5_Prestandadeklaration_skorsten.pdf','kundguide.pdf']` utan kontrollplan. Kundguide nämner `Åre kommun`, `Öppna blanketten`, `byggenheten@are.se` och har inga `logga in/inloggning`-formuleringar. Fasad blad 1 (`3_Fasadritning_2321_sida1.png`, öppnad med Read): `FASAD MOT SÖDER` (Långsida · 1:100), namnruta `Lien 3:18 / Åre kommun / 1:100 (A3)`. 2380 MÅSEN 6 och 2580 ERSNÄS 18:22: 200 som i 610b/616. 0160 LAHALL har kontrollplan kvar.
- (ag) 0180: `status=422` med alla 11 kommuner inkl Åre (Danderyd, Järfälla, Lidingö, Luleå, Norrtälje, Sollentuna, Täby, Vallentuna, Åre, Östersund, Österåker).
- (ah) 2321 LIEN 3:18 med parametrar som ger topp under nock (taklutning 10°, vagghöjd 2,5, nockhöjd 8,0, placement 5.0/5.0, ingen explicit genomföring): fasad Not 1 innehåller `Skorstenen når inte nock (1,29 m under)` + `BFS 2024:7 4 kap. 16 §`, INTE `tillverkarnas anvisningar (fall`. Kundguide innehåller `Öppna blanketten` + `byggenheten@are.se`, INTE `BankID`/`e-tjänsten`/`ladda upp`. Svarets varningar innehåller `Flera skorstenstillverkare`. 0160 LAHALL 12:9 som (ab) (topp över nock): ingen `Skorstenen når inte nock`, ingen varningsrad `Flera skorstenstillverkare`. Fasad blad 1 för Åre under-nock renderad 120 dpi (`3_Fasadritning_ah_2321_sida1.png`, öppnad med Read): `FASAD MOT SÖDER` Lien 3:18 · Åre kommun · 1:100, `Not 1 Skorstenen når inte nock (1,29 m under). Kravet i BFS 2024:7 4 kap. 16 § (minst 1,0 m över taktäckningen) uppfylls: 4,0 m över taktäckningen.`

Fillistor sparade i `output/e2e_prod_619c/fillistor.json`.

## AVY — dokumenten

Status: **OK**. Nyckelord: COMMITS.

`CLAUDE.md`: raden `Produktion kör commit` uppdaterad till `cbdd0c2 sedan 2026-11-23 (session 619c)`. `STATUS.md`: session 619c överst med full rapport, 616 nertrimmad till summering, 610b kvar som summering, 604 struken (fanns redan som full i `docs/status_arkiv.md`). Docs-storlek OK (STATUS 15546 B < 20000, CLAUDE 8675 B < 30000). `tests/test_docs_storlek.py`: 5 passed.

```
[main bc46fb8] docs: uppdatera CLAUDE.md och STATUS.md
 2 files changed, 14 insertions(+), 14 deletions(-)
```

```
To https://github.com/MaxWallin/StartKlart.git
   cbdd0c2..bc46fb8  main -> main
```

Server `git pull`:
```
Updating cbdd0c2..bc46fb8
Fast-forward
 CLAUDE.md |  2 +-
 STATUS.md | 26 +++++++++++++-------------
 2 files changed, 14 insertions(+), 14 deletions(-)
From https://github.com/MaxWallin/StartKlart
   cbdd0c2..bc46fb8  main       -> origin/main
```

## AVZ — avslut

Status: **OK**. Nyckelord: granska.

`python3 scripts/sok_personnummer.py`: `Inga personnummer hittade.`
`python3 scripts/kontrollera_integritet.py`: `RESULTAT: 3 FEL` (4 NVI-produkter utan dokument, 6 PERMETER SMOOTH AIR-kandidater som bör köras `omvardera_status.py`, 2 NVI 3000 dop_nummer parser-format; VARNING 7 Schiedel PERMETER 25 reg-formater — samma som 616).
`python3 scripts/spegla_docs.py`: `Speglat 43 filer till /Users/max/StartKlart/output/docs`.
`python3 scripts/pilotklart.py`: `Totalt: 5/11 PASS` (2321/2380/2580/0123/0186/0163 flaggas okänd kommun_kod i MATRIS men zip genereras; samma struktur som i 616).
`bash scripts/server.sh status`: `stoppad`.
`python3 scripts/granska.py --session 619c --bas 38ba23d`: `SKREV /Users/max/StartKlart/output/granskning/619c.md`.

## HEAD

- HEAD lokalt: `bc46fb8` (`docs: uppdatera CLAUDE.md och STATUS.md`)
- origin/main: `bc46fb8`
- VPS: `bc46fb8` (ur AVY-kommandot `git pull` på servern: `Updating cbdd0c2..bc46fb8`)

## Förslag

- `branschstandard` ligger kvar som filnamn i `static/index.html:902` (`skorstenshojd_branschstandard.svg` href/src) trots 614b:s formulering A. 616 flaggade detta; kvarstår. Antingen byts filnamnet eller så vidgas formuleringen i framtida spec.
- Migration `006_doktyp_produktblad.sql` är okörd sedan 600; körs när Max godkänner.
- ERROR/Traceback-raden i produktion (1 träff) har varit konstant sedan 600 — värd att läsa nästa session (kräver utökad AVW-kommandolista i spec för att läsa de första 3 raderna).
- `output`-volymen saknas i `docker-compose.override.yml` sedan 536c; öppet förslag kvar för egen session.
- Integritet 3 FEL (4 NVI-produkter utan dokument + 6 PERMETER SMOOTH AIR-kandidater + 2 NVI 3000 dop_nummer parser-format): samma lista som 616. Värt en egen städsession eller `omvardera_status.py`-körning.

SAMLAT: OK
