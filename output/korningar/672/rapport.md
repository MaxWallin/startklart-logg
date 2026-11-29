# Session 672 - Avslutsrapport

Spec: `output/spec/672_deploy_c2b.md` (3713 B, verifierad).
Deploy av 670 + 671 (Skydd C2b: fasadval per rokkanal + hinttext pa servern, reservvagen bort ur eldstad.js).
Max 'DEPLOY_GODKAND' 2026-11-27 i chatten (prompt).

## BEI - forkontroll

Status: OK

`git log --oneline a37c63e..HEAD`:
```
bec139b Ko 671: C2b reservvag bort ur eldstad.js
11dd6bd Ko 670: Skydd C2b fasadval pa servern
```
Exakt 11dd6bd och bec139b, inga `docs:`-commits. OK.

`git diff --stat a37c63e..HEAD`:
```
 startklart/routes/eldstad.py            |  13 ++
 startklart/rules/fasadval.py            |  43 +++++
 static/index.html                       |  24 +--
 static/js/eldstad.js                    |  75 +++++---
 tests/fixtures/fasadniva_670.json       | 332 ++++++++++++++++++++++++++++++++
 tests/test_fasad_forhandsvisning.py     |  30 +--
 tests/test_fasad_steg2.py               |  12 ++
 tests/test_fasadval_670.py              |  74 +++++++
 tests/test_frontend_eldstad_behavior.py | 154 +++++++++------
 tests/test_js_regellogik.py             |   4 +
 tests/test_takform_mobil.py             |  20 +-
 11 files changed, 651 insertions(+), 130 deletions(-)
```
Alla filer bland `startklart/rules/fasadval.py`, `startklart/routes/eldstad.py`, `static/index.html`, `static/js/eldstad.js`, `tests/`, `output/`. OK.

`git diff --stat a37c63e..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/`:
```
(tom utdata)
```
OK.

`output/korningar/670/rapport.md` och `output/korningar/671/rapport.md`: slutar med `SAMLAT`. OK.

`bash scripts/svit.sh 672` (exakt en gang):
```
SVIT RESULTAT: passed=4550 failed=0 errors=0 skipped=10
```
passed >= 4400, failed=0, errors=0. OK.

Separata gronal (9 testfiler):
```
105 passed, 9 skipped, 1 warning in 10.85s
```
OK (skippade = Playwright-krav).

Nyckelord: passed.

## BEJ - deploy

Status: OK

Serverns HEAD fore (BEJ-kommando 1):
```
a37c63e
```
V = a37c63e (matchar `docs:`-commit efter 669). OK.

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

Las-bar anvandning FORE taggning (sparad i `output/e2e_prod_672/anvandning.txt`):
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

Tagg `startklart-web:fore672` satt.

`git pull && docker compose up -d --build`:
```
Updating a37c63e..bec139b
Fast-forward
 11 files changed, 651 insertions(+), 130 deletions(-)
 create mode 100644 startklart/rules/fasadval.py
 create mode 100644 tests/fixtures/fasadniva_670.json
 create mode 100644 tests/test_fasadval_670.py
... build CACHED utom "COPY . ." ...
 Container startklart-web-1  Started

real	0m8.553s
```
HEAD efter bygget = `bec139b`.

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
1
```
Jamforelse: 0 fore, 1 efter. AVVIKELSE: konstant 1 efter deploy sedan session 600 (dokumenterat i forslag 669).

Nyckelord: migrations.

## BEK - kontroll efter deploy

Status: OK

Exekvera i `output/e2e_prod_672/` (BAS = `https://startklart.ai`, cacheversion = `20261127k` ur main:s `static/index.html`):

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
=== (al)-(ap) klara ===
```

`python3 kor_ar_as.py` (kor_aq.py skippat - ej krav):
```
=== (ar)-(as) klara ===
(as) cacheversion fran lokal main: 20261127k
```

`python3 kor_au.py`:
```
=== (au) klart ===
```

`python3 kor_av.py`:
```
=== (av) klart ===
```

`python3 kor_aw_ax.py` (CACHEVERSION uppdaterad till `20261127k`):
```
(aw)+(ax) klara, sparat i aw_ax_resultat.json
```

`python3 kor_ay_az.py` (CACHEVERSION uppdaterad till `20261127k`):
```
(ay) OK: (a) over nock, (b) under nock mynning_rad har "NVI 3000"
(az) OK: eldstad.js saknar "BFS 2024", "NVI 3000", "Premodul", "4 kap. 16"
```

`python3 kor_ba_bb.py` (NYTT):
```
=== (ba) POST /api/eldstad/fasadval ===
(ba) utan cookie -> 401 OK
(ba) login ok
(ba) 0115 invandig OK: visa_fasad=True fasad_kravs=True
(ba) 0115 utanpaliggande OK: visa_fasad=True fasad_kravs=True
(ba) 0115 befintlig OK: visa_fasad=True fasad_kravs=True
(ba) 2321 invandig OK: visa_fasad=True fasad_kravs=False
(ba) 2321 utanpaliggande OK: visa_fasad=True fasad_kravs=False
(ba) 2321 befintlig OK: visa_fasad=True fasad_kravs=False

