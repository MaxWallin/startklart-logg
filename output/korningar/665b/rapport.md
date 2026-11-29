# Session 665b — Samlad deploy av 653/655/657/663/664 (skordare-komplement + vakten ser sessionsnamn + pilotkontroll datadriven + Skydd C2a till servern + Vald byggnad/BYA + inget registret)

Spec `output/spec/665_deploy_samlad.md` (4339 B, kontrollerat). Max 'DEPLOY_GODKAND' 2026-11-27 i chatten. Serverns HEAD fore = `aefb0ac` (V = `docs:`-commit direkt efter 646:s deploy `a850dcd`), tagg `startklart-web:fore665`. HEAD vid start lokalt = origin/main = `d65af5a`.

Rapportrad: BDF, BDG, BDH, BDI, BDJ.

## BDF — forkontroll

Status: OK

`git log --oneline aefb0ac..HEAD`:

```
d65af5a Ko 664: Vald byggnad + BYA-text + inget registret i produktvalet (647/648)
d74fe11 Ko 663: Skydd C2a konstruktionshandling pa servern
89fafdb Ko 657: pilotkontrollen datadriven ur profilerna
3b1769e Ko 655: vakten ser sessioner med bokstavssuffix
0162bb8 Skordare 653: komplettering ur sidan och sok_kommun
```

Exakt 5 commits, inga `docs:`-commits. Matchar specens vita lista.

`git diff --stat aefb0ac..HEAD` (34 filer, 1079 insertions, 256 deletions) — alla filer bland specens vitlista (`scripts/skordare_290/*`, `scripts/ko/vakt.py`, `scripts/pilotklart.py`, `startklart/rules/konstruktionshandling.py`, `startklart/routes/eldstad.py`, `static/index.html`, `static/js/eldstad.js`, `static/js/map.js`, `tests/*`). Inga filer utanfor listan.

