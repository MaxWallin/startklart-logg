# Session 679 - Avslutsrapport

Spec: `output/spec/679_deploy_c2f.md` (3567 B, verifierad).
Deploy av 673 (Skordare: internt verktyg) + 678 (Skydd C2f: `/api/actions/kommunkrav/{kod}` svarar `{}` efter tak-kontrollen; `startklart/skydd/urval.py:VITLISTA = ()`).
Max 'DEPLOY_GODKAND' 2026-11-28 i chatten (prompt).

## BFA - forkontroll

Status: OK

`git log --oneline 80f71c6..HEAD`:
```
08e81a3 Ko 678: Skydd C2f kommunkrav-routen skickar ingen fasaddata
4f4bf8c Skordare 673: PDF-filnamn som bilageindikation
```
Exakt 08e81a3 och 4f4bf8c, inga `docs:`-commits. OK.

`git diff --stat 80f71c6..HEAD`:
```
 scripts/skordare_290/kor.py        | 16 ++++++-
 scripts/skordare_290/sok.py        | 88 ++++++++++++++++++++++++++++++++++++++
 scripts/skordare_290/sok_kommun.py | 56 ++++++++++++++++++------
 startklart/routes/actions.py       |  7 +--
 startklart/skydd/urval.py          | 12 ++----
 tests/test_js_regellogik.py        |  2 +
 tests/test_skordare_621.py         | 49 +++++++++++++++++++++
 tests/test_skydd_678.py            | 44 +++++++++++++++++++
 8 files changed, 246 insertions(+), 28 deletions(-)
```
Alla filer bland `startklart/skydd/urval.py`, `startklart/routes/actions.py`, `scripts/skordare_290/`, `tests/`. OK.

`git diff --stat 80f71c6..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/ static/`:
```
(tom utdata)
```
OK.

`output/korningar/673/rapport.md` och `output/korningar/678/rapport.md`: slutar med `SAMLAT`. OK.

`bash scripts/svit.sh 679` (exakt en gang):
```
FAS A RESULTAT: passed=4480 failed=0 errors=0 skipped=10
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4556 failed=0 errors=0 skipped=10
```
passed >= 4400, failed=0, errors=0. OK.

Separata gronal (9 testfiler):
```
166 passed, 1 warning in 9.73s
```
OK.

Nyckelord: passed.

## BFB - deploy

Status: OK

Serverns HEAD fore (BFB-kommando 1):
```
80f71c6
```
V = 80f71c6 (matchar `docs:`-commit efter 672). OK.

Logg-tal (discarding/DB-fel/ERROR-10m fore):
```
0
0
0
```

`df -h /`:
```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   30G  6.0G  84% /
```
Avail 6,0 GB > 2 GB. OK.

Las-bar anvandning FORE taggning (sparad i `output/e2e_prod_679/anvandning.txt`):
```
      1 2026-11-27 43b10ed326 eldstad 0115
      1 2026-11-27 43b10ed326 eldstad 0117
      1 2026-11-27 43b10ed326 eldstad 0123
      1 2026-11-27 43b10ed326 eldstad 0162
      1 2026-11-27 43b10ed326 eldstad 0163
      1 2026-11-27 43b10ed326 eldstad 0180
      1 2026-11-27 43b10ed326 eldstad 0186
      1 2026-11-27 43b10ed326 eldstad 0188
      1 2026-11-27 43b10ed326 eldstad 2380
      2 2026-11-27 43b10ed326 mejl_kund
      3 2026-11-27 43b10ed326 eldstad 2580
      5 2026-11-27 43b10ed326 eldstad 2321
     19 2026-11-27 43b10ed326 eldstad 0160
```

Tagg `startklart-web:fore679` satt.

`git pull && docker compose up -d --build`:
```
Updating 80f71c6..08e81a3
Fast-forward
 8 files changed, 246 insertions(+), 28 deletions(-)
 create mode 100644 scripts/skordare_290/sok.py
 create mode 100644 tests/test_skydd_678.py
... build CACHED utom "COPY . ." ...
 Container startklart-web-1  Started

real	0m8.573s
```
HEAD efter bygget = `08e81a3`.

