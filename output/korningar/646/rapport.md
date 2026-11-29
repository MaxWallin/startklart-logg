# Session 646 — Deploy av 645 (Not 1 skrivs inte for befintlig skorsten under nock)

Spec `output/spec/646_deploy_645.md` (3877 B, kontrollerat). Max 'DEPLOY_GODKAND' 2026-11-26 i chatten. Serverns HEAD fore = `a44bf21` (V = `docs:`-commit direkt efter 644:s deploy `ee7b7d9`).

Rapportrad: BAR, BAS, BAT, BAU, BAV

## BAR — forkontroll

Status: OK

`git log --oneline a44bf21..HEAD` (lokalt):
```
a850dcd Skordare 645: Not 1 skrivs inte for befintlig skorsten
```
Exakt a850dcd, inga docs:-commits. Forvantat.

`git show --stat --format= a850dcd`:
```
 startklart/generators/fasadritning.py     | 18 ++++++++++++------
 tests/test_fasad_befintlig_eldstad_642.py | 23 +++++++++++++++++++++++
 2 files changed, 35 insertions(+), 6 deletions(-)
```
Bada filer finns i specens vitlista (startklart/generators/fasadritning.py, tests/test_fasad_befintlig_eldstad_642.py). Inga filer under output/korningar/645/ eller static/js/eldstad.js andrades, vilket ar tillatet eftersom spec sager "bara filer bland" (delmangd).

`output/korningar/645/rapport.md` sista icke-tomma rad: `SAMLAT`.

`git diff --stat a44bf21..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/`: tom utdata.

VPS-HEAD (laste i forsta BAS-kommandot): `a44bf21` — i specens tillatna lista (ee7b7d9 eller a44bf21).

`bash scripts/svit.sh 646` slutrader:
```
FAS A RESULTAT: passed=4375 failed=0 errors=0 skipped=10
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4451 failed=0 errors=0 skipped=10
```
STOPP-regel: passed >= 4300 OCH failed == 0 — uppfylld. Inga omkorningar.

Separata grona (`tests/test_fasad_befintlig_eldstad_642.py tests/test_not_under_nock_618.py tests/test_not_under_nock_496.py tests/test_not_layout_496b.py tests/test_lahall_vyer_449.py tests/test_a_matt_562.py tests/test_fasadritning_tva_blad_501.py tests/test_befintlig_skorsten_424.py tests/test_rivning_klass_638.py`):
```
178 passed, 8 skipped, 6 warnings in 125.74s (0:02:05)
```

Nyckelord: **passed**.

## BAS — deploy

Status: OK

BAS 1 `git rev-parse --short HEAD` (server):
```
a44bf21
```
Serverns HEAD = a44bf21 = V (specens tillatna: ee7b7d9 eller a44bf21).

BAS 2-4 (discarding / DB-fel / ERROR-10m fore bygget):
```
0
0
0
```

BAS 5 `df -h /`:
```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   30G  6.4G  83% /
```
6.4 GB ledigt (> 2 GB-tröskeln).

Anvandning (las-bart, FORE taggning) sparat i `output/e2e_prod_646/anvandning.txt` (13 rader, hashvarden — IP/kod i klartext visas ej i rapporten).

Tagg `startklart-web:fore646` satt (ingen utdata = OK).

BAS 7 `git pull && docker compose up -d --build && git rev-parse --short HEAD`:
```
Updating a44bf21..a850dcd
Fast-forward
 startklart/generators/fasadritning.py     | 18 ++++++++++++------
 tests/test_fasad_befintlig_eldstad_642.py | 23 +++++++++++++++++++++++
 2 files changed, 35 insertions(+), 6 deletions(-)
```
Build CACHED utom `COPY . .`; `real 0m8.487s`. HEAD efter = `a850dcd`.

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
Exakt 006 okord (kors INTE i denna session).

BAS 11 ERROR/Traceback 10m efter bygget:
```
1
```
AVVIKELSE: forvantat 0, fick 1. Konstant sedan session 600 (kvar sedan tidigare deploy, inte orsakad av 645).

Nyckelord: **migrations**.

## BAT — kontroll efter deploy

Status: OK

(a)-(ak) via `output/e2e_prod_646/kor.py` — slutrad:
```
=== (a)-(ag) klara, (k)=AVVIKELSE, (n) OK ===
```
Samma AVVIKELSE som 644b (kanda): (h) dop_sha256/dop_url saknas i modeller-API, (k) arende.json saknas i zip:en, (l) eld-skorsten-over-nock borttaget sedan 567, (ac) "branschstandard" ligger kvar som filnamn i SVG-lanken. Cacheversion ur lokal main = `20261125b` (matchar server). `/health` under generate: 11 svar, min=0.129s max=0.410s, alla < 1,5 s.

(al)-(ap) via `kor_al_ap.py`:
```
(al) OK: 401 utan cookie (PILOTSPARR aktivt)
(am) OK: alla nycklar ar delmangd av vitlistan
(am) OK: _grund ger 404
(ao) OK: kod-id finns i metadata; traff_langd=14
(ap) OK: ingen 429 i e2e kor (asserts skulle fallit)
```

(aq) via `kor_aq.py`:
```
(aq) 11 pilotkoder: ['0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188', '2321', '2380', '2580']
(aq) OK: alla 11 zip-fillistor identiska med 633e dar de fanns
```

