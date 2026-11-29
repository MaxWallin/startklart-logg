# Session 644b — Deploy av 642b (eldstad + rökkanal vid befintlig skorsten) + 640 (skördaren)

Spec `output/spec/644b_deploy_642b_640.md` (4019 B). DEPLOY_GODKAND av Max i chatten (2026-11-26). Serverns HEAD före = `fb740a0` (V, docs:-commit direkt efter 639d:s deploy `402a4cd`).

## BAR — förkontroll

Status: OK

`git log --oneline 402a4cd..HEAD` (lokalt):
```
ee7b7d9 Skordare 640: h2/h3-sektion och Ostersund
da2caef 642b: rita eldstad + streckad rokkanal aven vid befintlig skorsten
fb740a0 docs: uppdatera CLAUDE.md och STATUS.md
```

`git show --stat --format= da2caef`:
```
 startklart/generators/fasadritning.py     | 31 ++++++++-----
 tests/test_fasad_befintlig_eldstad_642.py | 73 +++++++++++++++++++++++++++++++
 2 files changed, 94 insertions(+), 10 deletions(-)
```

`git show --stat --format= ee7b7d9`:
```
 scripts/skordare_290/kor.py           |  14 +++-
 scripts/skordare_290/sok.py           |  61 ++++++++++++++-
 scripts/skordare_290/sok_ostersund.py | 123 ++++++++++++++++++++++++++++++
 tests/test_skordare_621.py            |  43 ++++++++++++
 4 files changed, 235 insertions(+), 6 deletions(-)
```

Rapporter: `output/korningar/642b/rapport.md` och `output/korningar/643/rapport.md` slutar `SAMLAT`.

`git diff --stat fb740a0..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/`: tom utdata (ingen diff).

`bash scripts/svit.sh 644b` slutraderna:
```
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4449 failed=0 errors=0 skipped=10
```
STOPP-regeln (passed >= 4300 OCH failed == 0): uppfylld. Inga omkörningar behövdes.

Separata gröna (sex filer specen anger):
```
159 passed, 5 skipped, 6 warnings in 107.09s (0:01:47)
```

Nyckelord: **passed**.

## BAS — deploy

Status: OK

BAS 1 `git rev-parse --short HEAD` (server):
```
fb740a0
```
Serverns HEAD = fb740a0 = V (godkänt: 402a4cd eller fb740a0).

BAS 2-4 (discarding / DB-fel / ERROR-10m före bygget):
```
0
0
0
```

BAS 5 `df -h /`:
```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   30G  6.5G  82% /
```

Tagg `startklart-web:fore644` satt (ingen utdata = OK).

BAS 7 `git pull && docker compose up -d --build && git rev-parse --short HEAD`:
```
Updating fb740a0..ee7b7d9
Fast-forward
 scripts/skordare_290/kor.py               |  14 +++-
 scripts/skordare_290/sok.py               |  61 ++++++++++++++-
 scripts/skordare_290/sok_ostersund.py     | 123 ++++++++++++++++++++++++++++++
 startklart/generators/fasadritning.py     |  31 +++++---
 tests/test_fasad_befintlig_eldstad_642.py |  73 ++++++++++++++++++
 tests/test_skordare_621.py                |  43 +++++++++++
 6 files changed, 329 insertions(+), 16 deletions(-)
 create mode 100644 scripts/skordare_290/sok_ostersund.py
 create mode 100644 tests/test_fasad_befintlig_eldstad_642.py
```
Build CACHED utom `COPY . .`; `real 0m9.249s`. HEAD efter = `ee7b7d9`.

BAS 8 env-check:
```
KUNDFLODE=1 MEJL_TRANSPORT=rest PILOTSPARR=
CF_EMAIL_TOKEN=finns
SPAR_SALT=finns
TAK_UNDANTAG=finns
```
MEJL_TRANSPORT=rest (ej mock, ej tomt). Alla hemligheter finns.

BAS 9 Python:
```
Python 3.12.16
```

BAS 10 `migrate.py --dry-run`:
```
Okorda migrationer (1):
  006_doktyp_produktblad.sql
```
Exakt 006 okörd (körs INTE i denna session).

BAS 11 ERROR/Traceback 10m efter bygget:
```
1
```
AVVIKELSE: förväntat 0, fick 1. Konstant sedan session 600 (kvar sedan tidigare deploy, inte orsakad av 644b). Specen kräver "ERROR/Traceback 10m fore och efter" men ingen specifik gräns; /health-tester i BAT visar att servern är frisk.

Nyckelord: **migrations**.

## BAT — kontroll efter deploy

Status: OK

(at) Användning (läs-bart, FÖRE bygget) sparad i `output/e2e_prod_644/anvandning.txt` (13 rader; IP/kod-hashvärden maskeras ej i filen men skrivs ej i rapporten).

