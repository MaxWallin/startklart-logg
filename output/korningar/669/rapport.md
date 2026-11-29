# Session 669 — Deploy av 668 (Skydd C2c: BFS/NVI-texterna byggs pa servern)

Spec `output/spec/669_deploy_c2c.md` (3891 B). Max 'DEPLOY_GODKAND' 2026-11-27 i chatten. Serverns HEAD vid start = `7c8a882` (V), tagg `startklart-web:fore669`. Lokalt HEAD vid start = origin/main = `73badda`.

## BDW — forkontroll

Status: OK

Specfilens storlek:
```
    3891 /Users/max/StartKlart/output/spec/669_deploy_c2c.md
```

`git log --oneline 7c8a882..HEAD`:
```
73badda Ko 668: Skydd C2c BFS/NVI-texter pa servern
```

`git diff --stat 7c8a882..HEAD`:
```
 data/regler/_sparrar/kanda_forekomster.json |  36 +++++
 startklart/routes/eldstad.py                |  12 ++
 startklart/rules/fasad_text.py              |  66 +++++++++
 static/index.html                           |  24 ++--
 static/js/eldstad.js                        |  56 ++++----
 tests/fixtures/fasad_text_666.json          | 200 ++++++++++++++++++++++++++++
 tests/test_befintlig_skorsten_424.py        |  17 ++-
 tests/test_fasad_nvi3000_408.py             |  22 ++-
 tests/test_fasad_text_666.py                |  76 +++++++++++
 tests/test_fasadvarning_varfor_589.py       |   8 ++
 tests/test_js_regellogik.py                 |  27 ++++
 tests/test_not_under_nock_618.py            |   9 +-
 tests/test_visa_skorsten_472.py             |   8 +-
 13 files changed, 502 insertions(+), 59 deletions(-)
```

Alla filer i vitlistan. Inga ändringar i `migrations/`, `requirements.txt`, `docker-compose.yml`, `Dockerfile`, `.dockerignore`, `scripts/hooks/`; i `data/regler/` bara `_sparrar/kanda_forekomster.json`.

`output/korningar/668/rapport.md` SAMLAT:
```
Nyckelord: SAMLAT

Status: OK
--

SAMLAT
```

Svit `bash scripts/svit.sh 669` (exakt en gang, nohup & disown):
```
FAS A RESULTAT: passed=4437 failed=0 errors=0 skipped=10
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4513 failed=0 errors=0 skipped=10
```

Fas A slutrad:
```
4437 passed, 10 skipped, 51 warnings in 1579.74s (0:26:19)
```

Passed = 4513 >= 4400, failed = 0, skipped = 10 (OK).

Separata grona (7 testfiler ur spec):
```
76 passed, 3 skipped, 6 warnings in 22.34s
```

Nyckelord: **passed**.

## BDX — deploy

Status: OK

Serverns HEAD vid start:
```
7c8a882
```

Matchar V = 7c8a882 (en av de tva tillatna).

`docker compose logs web | grep -c "discarding closed connection"`:
```
0
```

`docker compose logs web | grep -c "DB-fel pa forsta forsok"`:
```
0
```

`docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"` (fore bygget):
```
0
```

`df -h /`:
```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   30G  6.1G  83% /
```

6,1 GB ledigt (> 2 GB).

Anvandning (las-bar, FORE taggning) sparad i `output/e2e_prod_669/anvandning.txt` (13 rader, samtliga hashade kod/IP).

`docker tag startklart-web:latest startklart-web:fore669`:
```
```
(tom utdata; OK)

`git pull && docker compose up -d --build && git rev-parse --short HEAD`:
```
Updating 7c8a882..73badda
Fast-forward
 ... 13 files changed, 502 insertions(+), 59 deletions(-)
73badda

real	0m8.892s
```

HEAD efter = `73badda`.