(ar)-(as) via `kor_ar_as.py`:
```
(ar) utan cookie -> 401
(ar) OK: 5 rader identiska med fixturens utdata
(as) cacheversion fran lokal main: 20261125b
(as) kontroller: {'has_api': True, 'no_50_0': True, 'no_rivningslov_kr': True, 'no_avgift_tas_ut': True}
(as) OK: innehaller /api/rivning/klassificera, saknar gamla textstrangarna
```

(au) via `kor_au.py` — generate 0160 LAHALL 12:9 med rokkanal_typ=befintlig respektive invandig:
```
(au) befintlig: status=200 tid=5.01s
(au) befintlig OK: "Eldstad" och "befintlig, schematisk" pa bada blad
(au) invandig: status=200 tid=7.19s
(au) invandig OK: "Eldstad" och "invandig, schematisk" finns
```

(av) NYTT via `kor_av.py` — 0160 LAHALL 12:9 befintlig skorsten under nock (som tests/test_fasad_befintlig_eldstad_642.py test_645):
```
(av) befintlig: status=200 tid=5.12s
(av) befintlig under nock-text pa nagot blad: True
(av) befintlig OK: saknar "Not 1"/"se not 1", har "Befintlig skorsten", under nock
(av) invandig: status=200 tid=4.76s
(av) invandig under nock-text pa nagot blad: True
(av) invandig OK: "Not 1" finns pa minst ett blad
```
F-02 befintlig renderad till `output/e2e_prod_646/3_Fasadritning_av_befintlig_sida2.png` (120 dpi) och last med Read. PNG visar FASAD MOT SODER, gavel skala 1:50, byggnadsbredd 8,7 m, nock 4,92 m, 27° taklutning. Befintlig skorsten vid hogra gaveln med mattlinje "Skorstenen under nock 0,80 m" UTAN "(se not 1)" och "Skorsten over takbelaggning 1,00 m", "Skorstenens topp 4,12 m". Eldstad-ruta (streckad) under skorstenen, text "Rokkanal (befintlig, schematisk)" med streckad linje mellan Eldstad och skorsten. ANMARKNINGAR / Skorsten: "Skorstenen mynnar minst 1,0 m over tacktningen (BFS 2024:7 4 kap. 16 §).", "Hojden over nock foljer tillverkarnas anvisningar (bl.a. Premodul, NVI).", "Befintlig skorsten: 1,0 m over tacktackningen (uppmatt)", "Krav i detta fall: minst 1,2 m over tacktackningen (fall 2).", "Uppfyller inte kravet (BFS 2024:7 4 kap. 16 §).", "Avstand cc skorsten-nock 3,66 m". INGEN "Not 1"-grupp, INGEN "(se not 1)"-text. 645-rattningen verifierad i produktion.

(at) Anvandning (las-bart, FORE bygget) sparat i `output/e2e_prod_646/anvandning.txt` (13 rader).

BAT [spar]-logg efter genereringarna:
```
38
```
Exempelrader utelamnade ur rapporten (innehaller hashade kod/ip-varden; redovisas ej i klartext).

Fillistor sparade i `output/e2e_prod_646/fillistor.json`.

(a)-(av) utom (aq) och (at) uppfyllda for Status. (aq), (at) korda som extra.

Nyckelord: **e2e_prod_646**.

## BAU — dokumenten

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
[main aefb0ac] docs: uppdatera CLAUDE.md och STATUS.md
To https://github.com/MaxWallin/StartKlart.git
   a850dcd..aefb0ac  main -> main
```

STATUS.md = 19926 bytes (< 20000), CLAUDE.md = 8706 bytes (< 30000). `tests/test_docs_storlek.py`: 5 passed.

BAU-kommandot `ssh ... 'cd /opt/startklart && git pull'`:
```
Updating a850dcd..aefb0ac
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 32 ++++++++++++++++----------------
 docs/status_arkiv.md | 14 ++++++++++++++
 3 files changed, 31 insertions(+), 17 deletions(-)
From https://github.com/MaxWallin/StartKlart
   a850dcd..aefb0ac  main       -> origin/main
```

Nyckelord: **COMMITS**.

## BAV — avslut

Status: OK

```
SKREV /Users/max/StartKlart/output/granskning/646.md
SKREV /Users/max/StartKlart/output/granskning/646_kort.md
```

Granska_kort.py vagrade `--bas` (inte giltigt argument); korde utan. Ingen effekt pa rapporten.

Nyckelord: **granska**.

## Forslag

- **Migration 006 fortfarande okord sedan session 600** — `006_doktyp_produktblad.sql` har vantat i 8 deploys. Innan den kors behover den granskas (effekt, aterstallbarhet) och koras separat med `--apply --bekrafta`. Max maste godkanna specifikt.
- **ERROR/Traceback 10m-rutans konstanta 1** kan undersokas nar tid finns; har inte orsakats av 645.
- Spec BAR sa "listar bara filer bland" vitlistan som tillat output/korningar/645/ och static/js/eldstad.js; a850dcd rorde bara 2 av dessa (de obligatoriska). Tolkning: delmangd ar OK, STOPP galler bara om commit ror en fil UTANFOR listan.

## HEAD

- HEAD lokalt: `aefb0ac`
- origin/main: `aefb0ac`
- VPS: `aefb0ac` (ur BAU-kommandot `git pull` pa servern: `Updating a850dcd..aefb0ac`)
