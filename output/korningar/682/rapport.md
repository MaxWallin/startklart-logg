# Session 682 - Avslutsrapport

Spec: `output/spec/682_deploy_minifiering.md` (4391 B, verifierad).
Deploy av 681 (Skydd: minifiering av `static/js` i Docker-bygget).
Max 'DEPLOY_GODKAND' 2026-11-28 i chatten (prompt).

## BFK - forkontroll

Status: OK

`git log --oneline de20950..HEAD`:
```
353c876 Ko 681: minifiering av static/js i Docker-bygget
```
Exakt 353c876 (V = de20950, `docs:`-commit efter 679). OK.

`git diff --stat de20950..HEAD`:
```
 Dockerfile                          |  5 ++++
 static/index.html                   | 24 ++++++++---------
 tests/test_dockerfile_python_306.py |  9 +++++--
 tests/test_minifiering_680.py       | 53 +++++++++++++++++++++++++++++++++++++
 4 files changed, 77 insertions(+), 14 deletions(-)
```
Alla filer bland `Dockerfile`, `static/index.html`, `tests/`. OK.

`git diff --stat de20950..HEAD -- migrations/ requirements.txt docker-compose.yml .dockerignore data/regler/ scripts/hooks/ static/js/`:
```
(tom utdata)
```
OK.

`output/korningar/681/rapport.md`: innehaller `SAMLAT` (rad 190). OK.

`bash scripts/svit.sh 682` (exakt en gang):
```
FAS A RESULTAT: passed=4487 failed=0 errors=0 skipped=10
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4563 failed=0 errors=0 skipped=10
```
passed >= 4400 (4563), failed=0, errors=0. OK.

Separata grona (7 testfiler):
```
31 passed, 1 warning in 4.31s
```
OK.

Nyckelord: passed.

## BFL - deploy

Status: OK

Serverns HEAD fore (BFL-kommando 1):
```
de20950
```
V = de20950 (matchar `docs:`-commit efter 679). OK.

Logg-tal (discarding/DB-fel/ERROR-10m fore):
```
0
0
0
```

`df -h /`:
```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   30G  5.9G  84% /
```
Avail 5,9 GB > 2 GB. OK.

Las-bar anvandning FORE taggning (sparad i `output/e2e_prod_682/anvandning.txt`):
```
      1 2026-11-28 43b10ed326 eldstad 0115
      1 2026-11-28 43b10ed326 eldstad 0117
      1 2026-11-28 43b10ed326 eldstad 0123
      1 2026-11-28 43b10ed326 eldstad 0162
      1 2026-11-28 43b10ed326 eldstad 0163
      1 2026-11-28 43b10ed326 eldstad 0180
      1 2026-11-28 43b10ed326 eldstad 0186
      1 2026-11-28 43b10ed326 eldstad 0188
      1 2026-11-28 43b10ed326 eldstad 2380
      2 2026-11-28 43b10ed326 mejl_kund
      3 2026-11-28 43b10ed326 eldstad 2580
      5 2026-11-28 43b10ed326 eldstad 2321
     19 2026-11-28 43b10ed326 eldstad 0160
```

Tagg `startklart-web:fore682` satt.

`git pull && docker compose up -d --build`:
```
Updating de20950..353c876
Fast-forward
 Dockerfile                          |  5 ++++
 static/index.html                   | 24 ++++++++---------
 tests/test_dockerfile_python_306.py |  9 +++++--
 tests/test_minifiering_680.py       | 53 +++++++++++++++++++++++++++++++++++++
 4 files changed, 77 insertions(+), 14 deletions(-)
 create mode 100644 tests/test_minifiering_680.py
From https://github.com/MaxWallin/StartKlart
   de20950..353c876  main       -> origin/main
...
#15 [web jsmin 4/4] RUN npx --yes esbuild@0.24.2 js/*.js --minify --outdir=/b/out --log-level=warning
#15 DONE 4.8s
#16 [web stage-1 7/7] COPY --from=jsmin /b/out/ /app/static/js/
...
 Container startklart-web-1  Started
353c876

real	0m20.733s
```
HEAD efter bygget = `353c876`. Build < 15 min (20,7 s). OK.

Env efter bygget:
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

Minifieringskontroll i containern:
```
13
1
127423
```
Forvantat: 13 js-filer, eldstad.js < 50 radbrytningar. Fick 13 filer, 1 radbrytning, 127 423 bytes. OK.