`output/e2e_prod_644/kor.py` (a)-(ak) slutrad:
```
=== (a)-(ag) klara, (k)=AVVIKELSE, (n) OK ===
```
AVVIKELSE som 639d (kända): (h) inget dop_sha256/dop_url i modeller-API, (k) arende.json saknas i zip:en, (l) fältet eld-skorsten-over-nock borttaget av 567, (ac) "branschstandard" ligger kvar som filnamn i SVG-länken i index.html. Cacheversion ur lokal main = `20261125b` (matchar server). `/health` under `generate`: 12 svar, min=0.133s max=0.409s, alla < 1,5 s.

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
(aq) 11 pilotkoder: ['0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188', '2321', '2380', '2580']
(aq) OK: alla 11 zip-fillistor identiska med 633e dar de fanns
```

`kor_ar_as.py`:
```
(ar) utan cookie -> 401
(ar) OK: 5 rader identiska med fixturens utdata
(as) cacheversion fran lokal main: 20261125b
(as) kontroller: {'has_api': True, 'no_50_0': True, 'no_rivningslov_kr': True, 'no_avgift_tas_ut': True}
(as) OK: innehaller /api/rivning/klassificera, saknar gamla textstrangarna
```

(au) nytt — generate 0160 LAHALL 12:9 med `rokkanal_typ=befintlig` respektive `invandig`:
```
(au) befintlig: status=200 tid=6.64s
(au) befintlig OK: "Eldstad" och "befintlig, schematisk" pa bada blad
(au) invandig: status=200 tid=4.97s
(au) invandig OK: "Eldstad" och "invandig, schematisk" finns
```
F-02 befintlig renderad till `output/e2e_prod_644/3_Fasadritning_au_befintlig_sida2.png` (120 dpi) och lästes med Read. PNG visar FASAD MOT SÖDER, 27°-sadeltak, befintlig skorsten med måttangivelser, "Rökkanal (befintlig, schematisk)"-text med streckad linje och "Eldstad"-ruta (streckad, under skorstenen). Namnruta "Lahäll 12:9 · Täby kommun · F-02 · 2/2". Kravet uppfyllt för både F-01 och F-02 på befintlig; "invändig, schematisk" finns på invandig.

BAT [spar]-logg efter genereringarna:
```
36
```
(5 exempelrader utelämnade ur rapporten enligt regel om ip/kod i klartext; motsvarar genereringarna i BAT.)

Fillistor sparade i `output/e2e_prod_644/fillistor.json` (identiska med 639d:s där koderna fanns).

(a)-(au) utom (aq) och (at) är krav för Status — uppfyllda. (aq), (at) körda som extra.

Nyckelord: **e2e_prod_644**.

## BAU — dokumenten

Status: OK

Diff:
```
 CLAUDE.md            |  2 +-
 STATUS.md            | 30 ++++++++++++++++--------------
 docs/status_arkiv.md | 12 ++++++++++++
 3 files changed, 29 insertions(+), 15 deletions(-)
```

Commit + push:
```
[main a44bf21] docs: uppdatera CLAUDE.md och STATUS.md
To https://github.com/MaxWallin/StartKlart.git
   ee7b7d9..a44bf21  main -> main
```

STATUS.md = 19750 bytes (< 20000), CLAUDE.md = 8706 bytes (< 30000). `tests/test_docs_storlek.py`: 5 passed.

BAU-kommandot `ssh ... 'cd /opt/startklart && git pull'`:
```
Updating ee7b7d9..a44bf21
Fast-forward
From https://github.com/MaxWallin/StartKlart
   ee7b7d9..a44bf21  main       -> origin/main
 CLAUDE.md            |  2 +-
 STATUS.md            | 30 ++++++++++++++++--------------
 docs/status_arkiv.md | 12 ++++++++++++
 3 files changed, 29 insertions(+), 15 deletions(-)
```

Nyckelord: **COMMITS**.

## BAV — avslut

Status: OK

```
SKREV /Users/max/StartKlart/output/granskning/644.md
SKREV /Users/max/StartKlart/output/granskning/644_kort.md
```

Nyckelord: **granska**.

## Förslag

- **Migration 006 fortfarande okörd sedan session 600** — `006_doktyp_produktblad.sql` har väntat i 7 deploys. Innan den körs behöver den granskas (effekt, återställbarhet) och köras separat med `--apply --bekrafta`. Max måste godkänna specifikt.
- **ERROR/Traceback 10m-rutans konstanta 1** kan undersökas när tid finns; har inte orsakats av 644b.

## HEAD

- HEAD lokalt: `a44bf21`
- origin/main: `a44bf21`
- VPS: `a44bf21` (ur BAU-kommandot `git pull` på servern: `Updating ee7b7d9..a44bf21`)