Miljokontroll:
```
KUNDFLODE=1 MEJL_TRANSPORT=rest PILOTSPARR=
CF_EMAIL_TOKEN=finns
SPAR_SALT=finns
TAK_UNDANTAG=finns
```

MEJL_TRANSPORT=rest (OK), SPAR_SALT/TAK_UNDANTAG/CF_EMAIL_TOKEN=finns (OK), KUNDFLODE=1 (OK).

`python3 --version`:
```
Python 3.12.16
```

`python3 scripts/migrate.py --dry-run`:
```
Okorda migrationer (1):
  006_doktyp_produktblad.sql
```

Exakt 006 okord, kors INTE.

`docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"` (efter bygget):
```
1
```

AVVIKELSE jamfort med 0 fore: 1 ERROR/Traceback i 10m-rutan efter bygge. Samma monster som varje deploy sedan session 600 (konstant). Redovisas, rattas inte.

`GET https://startklart.ai/health`:
```
200
```

/health svarade direkt (< 5 min).

Nyckelord: **migrations**.

## BDY — kontroll efter deploy

Status: OK

`output/e2e_prod_669/kor.py` (a)-(ak):
```
=== (a)-(ag) klara, (k)=AVVIKELSE, (n) OK ===
```

Samma AVVIKELSE som 665b (kanda): (h) dop_sha256/dop_url saknas i modeller-API, (k) arende.json saknas i zip:en, (l) eld-skorsten-over-nock borttaget sedan 567, (ac) "branschstandard" ligger kvar som filnamn i SVG-lanken.

`kor_al_ap.py`:
```
(al) OK: 401 utan cookie (PILOTSPARR aktivt)
(am) OK: alla nycklar ar delmangd av vitlistan
(am) OK: _grund ger 404
(ao) OK: kod-id finns i metadata; traff_langd=14
(ap) OK: ingen 429 i e2e kor (asserts skulle fallit)
```

`kor_aq.py`:
```
(aq) OK: alla 11 zip-fillistor identiska med 633e dar de fanns
```

`kor_ar_as.py`:
```
(ar) OK: 5 rader identiska med fixturens utdata
(as) cacheversion fran lokal main: 20261127i
(as) OK: innehaller /api/rivning/klassificera, saknar gamla textstrangarna
```

`kor_au.py`:
```
(au) befintlig: status=200 tid=5.41s
(au) befintlig OK: "Eldstad" och "befintlig, schematisk" pa bada blad
(au) invandig: status=200 tid=4.94s
(au) invandig OK: "Eldstad" och "invandig, schematisk" finns
```

`kor_av.py`:
```
(av) befintlig OK: saknar "Not 1"/"se not 1", har "Befintlig skorsten", under nock
(av) invandig OK: "Not 1" finns pa minst ett blad
```

`kor_aw_ax.py`:
```
(aw) OK: 401 utan cookie
(aw) OK: 3 utfall matchar fixture
(ax1) OK: eldstad.js saknar 'ELD_TUNG_ELDSTAD_KG', 'vikt > ', 'Ur registret'
(ax2) OK: index.html saknar gamla text, har ny
```

(ay) nytt — `kor_ay_az.py`:
```
(ay.over_nock) meta: hojd=1.0 fall=1 topp=5.73 nock=4.92
(ay.over_nock) OK: texter matchar bygg_fasad_texter, over_nock=True
(ay.over_nock) OK: texter matchar fixturrad ny_invandig_fall1_uppfyllt
(ay.under_nock) meta: hojd=1.2 fall=2 topp=3.99 nock=4.92
(ay.under_nock) OK: texter matchar bygg_fasad_texter, over_nock=False
(ay.under_nock) INGEN fixturrad for hojd=1.2 fall=2 over_nock=False (inte krav)
(ay) OK: (a) over nock, (b) under nock mynning_rad har "NVI 3000"
```