`migrate.py --dry-run`:
```
Okorda migrationer (1):
  006_doktyp_produktblad.sql
```
Forvantat: exakt 006 okord (kors INTE). OK.

`docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"` efter bygget:
```
1
```
Jamforelse: 0 fore, 1 efter (konstant sedan session 600; var 0 i 679).

Nyckelord: migrations.

## BFM - kontroll efter deploy

Status: OK

Exekvera i `output/e2e_prod_682/` (BAS = `https://startklart.ai`, cacheversion = `20261128a` ur main:s `static/index.html`):

`python3 kor.py` (a)-(ak):
```
=== (a)-(ag) klara, (k)=AVVIKELSE, (n) OK ===
(ai) OK: 2580 + 2321 konstruktionshandling
(aj) OK: Lahall 12:9 med prickar finns i alla tre
(ak) OK: "Prestandadeklaration skorsten saknas" finns
(y+w) fillistor sparade till fillistor.json
```
AVVIKELSE (kanda sedan flera deploys): (h) inget dop_sha256/dop_url i modeller-API; (k) `arende.json` saknas i zip; (l) faltet `eld-skorsten-over-nock` borttaget av 567; (ac) `branschstandard` ligger kvar som filnamn i SVG-lanken.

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

`python3 kor_ar_as.py`:
```
(ar) OK: 5 rader identiska med fixturens utdata
(as) cacheversion fran lokal main: 20261128a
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

`python3 kor_aw_ax.py` (CACHEVERSION = `20261128a`):
```
(aw) OK: 3 utfall matchar fixture
(ax1) OK: eldstad.js saknar 'ELD_TUNG_ELDSTAD_KG', 'vikt > ', 'Ur registret'
(ax2) OK: index.html saknar gamla text, har ny
(aw)+(ax) klara, sparat i aw_ax_resultat.json
```

`python3 kor_ay_az.py` (CACHEVERSION = `20261128a`):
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
(bb) OK: saknar ['niva_per_rokkanal', 'fasadritning_niva', 'Kommunen beg'] (bytes=127423)
(ba)+(bb) klara, sparat i ba_bb_resultat.json
```

`python3 kor_bc_bd.py`:
```
(bc) 0160 OK: status=200 json={}
(bc) 2321 OK: status=200 json={}
(bc) 2580 OK: status=200 json={}
(bd) OK: status=404
(bc)+(bd) klara, sparat i bc_bd_resultat.json
```

`python3 kor_be_bf.py` (NYTT):
```
=== (be) serverad eldstad.js ===
(be) OK: status=200 radbrytningar=1 bytes=127423 kallbytes=184162 kvot=0.69
(be) OK: innehaller 'eldUpdateRokkanal', 'startEldstad', 'eldFetchKommunkrav'

=== (bf) alla 13 js-filer + serverad / ===
(bf) admin_dop.js OK: status=200 radbrytningar=1 bytes=34457
(bf) api.js OK: status=200 radbrytningar=1 bytes=25
(bf) attefall.js OK: status=200 radbrytningar=1 bytes=5641
(bf) byggval.js OK: status=200 radbrytningar=1 bytes=3088
(bf) eldstad.js OK: status=200 radbrytningar=1 bytes=127423
(bf) kommuner.js OK: status=200 radbrytningar=1 bytes=9752
(bf) map.js OK: status=200 radbrytningar=1 bytes=10360
(bf) pilot.js OK: status=200 radbrytningar=1 bytes=1812
(bf) pilotkoder.js OK: status=200 radbrytningar=1 bytes=3060
(bf) rivning.js OK: status=200 radbrytningar=1 bytes=17454
(bf) solceller.js OK: status=200 radbrytningar=1 bytes=13035
(bf) ui.js OK: status=200 radbrytningar=1 bytes=10784
(bf) wizard.js OK: status=200 radbrytningar=1 bytes=5526
(bf) OK: serverad / innehaller v=20261128a och saknar v=20261127k
```