Env efter bygget (MEJLKONTROLL):
```
KUNDFLODE=1 MEJL_TRANSPORT=rest PILOTSPARR=
CF_EMAIL_TOKEN=finns
SPAR_SALT=finns
TAK_UNDANTAG=finns
```
Forvantat: KUNDFLODE=1, MEJL_TRANSPORT=rest, CF_EMAIL_TOKEN/SPAR_SALT/TAK_UNDANTAG=finns. OK.

Python-version:
```
Python 3.12.16
```

`migrate.py --dry-run`:
```
Okorda migrationer (1):
  006_doktyp_produktblad.sql
```
Forvantat: 006 okord (kors INTE). OK.

`docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"` efter bygget:
```
0
```
Jamforelse: 0 fore, 0 efter. OK (konstanta 1 sedan session 600 ar borta i denna deploy; se Forslag).

Nyckelord: migrations.

## BFC - kontroll efter deploy

Status: OK

Exekvera i `output/e2e_prod_679/` (BAS = `https://startklart.ai`, cacheversion = `20261127k` ur main:s `static/index.html`):

`python3 kor.py` (a)-(ak):
```
=== (a)-(ag) klara, (k)=AVVIKELSE, (n) OK ===
(ai) OK: 2580 + 2321 konstruktionshandling
(aj) OK: Lahall 12:9 med prickar finns i alla tre
(ak) OK: "Prestandadeklaration skorsten saknas" finns
(y+w) fillistor sparade till fillistor.json
```

`python3 kor_al_ap.py`:
```
(al) OK: 401 utan cookie (PILOTSPARR aktivt)
(am) 0160 nycklar: []
(am) OK: alla nycklar ar delmangd av vitlistan
(am) /api/actions/kommunkrav/_grund -> 404
(am) OK: _grund ger 404
(ao) OK: kod-id finns i metadata; traff_langd=14
(ap) OK: ingen 429 i e2e kor (asserts skulle fallit)
=== (al)-(ap) klara ===
```

`python3 kor_ar_as.py` (kor_aq.py skippat - ej krav):
```
(ar) OK: 5 rader identiska med fixturens utdata
(as) cacheversion fran lokal main: 20261127k
(as) OK: innehaller /api/rivning/klassificera, saknar gamla textstrangarna
=== (ar)-(as) klara ===
```

`python3 kor_au.py`:
```
(au) befintlig OK: "Eldstad" och "befintlig, schematisk" pa bada blad
(au) invandig OK: "Eldstad" och "invandig, schematisk" finns
=== (au) klart ===
```

`python3 kor_av.py`:
```
(av) befintlig OK: saknar "Not 1"/"se not 1", har "Befintlig skorsten", under nock
(av) invandig OK: "Not 1" finns pa minst ett blad
=== (av) klart ===
```

`python3 kor_aw_ax.py` (CACHEVERSION = `20261127k`):
```
(aw) OK: 3 utfall matchar fixture
(ax1) OK: eldstad.js saknar 'ELD_TUNG_ELDSTAD_KG', 'vikt > ', 'Ur registret'
(ax2) OK: index.html saknar gamla text, har ny
(aw)+(ax) klara, sparat i aw_ax_resultat.json
```

`python3 kor_ay_az.py` (CACHEVERSION = `20261127k`):
```
(ay.over_nock) OK: texter matchar bygg_fasad_texter, over_nock=True
(ay.under_nock) OK: texter matchar bygg_fasad_texter, over_nock=False
(ay) OK: (a) over nock, (b) under nock mynning_rad har "NVI 3000"
(az) OK: eldstad.js saknar "BFS 2024", "NVI 3000", "Premodul", "4 kap. 16"
(ay)+(az) klara, sparat i ay_az_resultat.json
```

`python3 kor_ba_bb.py`:
```
(ba) utan cookie -> 401 OK
(ba) 0115 invandig OK: visa_fasad=True fasad_kravs=True
(ba) 0115 utanpaliggande OK: visa_fasad=True fasad_kravs=True
(ba) 0115 befintlig OK: visa_fasad=True fasad_kravs=True
(ba) 2321 invandig OK: visa_fasad=True fasad_kravs=False
(ba) 2321 utanpaliggande OK: visa_fasad=True fasad_kravs=False
(ba) 2321 befintlig OK: visa_fasad=True fasad_kravs=False
(bb) OK: saknar ['niva_per_rokkanal', 'fasadritning_niva', 'Kommunen beg'] (bytes=183212)
(ba)+(bb) klara, sparat i ba_bb_resultat.json
```

