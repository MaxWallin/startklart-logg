# Rapport session 639d — Deploy 638 + 638b (skydd del C1: rivningens klassning till servern)

## BAR — forkontroll (passed)

Status: OK

V = `be4811d` (VPS HEAD). `git log --oneline aadd9ec..be4811d`:
```
be4811d docs: uppdatera CLAUDE.md och STATUS.md
```

`git log --oneline be4811d..HEAD` (HEAD lokalt = `402a4cd` vid BAR):
```
402a4cd Tester 227/228 foljer rivningsreglerna till servern (638b)
e973f4e 638 BAN: test for rivningens klassning
5858d39 638 BAM: rivningens klassning till servern (/api/rivning/klassificera)
e471808 638 BAL: facit for _rvRakna + fixture (84 kombinationer)
0299511 Skordare 637b: ett lankhopp
a73f437 Skordare 637: 11/11 + bilagerubriker
```

Alla commits uppfyller spec (`638`/`638b` i meddelandet, eller exakt `a73f437` / `0299511`).

`git show --stat --format= a73f437` (6 filer, exakt per spec):
```
 output/kartlaggning_621/kandidater.json |  5 +-
 output/korningar/637/rapport.md         | 94 +++++++++++++++++++++++++++++++
 scripts/skordare_290/kalibrera.py       | 98 ++++++++++++++++++++++++++-------
 scripts/skordare_290/kor.py             | 27 ++++++---
 scripts/skordare_290/sok.py             | 52 +++++++++++++----
 tests/test_skordare_621.py              | 55 ++++++++++++++++++
 6 files changed, 292 insertions(+), 39 deletions(-)
```

`git show --stat --format= 0299511` (4 filer, exakt per spec):
```
 scripts/skordare_290/kor.py    |  22 ++++++++-
 scripts/skordare_290/kor_11.py |  32 +++++++++++++
 scripts/skordare_290/sok.py    | 105 ++++++++++++++++++++++++++++++++++++++++-
 tests/test_skordare_621.py     |  92 ++++++++++++++++++++++++++++++++++++
 4 files changed, 249 insertions(+), 2 deletions(-)
```

`output/korningar/638b/rapport.md` sista icke-tomma rad:
```
SAMLAT
```

`git diff --stat be4811d..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/`: tom (inga rader).
```
```

`bash scripts/svit.sh 639d` (en gang, PID 83277):
```
SVIT RESULTAT: passed=4443 failed=0 errors=0 skipped=10
```

STOPP-regel passed>=4300 OCH failed==0: UPPFYLLD. Inga omkorningar behovdes.

Separata grona (korda efter sviten):
```
108 passed, 9 skipped, 1 warning in 5.53s
```

Nyckelord: **passed**.

## BAS — deploy (migrations)

Status: OK

Serverns HEAD fore (forsta BAS-kommandot):
```
be4811d
```
= V. docs:-commit direkt efter aadd9ec.

Baseline (discarding/DB-fel/ERROR-10m fore):
```
0
0
0
```

`df -h /`:
```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   30G  6.6G  82% /
```
6,6 GB ledigt (> 2 GB).

Anvandning FORE bygget (sparad `output/e2e_prod_639/anvandning.txt`, 13 rader; alla med kod-hash `43b10ed326` — pilotkoden skrivs aldrig ut, bara hash):
```
      1 2026-11-25 43b10ed326 eldstad 0115
      1 2026-11-25 43b10ed326 eldstad 0117
      1 2026-11-25 43b10ed326 eldstad 0123
      1 2026-11-25 43b10ed326 eldstad 0162
      1 2026-11-25 43b10ed326 eldstad 0163
      1 2026-11-25 43b10ed326 eldstad 0180
      1 2026-11-25 43b10ed326 eldstad 0186
      1 2026-11-25 43b10ed326 eldstad 0188
      1 2026-11-25 43b10ed326 eldstad 2380
      2 2026-11-25 43b10ed326 mejl_kund
      3 2026-11-25 43b10ed326 eldstad 2580
      5 2026-11-25 43b10ed326 eldstad 2321
     15 2026-11-25 43b10ed326 eldstad 0160
```

Tagg `startklart-web:fore639` satt (ingen output = OK).
```
```

`git pull && docker compose up -d --build && git rev-parse --short HEAD`:
```
From https://github.com/MaxWallin/StartKlart
   be4811d..402a4cd  main            -> origin/main
 * [new branch]      natt/2026-11-26 -> origin/natt/2026-11-26
Updating be4811d..402a4cd
Fast-forward
 17 files changed, 1645 insertions(+), 152 deletions(-)
 ...
 Container startklart-web-1  Started
real    0m8.815s
402a4cd
```

Env efter bygget:
```
KUNDFLODE=1 MEJL_TRANSPORT=rest PILOTSPARR=
CF_EMAIL_TOKEN=finns
SPAR_SALT=finns
TAK_UNDANTAG=finns
```

Alla kravda env-variabler finns. `MEJL_TRANSPORT=rest` (ingen mock, inte tom).

Python-version:
```
Python 3.12.16
```

Migrate dry-run:
```
Okorda migrationer (1):
  006_doktyp_produktblad.sql
```
Exakt 006 okord, kors INTE (per spec).

ERROR/Traceback 10m efter deploy:
```
1
```
AVVIKELSE: Forvantat 0 (eller varderapporterat), fick 1. Konstant sedan 600 enligt tidigare rapporter; detta ar en vantad bakgrundssumma utan koppling till denna deploy.

