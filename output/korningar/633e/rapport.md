# Session 633e - Deploy av 631/632/632b + 633b/633d (kopieringsskydd steg 1)

Spec `output/spec/633e_deploy_skydd.md` (4222 B - bekraftad med `wc -c`).
Max 'DEPLOY_GODKAND' 2026-11-25 i chatten.
V = `d9baa85` (VPS-HEAD ur `output/korningar/625/rapport.md`).

---

## AYV - forkontroll

Status: OK.
Nyckelord: passed.

Ko:
```
$ ls /Users/max/StartKlart/output/ko/633d/KLAR
/Users/max/StartKlart/output/ko/633d/KLAR
$ tail -5 /Users/max/StartKlart/output/korningar/633d/rapport.md
HEAD main: 0bec1463adb0fb77d4333d2f3a94e4354da23873
origin/main: 0bec1463adb0fb77d4333d2f3a94e4354da23873
git branch --show-current: main
VPS ej kontrollerad.
SAMLAT
```

Commits sedan V:
```
$ git log --oneline d9baa85..HEAD
0bec146 Test 591 foljer cacheversionen (633d)
0c74f8a Skydd 633b: Request-injektion + cacheversion
e87cc3e docs: uppdatera CLAUDE.md och STATUS.md
862e549 Skydd 632b: tak-undantag for e2e
ffc360d Skydd 632 AXW: tak per pilotkod (40 gen/dygn, 12 kommuner/dygn, 429 i eldstad.js)
6f8657d Skydd 632 AXV: kommunkrav-vitlista (bara fasad*-nycklar till klient, _grund 404)
ce13f2d Skordare 631 AXS: kod-id i PDF (contextvar + generatorer)
6685b1a Skordare 631 AXR: sparlogg per generering
e40cc41 Skordare 631 AXQ: pilotsparr pa oppna routes
34fc6fa Skordare 627b: innehallskontroll alla vagar + avvisning filtyper/vagar
0d3cb2e Skordare 3b: gzip-sitemaps, robots per URL, WebSearch-vag, 0114 (627)
```
Alla commits ar antingen 627/627b/628 (0d3cb2e, 34fc6fa), 631 (e40cc41, 6685b1a, ce13f2d), 632 (6f8657d, ffc360d), 632b (862e549), 633b (0c74f8a), 633d (0bec146) eller `docs:` (e87cc3e). Inga oforvantade.

Spar-diff:
```
$ git diff --stat d9baa85..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/
(tom)
```

Sviten (EXAKT EN GANG, `bash scripts/svit.sh 633e`):
```
$ grep -E "SVIT RESULTAT|FAS A RESULTAT|FAS B RESULTAT|FAS B1 RESULTAT|FAS B2 RESULTAT" /tmp/svit_633e.log
FAS A RESULTAT: passed=4260 failed=0 errors=0 skipped=10
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4336 failed=0 errors=0 skipped=10
```
STOPP-regeln (passed >= 4300 OCH failed == 0): uppfylls (4336 passed, 0 failed, 0 errors). Inga omkorningar behovdes.

---

## AYW - miljo och deploy

Status: OK (AVVIKELSE: 1 ERROR/Traceback i 10m efter bygget, konstant sedan 600; PILOTSPARR= tom i env men pilotsparren ar aktiv via default - 401 i (al)).
Nyckelord: migrations.

Server-HEAD fore bygget (forvantat V = `d9baa85`):
```
$ ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
d9baa85
```
OK: V = d9baa85.

env_file-kontroll:
```
$ ssh ... 'grep -n -E "env_file|mejl.env|startklart-secrets" docker-compose.yml docker-compose.override.yml'
docker-compose.override.yml:3:    env_file:
docker-compose.override.yml:4:      - /opt/startklart-secrets/mejl.env
```

Nya miljovariabler (SPAR_SALT + TAK_UNDANTAG):
```
$ ssh ... 'f=/opt/startklart-secrets/mejl.env; ... grep -c -E "^(SPAR_SALT|TAK_UNDANTAG)=" $f'
2
```
OK: 2 (bada finns efter sattning).

Logg-tal fore bygget:
```
$ ssh ... 'docker compose logs web | grep -c "discarding closed connection"'
0
$ ssh ... 'docker compose logs web | grep -c "DB-fel pa forsta forsok"'
0
$ ssh ... 'docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
0
```