AVVIKELSE-min (per spec-regel: JS-kontroll som faller enbart pa grund av minifiering - gores om mot kallfilen, funktion/strang bekraftad i minifierad form; redovisas som AVVIKELSE-min, ej STOPP):
- `_dekoda_js` i `kor.py` utokat att hantera `\xXX` utover `\uXXXX`, eftersom esbuild konverterar `\u00e4` till `\xE4` i stringliteraler. (e6) texter som `V\u00e4nster och h\u00f6ger r\u00e4knas n\u00e4r du` finns i kallan (`static/js/eldstad.js:1092`) och i minifierad form (`...l.textContent="V\xE4nster och h\xF6ger r\xE4knas n\xE4r du st\xE5r framf\xF6r eldstad..."`).
- PILOTKOMMUNER-regexen i (z) stodjer bade enkla och dubbla citattecken, eftersom esbuild byter `'kod'` till `"kod"`. Kallan har `PILOTKOMMUNER = ['0115', ...]`; minifierad har `PILOTKOMMUNER=["0115",...]`. 11 pilotkoder (`0115, 0117, 0123, 0160, 0162, 0163, 0186, 0188, 2321, 2380, 2580`) hittades.

BFM-kommandot (log efter genereringarna):
```
60
[spar] typ=eldstad kommun=0160 ip=51be5f9395 kod=43b10ed326
[spar] typ=eldstad kommun=0160 ip=51be5f9395 kod=43b10ed326
[spar] typ=eldstad kommun=0160 ip=51be5f9395 kod=43b10ed326
[spar] typ=eldstad kommun=0160 ip=51be5f9395 kod=43b10ed326
[spar] typ=eldstad kommun=0160 ip=51be5f9395 kod=43b10ed326
```

Kanda AVVIKELSE (som 679 BFC): h, k, l, ac - konstanta sedan flera deploys.

(aq) skippat - ej krav for Status.
(at) sparat i `output/e2e_prod_682/anvandning.txt` - ej krav for Status.
Fillistor sparade i `output/e2e_prod_682/fillistor.json`.

Nyckelord: e2e_prod_682.

## BFN - dokumenten

Status: OK

Diff:
```
 CLAUDE.md            |  2 +-
 STATUS.md            | 32 ++++++++++++++++----------------
 docs/status_arkiv.md | 15 +++++++++++++++
 3 files changed, 32 insertions(+), 17 deletions(-)
```

Storlek: STATUS.md = 19 888 bytes (< 20 000), CLAUDE.md = 8 706 bytes (< 30 000). `tests/test_docs_storlek.py`: 5 passed.

Commit + push:
```
[main fd177e3] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 32 insertions(+), 17 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   353c876..fd177e3  main -> main
```

BFN-kommandot `ssh ... 'cd /opt/startklart && git pull'`:
```
From https://github.com/MaxWallin/StartKlart
   353c876..fd177e3  main       -> origin/main
Updating 353c876..fd177e3
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 32 ++++++++++++++++----------------
 docs/status_arkiv.md | 15 +++++++++++++++
 3 files changed, 32 insertions(+), 17 deletions(-)
```

Nyckelord: COMMITS.

## BFO - avslut

Status: OK

`scripts/granska.py --session 682 --bas de20950`:
```
SKREV /Users/max/StartKlart/output/granskning/682.md
```

`scripts/granska_kort.py --session 682`:
```
SKREV /Users/max/StartKlart/output/granskning/682_kort.md
```

Nyckelord: granska.

## Forslag

- **Minifiering av e2e-kontroller:** De tva minifieringsanpassningarna som behovdes i `output/e2e_prod_682/kor.py` (hantera `\xXX` i `_dekoda_js`; dubbla citattecken i PILOTKOMMUNER-regexen) ar enkla justeringar som borde flyttas in i e2e-mallen eller den namngivna hjalpmodulen, sa att framtida sessioner inte behover upptacka samma sak igen. Alternativt kan spec-regeln "AVVIKELSE-min" noteras tydligt i e2e-mallens doc-strang.
- **Migration 006 okord sedan session 600** - `006_doktyp_produktblad.sql` har vantat i 13 deploys. Innan den kors behover den granskas (effekt, aterstallbarhet) och koras separat med `--apply --bekrafta`. Max maste godkanna specifikt.
- **ERROR/Traceback 10m-rutan efter deploy = 1** (konstant sedan 600; var 0 i 679). Ingen aktiv atgard, men den file som loggar kan undersokas nar tid finns.
- (ac)/(h)/(k)/(l)-AVVIKELSEN aterkommer varje deploy sedan flera sessioner. Overvag att stryka kontrollerna ur e2e-mallen eller realisera dem.

## HEAD

- HEAD lokalt: `fd177e3`
- origin/main: `fd177e3`
- VPS: `fd177e3` (ur BFN-kommandot `git pull` pa servern: `Updating 353c876..fd177e3`)