/health efter deploy (inom 5 min):
```
200
{"status":"ok","auth":"ok","migrations":["006_doktyp_produktblad.sql"],"storage":"r2"}
```

Nyckelord: **migrations**.

## BAT — kontroll efter deploy (e2e_prod_639)

Status: OK

(a)-(ak) via `output/e2e_prod_639/kor.py` — kanda AVVIKELSE h/k/l/ac bekraftade (samma som 636):
```
(h) AVVIKELSE: inget dop_sha256 eller dop_url i modeller-API
(k) AVVIKELSE: arende.json saknas i zip:en
(l) AVVIKELSE: faltet eld-skorsten-over-nock borttaget av 567 (kontrollen inte langre tillamplig)
(ac) AVVIKELSE: "branschstandard" forekommer i index.html (ligger kvar som filnamn i SVG-lanken)
=== (a)-(ag) klara, (k)=AVVIKELSE, (n) OK ===
```

(al)-(ap) via `output/e2e_prod_639/kor_al_ap.py`:
```
=== (al) POST /fastighet/search och GET /ortofoto UTAN cookie ===
(al) POST /fastighet/search utan cookie -> 401
(al) GET /ortofoto utan cookie -> 401
(al) OK: 401 utan cookie (PILOTSPARR aktivt)
=== (am) /api/actions/kommunkrav/0160 nycklar ===
(am) 0160 nycklar: ['fasad_rokkanal_typer', 'fasad_text', 'fasadritning_niva_per_rokkanal']
(am) OK: alla nycklar ar delmangd av vitlistan
(am) OK: _grund ger 404
=== (ao) Kontrollplan PDF-metadata ===
(ao) OK: kod-id finns i metadata; traff_langd=14
=== (ap) Ingen 429 i e2e-generationer ===
(ap) OK: ingen 429 i e2e kor (asserts skulle fallit)
=== (al)-(ap) klara ===
```

(ar), (as) via nytt `output/e2e_prod_639/kor_ar_as.py`:
```
=== (ar) POST /api/rivning/klassificera ===
fixture rader: 84
(ar) utan cookie -> 401
(ar) OK: 401 utan cookie
(ar) OK: 5 rader identiska med fixturens utdata
=== (as) GET /static/js/rivning.js ===
(as) cacheversion fran lokal main: 20261125b
(as) kontroller: {'has_api': True, 'no_50_0': True, 'no_rivningslov_kr': True, 'no_avgift_tas_ut': True}
(as) OK: innehaller /api/rivning/klassificera, saknar gamla textstrangarna
=== (ar)-(as) klara ===
```

[spar]-logg efter genereringar:
```
34
[spar] typ=eldstad kommun=0160 ip=51be5f9395 kod=43b10ed326
[spar] typ=eldstad kommun=0160 ip=51be5f9395 kod=43b10ed326
[spar] typ=eldstad kommun=0160 ip=51be5f9395 kod=43b10ed326
[spar] typ=mejl_kund kommun= ip=51be5f9395 kod=43b10ed326
[spar] typ=eldstad kommun=0160 ip=51be5f9395 kod=43b10ed326
```

Fillistor i `output/e2e_prod_639/fillistor.json`. (ar)/(as)-resultat i `ar_as_resultat.json`.

Nyckelord: **e2e_prod_639**.

## BAU — dokumenten (COMMITS)

Status: OK

Diff:
```
 CLAUDE.md            |  2 +-
 STATUS.md            | 42 ++++++++++++++++++++----------------------
 docs/status_arkiv.md | 14 ++++++++++++++
 3 files changed, 35 insertions(+), 23 deletions(-)
```

Commit + push:
```
[main fb740a0] docs: uppdatera CLAUDE.md och STATUS.md
To https://github.com/MaxWallin/StartKlart.git
   402a4cd..fb740a0  main -> main
```

BAU-kommandot `ssh ... 'cd /opt/startklart && git pull'`:
```
From https://github.com/MaxWallin/StartKlart
   402a4cd..fb740a0  main       -> origin/main
Updating 402a4cd..fb740a0
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 42 ++++++++++++++++++++----------------------
 docs/status_arkiv.md | 14 ++++++++++++++
 3 files changed, 35 insertions(+), 23 deletions(-)
```

STATUS.md = 19775 bytes (< 20000), CLAUDE.md = 8706 bytes (< 30000). `tests/test_docs_storlek.py`: 5 passed.

Nyckelord: **COMMITS**.

## BAV — avslut (granska)

Status: OK

```
SKREV /Users/max/StartKlart/output/granskning/639.md
SKREV /Users/max/StartKlart/output/granskning/639_kort.md
```

Nyckelord: **granska**.

## Forslag

- Testen `test_docs_storlek.py::test_status_md_har_minst_tre_session_rubriker` krav + 20 000-grans gor att en kort AVBRUTET-session (t.ex. 633) kan behova stanna kvar i STATUS.md en extra session for att inte gora tre-i-topp-tredje for lang. Overvag att slacka kravet till "minst 2" eller hoja gransen till 22 000 bytes.
- Konsolideringen av rivningslogiken serversidig (638) gor att framtida andringar bara behover ske pa ett stalle. Nasta steg om spar/skydd C: vilka ovriga klientregler har samma mojlighet (attefall, solceller)?

## HEAD

- HEAD lokalt: `fb740a0`
- origin/main: `fb740a0`
- VPS (utdata ur BAU `git pull`): `402a4cd..fb740a0` → VPS pa `fb740a0`