`python3 kor_bc_bd.py` (NYTT):
```
login ok
=== (bc) GET /api/actions/kommunkrav/<kod> == {} ===
(bc) 0160 OK: status=200 json={}
(bc) 2321 OK: status=200 json={}
(bc) 2580 OK: status=200 json={}
=== (bd) GET /api/actions/kommunkrav/_grund -> 404 ===
(bd) OK: status=404
(bc)+(bd) klara, sparat i bc_bd_resultat.json
```

BFC-kommandot (log efter genereringarna):
```
38
[spar] typ=eldstad kommun=0160 ip=51be5f9395 kod=43b10ed326
[spar] typ=eldstad kommun=0160 ip=51be5f9395 kod=43b10ed326
[spar] typ=eldstad kommun=0160 ip=51be5f9395 kod=43b10ed326
[spar] typ=mejl_kund kommun= ip=51be5f9395 kod=43b10ed326
[spar] typ=eldstad kommun=0160 ip=51be5f9395 kod=43b10ed326
```

Kanda AVVIKELSE (som 672 BEK): h, k, l, ac - konstanta sedan flera deploys (noteras i Forslag).

(aq) skippat - ej krav for Status.
(at) sparat i `output/e2e_prod_679/anvandning.txt` - ej krav for Status.
Fillistor sparade i `output/e2e_prod_679/fillistor.json`.

Nyckelord: e2e_prod_679.

## BFD - dokumenten

Status: OK

Diff:
```
 CLAUDE.md            |  2 +-
 STATUS.md            | 33 ++++++++++++++++-----------------
 docs/status_arkiv.md | 15 +++++++++++++++
 3 files changed, 32 insertions(+), 18 deletions(-)
```

Storlek: STATUS.md = 19 180 bytes (< 20 000), CLAUDE.md = 8 706 bytes (< 30 000). `tests/test_docs_storlek.py`: 5 passed.

Commit + push:
```
[main de20950] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 32 insertions(+), 18 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   08e81a3..de20950  main -> main
```

BFD-kommandot `ssh ... 'cd /opt/startklart && git pull'`:
```
Updating 08e81a3..de20950
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 33 ++++++++++++++++-----------------
 docs/status_arkiv.md | 15 +++++++++++++++
 3 files changed, 32 insertions(+), 18 deletions(-)
From https://github.com/MaxWallin/StartKlart
   08e81a3..de20950  main       -> origin/main
```

Nyckelord: COMMITS.

## BFE - avslut

Status: OK

`scripts/granska.py --session 679 --bas 80f71c6`:
```
SKREV /Users/max/StartKlart/output/granskning/679.md
```

`scripts/granska_kort.py --session 679`:
```
SKREV /Users/max/StartKlart/output/granskning/679_kort.md
```

Nyckelord: granska.

## Forslag

- **Migration 006 fortfarande okord sedan session 600** - `006_doktyp_produktblad.sql` har vantat i 12 deploys. Innan den kors behover den granskas (effekt, aterstallbarhet) och koras separat med `--apply --bekrafta`. Max maste godkanna specifikt.
- **ERROR/Traceback 10m-rutan efter deploy = 0** i session 679 (var konstant 1 sedan 600, dokumenterat i 672 Forslag). Ingen aktiv atgard, men varden kan folj as framover - om den ater stiger till 1 kan den fil som loggar undersokas nar tid finns.
- (ac)/(h)/(k)/(l)-AVVIKELSEN aterkommer varje deploy sedan flera sessioner. Overvag att stryka kontrollerna ur e2e-mallen eller realisera dem.
- 678 bekraftar att klienten inte langre far nagon fasaddata ur `/api/actions/kommunkrav/{kod}` (routen svarar `{}` + `VITLISTA = ()`). I nasta steg kan `fasadritning_niva_per_rokkanal`-formatet skordas bort helt ur `startklart/routes/actions.py` och/eller flyttas till en intern diagnostik-route, eftersom frontenden inte lanlge laser faltet.

## HEAD

- HEAD lokalt: `de20950`
- origin/main: `de20950`
- VPS: `de20950` (ur BFD-kommandot `git pull` pa servern: `Updating 08e81a3..de20950`)