`output/korningar/663/rapport.md` sista icke-tomma rad: `SAMLAT`.
`output/korningar/664/rapport.md`: `SAMLAT` finns pa rad 102, fore `## Forslag` pa rad 104 — matchar specens undantag (664: SAMLAT finns fore ## Forslag).

`git diff --stat aefb0ac..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/`: tom utdata.

`bash scripts/svit.sh 665` (en gang, PID-lock, EXAKT en `=== FAS A START ===` i /tmp/svit_665.log):

```
FAS A RESULTAT: passed=4433 failed=0 errors=0 skipped=10
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4509 failed=0 errors=0 skipped=10
```

Pytest-slutrader per fas:
```
4433 passed, 10 skipped, 51 warnings in 1546.94s (0:25:46)
74 passed, 22 warnings in 120.98s (0:02:00)
2 passed in 9.78s
```

STOPP-regel: passed >= 4400 OCH failed == 0 — uppfylld (4509 > 4400). Inga omkorningar.

Separata grona (`tests/test_konstruktionshandling_651.py tests/test_vald_byggnad_647.py tests/test_inget_register_648.py tests/test_frontend_kontrakt.py tests/test_cacheversion_519.py tests/test_rivning_klass_638.py tests/test_fasad_befintlig_eldstad_642.py`):

```
153 passed, 6 warnings in 7.94s
```

Playwright-slutrad: ingen separat (Playwright-testerna i fas A kors som pytest).

Nyckelord: **passed**.

## BDG — deploy

Status: OK

BDG 1 `git rev-parse --short HEAD` (server):
```
aefb0ac
```
Serverns HEAD = aefb0ac = V (specens tillatna: aefb0ac eller a850dcd). Ingen STOPP.

BDG 2-4 (discarding / DB-fel / ERROR-10m fore bygget):
```
0
0
0
```

BDG 5 `df -h /`:
```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   30G  6.3G  83% /
```
6,3 GB ledigt (> 2 GB-troskeln).

Anvandning (las-bar, FORE taggning) sparad i `output/e2e_prod_665/anvandning.txt` (13 rader; hashade varden, IP/kod i klartext visas ej i rapporten).

Tagg `startklart-web:fore665` satt (ingen utdata = OK).

BDG 7 `git pull && time docker compose up -d --build && git rev-parse --short HEAD`:
```
Updating aefb0ac..d65af5a
Fast-forward
 34 files changed, 1079 insertions(+), 256 deletions(-)
 ...
 Container startklart-web-1  Recreated
 Container startklart-web-1  Started
d65af5a

real	0m8.863s
```
Build CACHED utom `COPY . .`. HEAD efter = `d65af5a`.

BDG 8 env-check:
```
KUNDFLODE=1 MEJL_TRANSPORT=rest PILOTSPARR=
CF_EMAIL_TOKEN=finns
SPAR_SALT=finns
TAK_UNDANTAG=finns
```
MEJL_TRANSPORT=rest (ej mock, ej tomt). Alla hemligheter finns.

BDG 9 Python:
```
Python 3.12.16
```

BDG 10 `migrate.py --dry-run`:
```
Okorda migrationer (1):
  006_doktyp_produktblad.sql
```
Exakt 006 okord (kors INTE i denna session).

BDG 11 ERROR/Traceback 10m efter bygget:
```
1
```
AVVIKELSE: forvantat 0, fick 1. Konstant sedan session 600 (kvar sedan tidigare deploy, inte orsakad av denna deploy).

Nyckelord: **migrations**.

## BDH — kontroll efter deploy

Status: OK

(a)-(ak) via `output/e2e_prod_665/kor.py` — slutrad:
```
=== (a)-(ag) klara, (k)=AVVIKELSE, (n) OK ===
```
Samma AVVIKELSE som 646 (kanda): (h) dop_sha256/dop_url saknas i modeller-API, (k) arende.json saknas i zip:en, (l) eld-skorsten-over-nock borttaget sedan 567, (ac) "branschstandard" ligger kvar som filnamn i SVG-lanken. Cacheversion ur lokal main = `20261127h` (matchar server). (a)-(ak) OK.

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
(as) cacheversion fran lokal main: 20261127h
(as) kontroller: {'has_api': True, 'no_50_0': True, 'no_rivningslov_kr': True, 'no_avgift_tas_ut': True}
(as) OK: innehaller /api/rivning/klassificera, saknar gamla textstrangarna
```

(au) via `kor_au.py` — generate 0160 LAHALL 12:9 (befintlig / invandig):
```
(au) befintlig: status=200 tid=4.97s
(au) befintlig OK: "Eldstad" och "befintlig, schematisk" pa bada blad
(au) invandig: status=200 tid=4.73s
(au) invandig OK: "Eldstad" och "invandig, schematisk" finns
```

(av) via `kor_av.py` — 0160 LAHALL 12:9 befintlig skorsten under nock:
```
(av) befintlig: status=200 tid=6.85s
(av) befintlig under nock-text pa nagot blad: True
(av) befintlig OK: saknar "Not 1"/"se not 1", har "Befintlig skorsten", under nock
(av) invandig: status=200 tid=5.41s
(av) invandig under nock-text pa nagot blad: True
(av) invandig OK: "Not 1" finns pa minst ett blad
```

(aw) NYTT via `kor_aw_ax.py` — `POST /api/eldstad/konstruktionshandling`:
```
(aw) utan cookie: status=401
(aw) OK: 401 utan cookie
(aw) vikt=600 typ=invandig -> visa=True text='Konstruktionshandling tillkommer — eldstadens vikt är över 400 kg.' banner='Om eldstaden väger mer än 400 kg måste du bifoga en konstruk'
(aw) vikt=200 typ=invandig -> visa=False text='' banner='Om eldstaden väger mer än 400 kg måste du bifoga en konstruk'
(aw) vikt=200 typ=utanpaliggande -> visa=True text='Konstruktionshandling tillkommer — utanpåliggande skorsten.' banner='Om eldstaden väger mer än 400 kg måste du bifoga en konstruk'
(aw) OK: 3 utfall matchar fixture
```
Alla 3 utfall matchar `tests/fixtures/konstruktionshandling_651.json` (visa + text + banner_text_okand_vikt finns).

(ax) NYTT via `kor_aw_ax.py` — serverad `/js/eldstad.js?v=20261127h` + `/`:
```
(ax1) OK: eldstad.js saknar 'ELD_TUNG_ELDSTAD_KG', 'vikt > ', 'Ur registret'
(ax2) OK: index.html saknar gamla text, har ny
```
Serverad eldstad.js saknar `ELD_TUNG_ELDSTAD_KG`, `vikt > ` och `Ur registret`. Serverad index.html saknar `Registret svarar inte` och `Min modell finns inte i registret`, och innehaller `Produktinformationen kan inte laddas`.

BDH [spar]-logg efter genereringarna:
```
38
```
5 exempelrader utelamnade ur rapporten i klartext (innehaller hashade kod/IP-varden; redovisas ej i klartext).

Fillistor sparade i `output/e2e_prod_665/fillistor.json` (nycklar: `ab`, `ae`, `af`, `ah_0160_over_nock`, `ah_2321_under_nock`, `ai_tung_eldstad_konstruktionshandling`, `aj_fallet`, `aj_status`, `ak_2321_utan_dop_skorsten_saknade`, `gamla_5`, `nya_3`). (aw)/(ax)-resultat i `output/e2e_prod_665/aw_ax_resultat.json`.

(a)-(ax) utom (aq) och (at) uppfyllda for Status. (aq) och (at) korda som extra.

Nyckelord: **e2e_prod_665**.

## BDI — dokumenten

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
[main 7c8a882] docs: uppdatera CLAUDE.md och STATUS.md
To https://github.com/MaxWallin/StartKlart.git
   d65af5a..7c8a882  main -> main
```

STATUS.md = 19938 bytes (< 20000), CLAUDE.md = 8706 bytes (< 30000). `tests/test_docs_storlek.py`: 5 passed.

BDI-kommandot `ssh ... 'cd /opt/startklart && git pull'`:
```
From https://github.com/MaxWallin/StartKlart
   d65af5a..7c8a882  main       -> origin/main
Updating d65af5a..7c8a882
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 32 ++++++++++++++++----------------
 docs/status_arkiv.md | 14 ++++++++++++++
 3 files changed, 31 insertions(+), 17 deletions(-)
```

Nyckelord: **COMMITS**.

## BDJ — avslut

Status: OK

`scripts/granska.py --session 665 --bas aefb0ac`:
```
SKREV /Users/max/StartKlart/output/granskning/665.md
```

`scripts/granska_kort.py --session 665`:
```
SKREV /Users/max/StartKlart/output/granskning/665_kort.md
```

Nyckelord: **granska**.

## Forslag

- **Migration 006 fortfarande okord sedan session 600** — `006_doktyp_produktblad.sql` har vantat i 9 deploys. Innan den kors behover den granskas (effekt, aterstallbarhet) och koras separat med `--apply --bekrafta`. Max maste godkanna specifikt.
- **ERROR/Traceback 10m-rutans konstanta 1** kan undersokas nar tid finns; har inte orsakats av 665.
- (ac)-AVVIKELSEN "branschstandard" ligger kvar som filnamn i SVG-lanken i index.html sedan flera deploys. Ingen effekt pa kunden, men AVVIKELSE varje gang. Overvag att byta namn pa SVG-filen.
- (h)/(k)/(l)-AVVIKELSEN aterkommer varje deploy (modeller-API saknar dop_sha256/dop_url, zip saknar arende.json, eld-skorsten-over-nock borttaget sedan 567). Overvag att stryka kontrollerna ur e2e-mallen eller realisera dem.

## HEAD

- HEAD lokalt: `7c8a882`
- origin/main: `7c8a882`
- VPS: `7c8a882` (ur BDI-kommandot `git pull` pa servern: `Updating d65af5a..7c8a882`)