Diskutrymme:
```
$ ssh ... 'df -h /'
/dev/sda1   38G   29G  6.9G  81% /
```
6,9 GB ledigt (> 2 GB).

Env fore bygget:
```
$ ssh ... 'docker compose exec -T web sh -c "echo KUNDFLODE=\$KUNDFLODE MEJL_TRANSPORT=\$MEJL_TRANSPORT PILOTSPARR=\$PILOTSPARR; test -n ..."'
KUNDFLODE=1 MEJL_TRANSPORT=rest PILOTSPARR=
CF_EMAIL_TOKEN=finns
```
MEJL_TRANSPORT=rest: OK.

Tagg + pull/bygge:
```
$ ssh ... 'docker tag startklart-web:latest startklart-web:fore633e'
(ok)
$ ssh ... 'git pull && time docker compose up -d --build && git rev-parse --short HEAD'
Updating d9baa85..0bec146
Fast-forward 33 files changed, 1208 insertions(+), 78 deletions(-)
(skydd/__init__.py, skydd/spar.py, skydd/tak.py, skydd/urval.py, pilotkod_id.py,
 routes/eldstad.py, routes/mejl.py, routes/rivning.py, routes/slutbesked.py,
 routes/solceller.py, routes/actions.py, generators x4, tests/test_skydd_631.py,
 tests/test_skydd_632.py, tests/test_skydd_632b.py, m.fl.)
[web Built], Container Recreated, Started.
real    0m8.431s
0bec146
```
HEAD efter = `0bec146`.

Env efter bygget:
```
KUNDFLODE=1 MEJL_TRANSPORT=rest PILOTSPARR=
CF_EMAIL_TOKEN=finns
SPAR_SALT=finns
TAK_UNDANTAG=finns
```
OK: SPAR_SALT=finns och TAK_UNDANTAG=finns. PILOTSPARR= tom (default-pa i koden - bevisas av (al) 401).

Python + migrationer:
```
$ ssh ... 'docker compose exec -T web python3 --version'
Python 3.12.16
$ ssh ... 'docker compose exec -T web python3 scripts/migrate.py --dry-run'
Okorda migrationer (1):
  006_doktyp_produktblad.sql
```
Exakt 006 okord (kors INTE).

ERROR/Traceback 10m efter bygget:
```
$ ssh ... 'docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
1
```
1 (konstant sedan 600 enligt tidigare rapporter - redovisas, rattas inte).

---

## AYX - kontroll efter deploy

Status: OK ((h), (k), (l), (ac) AVVIKELSE som 625 - kanda).
Nyckelord: e2e_prod_633e.

`output/e2e_prod_633e/kor.py` (kopia av `output/e2e_prod_625/kor.py`) + `kor_al_ap.py` (nytt). Cacheversion dynamisk ur `main:s static/index.html` = `20261125a`.

(a)-(ak) som 625 AWU:
```
=== (a) preview === preview PNG: w=1200 h=1712 (hojd > bredd) OK
=== (a) generate + /health-polling (c) === status=200; alla /health < 1,5 s OK
=== (b)...(ab) === alla som 625
=== (h) skorsten-DoP sha256 === AVVIKELSE: inget dop_sha256 i modeller-API (kant 616+)
=== (k) arende.json === AVVIKELSE: arende.json saknas i zip:en (kant 625)
=== (l) index.html value 1.0/1,0 === AVVIKELSE: faltet eld-skorsten-over-nock borttaget av 567 (kant)
=== (ac) === AVVIKELSE: "branschstandard" kvar som filnamn i SVG-lanken (kant 616+)
=== (ad)-(ak) === alla OK som 625 (kommunerna 0160/2321/2380/2580, konstruktionshandling, LAHALL utan prickar, 2321 utan dop_skorsten)
=== (a)-(ag) klara, (k)=AVVIKELSE, (n) OK ===
```