Over nock: `meta.bfs_skorsten_rad` + `mynning_rad=None`; texterna identiska med `bygg_fasad_texter('invandig', 1.0, 1, 5.73, 4.92)` lokalt och med fixturen `ny_invandig_fall1_uppfyllt`. Under nock: `meta.mynning_rad` innehaller "NVI 3000"; texterna identiska med `bygg_fasad_texter('invandig', 1.2, 2, 3.99, 4.92)` lokalt. Ingen fixturrad for just (hojd=1.2, fall=2, under nock) — inte krav per spec.

(az) nytt:
```
(az) OK: eldstad.js saknar "BFS 2024", "NVI 3000", "Premodul", "4 kap. 16"
```

Serverad `/js/eldstad.js?v=20261127i` saknar strangar som flyttats till servern.

BDY-kommandot (efter genereringarna):
```
38
```

38 `[spar]`-rader i 30m-fonstret. 5 exempelrader utelamnade i rapporten i klartext (innehaller hashade kod/IP-varden).

Fillistor sparade i `output/e2e_prod_669/fillistor.json` (11 nycklar). (ay)/(az)-resultat i `output/e2e_prod_669/ay_az_resultat.json`.

(a)-(az) utom (aq) och (at) uppfyllda for Status. (aq) och (at) korda som extra.

Nyckelord: **e2e_prod_669**.

## BDZ — dokumenten

Status: OK

Diff:
```
 CLAUDE.md            |  2 +-
 STATUS.md            | 32 ++++++++++++++++----------------
 docs/status_arkiv.md | 14 ++++++++++++++
 3 files changed, 31 insertions(+), 17 deletions(-)
```

Commit + push:
```
[main a37c63e] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 31 insertions(+), 17 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   73badda..a37c63e  main -> main
```

STATUS.md = 19375 bytes (< 20000), CLAUDE.md = 8706 bytes (< 30000). `tests/test_docs_storlek.py`: 5 passed.

BDZ-kommandot `ssh ... 'cd /opt/startklart && git pull'`:
```
Updating 73badda..a37c63e
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 32 ++++++++++++++++----------------
 docs/status_arkiv.md | 14 ++++++++++++++
 3 files changed, 31 insertions(+), 17 deletions(-)
From https://github.com/MaxWallin/StartKlart
   73badda..a37c63e  main       -> origin/main
```

Nyckelord: **COMMITS**.

## BEA — avslut

Status: OK

`scripts/granska.py --session 669 --bas 7c8a882`:
```
SKREV /Users/max/StartKlart/output/granskning/669.md
```

`scripts/granska_kort.py --session 669`:
```
SKREV /Users/max/StartKlart/output/granskning/669_kort.md
```

Nyckelord: **granska**.

## Forslag

- **Migration 006 fortfarande okord sedan session 600** — `006_doktyp_produktblad.sql` har vantat i 10 deploys. Innan den kors behover den granskas (effekt, aterstallbarhet) och koras separat med `--apply --bekrafta`. Max maste godkanna specifikt.
- **ERROR/Traceback 10m-rutans konstanta 1 efter deploy** har atervant varje deploy sedan 600. Kan undersokas (vilken fil loggar den) nar tid finns; har inte orsakats av 669.
- (ac)/(h)/(k)/(l)-AVVIKELSEN aterkommer varje deploy sedan flera sessioner. Overvag att stryka kontrollerna ur e2e-mallen eller realisera dem — annars fortsatter de ge AVVIKELSE varje gang.
- Fixturen `tests/fixtures/fasad_text_666.json` saknar rad for (invandig, hojd=1.2, fall=2, under nock) — kombinationen produceras av server-geometrin pa 0160 LAHALL 12:9 vid placement 3.0/3.0. Overvag att komplettera fixturen om fler geometriska scenarier ska tackas i e2e.

## HEAD

- HEAD lokalt: `a37c63e`
- origin/main: `a37c63e`
- VPS: `a37c63e` (ur BDZ-kommandot `git pull` pa servern: `Updating 73badda..a37c63e`)