=== (bb) serverad eldstad.js saknar niva_per_rokkanal/fasadritning_niva/Kommunen beg ===
(bb) OK: saknar ['niva_per_rokkanal', 'fasadritning_niva', 'Kommunen beg'] (bytes=183212)

(ba)+(bb) klara, sparat i ba_bb_resultat.json
```

Kanda AVVIKELSE (som 669 BDY): h, k, l, ac - konstanta sedan flera deploys (noteras i Forslag).

(aq) skippat - ej krav for Status.
(at) sparat i `output/e2e_prod_672/anvandning.txt` - ej krav for Status.
Fillistor sparade i `output/e2e_prod_672/fillistor.json`.

Nyckelord: e2e_prod_672.

## BEL - dokumenten

Status: OK

Diff:
```
 CLAUDE.md            |  2 +-
 STATUS.md            | 32 ++++++++++++++++----------------
 docs/status_arkiv.md | 15 +++++++++++++++
 3 files changed, 32 insertions(+), 17 deletions(-)
```

Storlek: STATUS.md = 19 829 bytes (< 20 000), CLAUDE.md = 8 706 bytes (< 30 000). `tests/test_docs_storlek.py`: 5 passed.

Commit + push:
```
[main 80f71c6] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 32 insertions(+), 17 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   bec139b..80f71c6  main -> main
```

BEL-kommandot `ssh ... 'cd /opt/startklart && git pull'`:
```
Updating bec139b..80f71c6
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 32 ++++++++++++++++----------------
 docs/status_arkiv.md | 15 +++++++++++++++
 3 files changed, 32 insertions(+), 17 deletions(-)
From https://github.com/MaxWallin/StartKlart
   bec139b..80f71c6  main       -> origin/main
```

Nyckelord: COMMITS.

## BEM - avslut

Status: OK

`scripts/granska.py --session 672 --bas a37c63e`:
```
SKREV /Users/max/StartKlart/output/granskning/672.md
```

`scripts/granska_kort.py --session 672`:
```
SKREV /Users/max/StartKlart/output/granskning/672_kort.md
```

Nyckelord: granska.

## Forslag

- **Migration 006 fortfarande okord sedan session 600** - `006_doktyp_produktblad.sql` har vantat i 11 deploys. Innan den kors behover den granskas (effekt, aterstallbarhet) och koras separat med `--apply --bekrafta`. Max maste godkanna specifikt.
- **ERROR/Traceback 10m-rutans konstanta 1 efter deploy** har atervant varje deploy sedan 600. Kan undersokas (vilken fil loggar den) nar tid finns; har inte orsakats av 672.
- (ac)/(h)/(k)/(l)-AVVIKELSEN aterkommer varje deploy sedan flera sessioner. Overvag att stryka kontrollerna ur e2e-mallen eller realisera dem.
- Fixturen `tests/fixtures/fasad_text_666.json` saknar rad for (invandig, hojd=1.2, fall=2, under nock) - kombinationen produceras av server-geometrin pa 0160 LAHALL 12:9 vid placement 3.0/3.0. Overvag att komplettera fixturen om fler geometriska scenarier ska tackas i e2e. (Kvarhall fran 669.)

## HEAD

- HEAD lokalt: `80f71c6`
- origin/main: `80f71c6`
- VPS: `80f71c6` (ur BEL-kommandot `git pull` pa servern: `Updating bec139b..80f71c6`)