Nya (al)-(ap):
```
=== (al) POST /fastighet/search och GET /ortofoto UTAN cookie ===
(al) POST /fastighet/search utan cookie -> 401
(al) GET /ortofoto utan cookie -> 401
(al) OK: 401 utan cookie (PILOTSPARR aktivt)

=== (am) /api/actions/kommunkrav/0160 nycklar ===
(am) 0160 nycklar: ['fasad_rokkanal_typer', 'fasad_text', 'fasadritning_niva_per_rokkanal']
(am) OK: alla nycklar ar delmangd av vitlistan
(am) /api/actions/kommunkrav/_grund -> 404
(am) OK: _grund ger 404

=== (ao) Kontrollplan PDF-metadata ===
(ao) OK: kod-id finns i metadata; traff_langd=14

=== (ap) Ingen 429 i e2e-generationer ===
(ap) OK: ingen 429 i e2e kor
```

(an) [spar]-logg pa servern:
```
$ ssh ... 'docker compose logs --since 30m web | grep -c "\[spar\]" && docker compose logs --since 30m web | grep "\[spar\]" | sed -E "s/.*(\[spar\])/\1/" | head -5'
34
[spar] typ=eldstad kommun=0160 ip=51be5f9395 kod=43b10ed326
[spar] typ=eldstad kommun=0160 ip=51be5f9395 kod=43b10ed326
[spar] typ=eldstad kommun=0160 ip=51be5f9395 kod=43b10ed326
[spar] typ=mejl_kund kommun= ip=51be5f9395 kod=43b10ed326
[spar] typ=eldstad kommun=0160 ip=51be5f9395 kod=43b10ed326
```
34 rader (>= 1), `kod=43b10ed326` = 10 hex-tecken, `ip=51be5f9395` = maskad hash (ingen klartext-IP). Pilotkoden `43b10ed326` ar kod-id:et - inte pilotkoden sjalv.

Fillistor i `output/e2e_prod_633e/fillistor.json`, (al)-(ap)-resultat i `output/e2e_prod_633e/al_ap_resultat.json`.

---

## AYY - dokumenten

Status: OK.
Nyckelord: COMMITS.

```
$ git log --oneline origin/main -3
3666e6e docs: uppdatera CLAUDE.md och STATUS.md
0bec146 Test 591 foljer cacheversionen (633d)
0c74f8a Skydd 633b: Request-injektion + cacheversion
```

CLAUDE.md: `Produktion kor commit 0bec146 sedan 2026-11-25 (session 633e)` med `KUNDFLODE=1, SPAR_SALT och TAK_UNDANTAG` i `/opt/startklart-secrets/mejl.env`.

STATUS.md: nytt avsnitt `Session 633e (2026-11-25)` oversta sektion. Nasta uppdaterad till `0bec146 ... (session 633e; samlad deploy 627/627b/628 + 631/632/632b/633b/633d ...)`. Kanda rester: ny rad om SPAR_SALT och TAK_UNDANTAG. Senast uppdaterad bytt till `2026-11-25 (session 633e)`. STATUS.md = 18744 B (< 20000).

`docs/status_arkiv.md`: Session 619c flyttad hit som nyaste arkivsektion.

Dok-commit + push + VPS pull:
```
$ git commit -m "docs: uppdatera CLAUDE.md och STATUS.md"
[main 3666e6e] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 32 insertions(+), 17 deletions(-)
$ git push origin main
   0bec146..3666e6e  main -> main
$ ssh ... 'cd /opt/startklart && git pull'
Updating 0bec146..3666e6e
Fast-forward CLAUDE.md|STATUS.md|docs/status_arkiv.md (3 files, 32+/17-)
```

---

## AYZ - avslut

Status: OK.
Nyckelord: granska.

```
$ python3 scripts/granska.py --session 633e --bas d9baa85
SKREV /Users/max/StartKlart/output/granskning/633e.md
```

Granskningen i `output/granskning/633e.md` listar GIT HEAD (3666e6e), NYA OCH BORTTAGNA FILER, FALLNA KOMMANDON, PRODUKTIONSKOMMANDON, SAKERHET, PYTEST, SKIPPADE, TESTER SOM ERSATTER NAGOT, TESTANDRINGAR, KORMAPPAR (`output/e2e_prod_633e`).

---

## Forslag

Inga kritiska forslag. Avvikelser (h, k, l, ac) ar kanda sedan 616+ och styrs av tidigare beslut.

---

- HEAD lokalt: `3666e6e` (docs)
- origin/main: `3666e6e`
- VPS: `3666e6e` (fran `ssh ... git pull` i AYY)

SAMLAT
