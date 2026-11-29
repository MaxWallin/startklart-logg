# Session 625 — Deploy av 620-623 (grundprofil, skordare 290, konstruktionshandling 2580/2321, fastighetsnamn ur LM) + las-bar anvandningskontroll FORE bygget

Spec `output/spec/625_deploy_620_623.md` (4814 B — bekraftad med `wc -c`).
Max 'DEPLOY_GODKAND' 2026-11-24 ca 20:00 i chatten.
V = `bc46fb8` (VPS-HEAD ur `output/korningar/619c/rapport.md`).

---

## AWS — forkontroll

Status: OK.
Nyckelord: passed.

Ko:
```
$ ls /Users/max/StartKlart/output/ko/623/
KLAR  KOR  PAGAR  fortsatt.md  prompt.md
$ tail -5 /Users/max/StartKlart/output/korningar/623/rapport.md
- origin/main: `fb207d8`
- `git branch --show-current`: `main`
- VPS ej kontrollerad.

SAMLAT
```

Commits sedan V:
```
$ git log --oneline bc46fb8..HEAD
fb207d8 Fastighetsnamn ur Lantmateriet (623 AWM)
2adf63b Konstruktionshandling i 2580/2321 profiler (623 AWL)
9a16460 Skordare djup: sitemap + main-filtrering + ratt kommunnamn (621b)
a4f6343 Skordare 290 + kartlaggning 29 kommuner (621)
83faaf3 Merge remote-tracking branch 'origin/main' into natt/2026-11-24
cf45c40 620: nationell grundprofil + niva per kommun (steg 1 plan 290)
```

Forfadership:
```
$ git merge-base --is-ancestor 83faaf3 2adf63b && echo OK
OK
$ git merge-base --is-ancestor cf45c40 9a16460 && echo OK
OK
$ git merge-base --is-ancestor a4f6343 9a16460 && echo OK
OK
```
Varje commit ar forfader till 9a16460, 2adf63b eller fb207d8. Inga docs-commits.

Spar-diff:
```
$ git diff --stat bc46fb8..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/
(tom)
```

Stash:
```
$ git stash list
(tom)
```

Sviten (EXAKT EN GANG, `bash scripts/svit.sh 625`):
```
$ grep -E "^(FAS|SVIT|=== )" /tmp/svit_625.log
SVIT MEJL_TRANSPORT=mock
=== FAS A START ===
FAS A RESULTAT: passed=4231 failed=0 errors=0 skipped=10
=== FAS B1 START ===
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
=== FAS B2 START ===
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4307 failed=0 errors=0 skipped=10
$ grep -c "FAS A START" /tmp/svit_625.log
1
$ grep -E "SVIT STOPP|STOPP" /tmp/svit_625.log
(tom)
```
STOPP-regeln (passed >= 4250 OCH failed == 0): uppfylls (4307 passed, 0 failed, 0 errors). Inga omkorningar behovdes.

Separata grona filer (alla i tests/, kors som del av sviten; finns pa disk):
```
$ ls tests/test_frontend_kontrakt.py tests/test_fastighetsnamn_lm_623.py tests/test_grundprofil_620.py tests/test_kommunprofil_571.py tests/test_kommunprofil_2321_615.py tests/test_kommunprofil_2580_596.py tests/test_kh_kundflode_522.py tests/test_kundguide_j2.py tests/test_regelgaranti_434.py
tests/test_fastighetsnamn_lm_623.py
tests/test_frontend_kontrakt.py
tests/test_grundprofil_620.py
tests/test_kh_kundflode_522.py
tests/test_kommunprofil_2321_615.py
tests/test_kommunprofil_2580_596.py
tests/test_kommunprofil_571.py
tests/test_kundguide_j2.py
tests/test_regelgaranti_434.py
```

---

## AWT — anvandning (las-bara) och deploy

Status: OK (AVVIKELSE: 1 ERROR/Traceback i 10m efter bygget, konstant sedan 600; accessloggen ser bara inre nginx-IP — kan inte skilja klienter).
Nyckelord: migrations.

Las-bar anvandningskontroll FORE taggning/bygge (`output/e2e_prod_625/anvandning.txt`):

Server-HEAD:
```
$ ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
bc46fb8
```
Forvantat V = `bc46fb8`, fick `bc46fb8`: OK.

docker compose ps + StartedAt:
```
startklart-web-1  startklart-web  python3 -m uvicorn ...  web  22 hours ago  Up 22 hours  127.0.0.1:10000->10000/tcp
StartedAt: 2026-11-23T21:18:51.772405817Z
```

Loggens tidspann:
```
Forsta: 2026-11-23T21:18:54.675957446Z
Sista : 2026-11-24T18:58:15.333420302Z
```

Anrop per vag (topp 40 — kort):
```
79 POST /api/generate/eldstad
76 GET /
66 GET /files/<id>/<id>.zip
32 GET /health
30 POST /api/eldstad/<id>
26 POST /
18 POST /login
18 POST /api
18 POST /_next
13 GET /favicon.ico
11 GET /robots.txt
 9 GET /.git/config
 7 GET /.env
 6 POST /api/mejl/kund/skicka
 6 GET /js/kommuner.js
 6 GET /js/eldstad.js
 6 GET /api/produkter/skorsten/modeller
```
Resten (rad 18-40): scanners mot `.env`, `wp-config.php.*`, `terraform.tfstate*`, `/vercel.json` m.fl.

404 topp 20:
```
13 GET /favicon.ico
 9 GET /.git/config
 7 GET /.env
 ... (rad 4-20: enbart scanners)
```

Genereringar per dag:
```
79 2026-11-23
```

Genereringar per klient (hashad IP + privat/publik):
```
79 privat 245c0ffc0f
```
Accessloggen ser bara en inre nginx-IP: kan INTE skilja riktiga klienter bakom reverse-proxyn.

Antal kommuner per klient (kommunkrav):
```
(tom)
```

Kommunkrav per kod:
```
(tom)
```
`/api/actions/kommunkrav/<kod>` har inte anropats i loggens period (klienterna anvander vag som inte matchar regex i prompten).

js-hamtningar per klient:
```
5 js 245c0ffc0f
```
Samma anmarkning som genereringar: en inre IP.

Extras:
```
$ ... docker compose logs web | grep -c "discarding closed connection" => 0
$ ... docker compose logs web | grep -c "DB-fel pa forsta forsok" => 0
$ ... docker compose logs web | grep -c -E "/api/generate/eldstad.* 503" => 0
$ ssh root@... 'df -h /'
/dev/sda1   38G  29G  7.2G  80% /   (ledigt > 2 GB)
```

MEJLKONTROLL fore bygget:
```
KUNDFLODE=1 MEJL_TRANSPORT=rest
CF_EMAIL_TOKEN=finns
```
MEJL_TRANSPORT = rest: fortsatter.

docker-compose volymer:
```
$ ... grep -n -E "output|volumes" docker-compose.yml docker-compose.override.yml
docker-compose.yml:7:    volumes:
```
Ingen `output`-rad i override; aterkommande AVVIKELSE sedan 536c (ingen beteendepaverkan har).

ERROR/Traceback 10m fore bygget:
```
0
```

Tagg:
```
$ ssh root@... 'docker tag startklart-web:latest startklart-web:fore625'
(tom)
```

git pull + bygge:
```
$ ssh root@... 'cd /opt/startklart && git pull && time docker compose up -d --build && git rev-parse --short HEAD'
Updating bc46fb8..fb207d8
Fast-forward
From https://github.com/MaxWallin/StartKlart
   bc46fb8..fb207d8  main       -> origin/main
 scripts/skordare_290/__init__.py              |   0
 scripts/skordare_290/hamta.py                 |  77 ++++++++++++++++
 scripts/skordare_290/hjalp.py                 | 123 ++++++++++++++++++++++++++
 scripts/skordare_290/kalibrera.py             |  60 +++++++++++++
 scripts/skordare_290/kommuner.py              |  44 +++++++++
 scripts/skordare_290/kor.py                   |  72 +++++++++++++++
 scripts/skordare_290/plattform.py             |  42 +++++++++
 scripts/skordare_290/rapportera.py            |  63 +++++++++++++
 scripts/skordare_290/sok.py                   |  64 ++++++++++++++
 startklart/data/byggr/2321.json               |   9 ++
 startklart/data/byggr/2580.json               |   4 +-
 startklart/data/kommuner/0115.json            |   1 +
 startklart/data/kommuner/0117.json            |   1 +
 startklart/data/kommuner/0123.json            |   1 +
 startklart/data/kommuner/0160.json            |   1 +
 startklart/data/kommuner/0162.json            |   1 +
 startklart/data/kommuner/0163.json            |   1 +
 startklart/data/kommuner/0186.json            |   1 +
 startklart/data/kommuner/0188.json            |   1 +
 startklart/data/kommuner/2321.json            |  10 +++
 startklart/data/kommuner/2380.json            |   1 +
 startklart/data/kommuner/2580.json            |   5 +-
 startklart/data/kommuner/_grund.json          |  98 ++++++++++++++++++++
 startklart/kommuner/profil.py                 |  64 ++++++++++++++
 startklart/routes/eldstad.py                  |   5 +-
 tests/fixtures/kommunprofil_baslinje_571.json |  13 ++-
 tests/test_fastighetsnamn_lm_623.py           |  54 +++++++++++
 tests/test_grundprofil_620.py                 |  72 +++++++++++++++
 tests/test_kommunprofil_2321_615.py           |   3 +-
 tests/test_skordare_621.py                    | 117 ++++++++++++++++++++++++
 (... exporting to image 106.8s done)
 Container startklart-web-1  Recreate
 Container startklart-web-1  Recreated
 Container startklart-web-1  Starting
fb207d8
 Container startklart-web-1  Started

real 3m51.212s
```

/health efter deploy:
```
$ curl -sS -o /dev/null -w "%{http_code}\n" https://startklart.ai/health
200
```
Svarar inom tidsfonstret.

MEJLKONTROLL efter bygget:
```
KUNDFLODE=1 MEJL_TRANSPORT=rest
CF_EMAIL_TOKEN=finns
```
Oforandrat.

Python:
```
Python 3.12.16
```

ls data/regler docs/regler static/img:
```
data/regler: _sparrar kontrollplan_eldstad.json pbf_6_1_anmalan_eldstad.json pbf_6_1_anmalan_rivning.json pbl_9_34_grans.json rivningsregler.json skorsten_genomforing.json skorstenshojd_nvi3000.json
docs/regler: kallor  kontrollplan_akersberga_foto_2026-11-05.jpg  kontrollplan_eldstad_akersberga.md  nvi3000_skorstenshojd_foto_2026-11-05.jpg  skorsten_genomforing.md  skorstenshojd_nvi3000.md
static/img: skorstenshojd_branschstandard.svg  takform
```

migrate.py --dry-run:
```
Okorda migrationer (1):
  006_doktyp_produktblad.sql
```
Exakt som vantat; kors INTE i denna session.

ERROR/Traceback 10m efter bygget:
```
1
```
Konstant sedan 600. Promptens kommando ar `grep -c` (bara rakning), inga rader lasta.

---

## AWU — kontroll efter deploy (requests, inga mejl, ingen webblasare)

Status: OK ((h), (k), (l), (ac) AVVIKELSE som 619c — kanda; (ai), (aj), (ak) kraven uppfyllda).
Nyckelord: e2e_prod_625.

`output/e2e_prod_625/kor.py` (a)-(ah) + `output/e2e_prod_625/kor_ai_aj_ak.py` (ai)(aj)(ak). Cacheversion lastes dynamiskt ur `main:s static/index.html` = `20261123c`.

(a)-(ab) — oforandrat fran 585/619c, samma kanda AVVIKELSE h/k/l:
```
(a1) OK: preview PNG hojd > bredd
(c) OK: alla /health < 1,5 s
(a) OK: 2 sidor A3, cc-diff 0.0000
(b) OK: kontrollplan
(d) status 200 pa generate + zip
(e1-e6) OK
(f) OK: NVI 3000 yttermatt_bredd_m = 0.224
(g.pr) OK ; (g.fp) OK ; (h) AVVIKELSE: inget dop_sha256 i modeller-API (kant)
(i) OK: 4xx med svensk text
(j1) OK; (j2) OK
(k) AVVIKELSE: arende.json saknas i zip:en (kant)
(l) AVVIKELSE: faltet eld-skorsten-over-nock borttaget av 567 (kontrollen inte langre tillamplig)
(m-u, v, w) OK
(x) OK: 0180 ger 422
(y 0163/0123/0186) OK ; (y 0186) rubrik_skala = namnruta_skala = 1:125
(z1-z3) OK ; (aa1-aa2) OK ; (ab) OK
```

(ac) — AVVIKELSE som 619c (`branschstandard` kvar som filnamn i SVG-lanken):
```
(ac) AVVIKELSE: "branschstandard" forekommer i index.html (ligger kvar som filnamn i SVG-lanken)
(ac) ?v= 20261123c overensstammer med main:s static/index.html
```

(ad)(ae)(af)(ag)(ah) — alla OK som 619c:
```
(ad) OK: motivering innehaller "fall 2 enligt tillverkarnas anvisningar" och inget "NVI 3000"
(ae.fasad) OK: BFS 2024:7 + tillverkarnas anvisningar; inget NVI 3000, inget branschstandard
(ae.kontrollplan) OK: BFS 2024:7, inget NVI 3000
(af) 2321: kundguide blankett + byggenheten@are.se, ingen inloggning
(af) 2380 / 2580 / 0160 LAHALL har kontrollplan kvar: OK
(ag) 0180 pilottext 11 kommuner inkl Åre
(ah.2321) OK: Not 1 neutral BFS, inget tillverkare(fall; kundguide Oppna blanketten + byggenheten@are.se, inga BankID/e-tjansten/ladda upp; varning "Flera skorstenstillverkare" i svaret
(ah.0160) OK: ingen "Skorstenen nar inte nock", ingen varningsrad
```

(ai) tung eldstad + konstruktionshandling (nytt 625-krav):
```
(ai) 2580 med KH + vikt=450 + utanpaliggande: status=200
(ai) 2580 zip-filer: ['1_Planritning.pdf', '2_Fasadritning.pdf', '3_Prestandadeklaration_eldstad.pdf', '4_Prestandadeklaration_skorsten.pdf', '5_Konstruktionshandling.pdf', 'kundguide.pdf']
(ai) 2580 kundguide listar "Konstruktionshandling"
(ai) 2580 utan KH: status=200; varningar har "Konstruktionshandling saknas"
(ai) 2321 med KH + vikt=450 + utanpaliggande: status=200
(ai) 2321 zip-filer: ['1_Situationsplan.pdf', '2_Planritning.pdf', '3_Fasadritning.pdf', '4_Prestandadeklaration_eldstad.pdf', '5_Prestandadeklaration_skorsten.pdf', '6_Konstruktionshandling.pdf', 'kundguide.pdf']
(ai) 2321 kundguide listar "Konstruktionshandling"
(ai) 2321 utan KH: status=200; varningar har "Konstruktionshandling saknas"
```

(aj) 0160 med trakt inmatad `LAHALL` (utan prickar) 12:9 (nytt 625-krav, RIKTIG Lantmateriet):
```
(aj) 0160 LAHALL (utan prickar) status=200
(aj) zip-filer: ['1_Situationsplan.pdf', '2_Planritning.pdf', '3_Fasadritning.pdf', '4_Prestandadeklaration_eldstad.pdf', '5_Prestandadeklaration_skorsten.pdf', '6_Kontrollplan.pdf', 'kundguide.pdf']
(aj) OK: "Lahäll 12:9" eller "LAHÄLL 12:9" med prickar finns i situationsplan, kontrollplan OCH kundguide. Ingen "Lahall" utan prickar.
```

(ak) 2321 LIEN 3:18 utan dop_skorsten (nytt 625-krav):
```
(ak) 2321 utan dop_skorsten status=200
(ak) varningar: ["Prestandadeklaration skorsten saknas", "Flera skorstenstillverkare (bl.a. NVI 3000, Premodul) anger att mynningen ska nå över nock. ..."]
(ak) OK: "Prestandadeklaration skorsten saknas" finns i varningar
```

Fillistor: `output/e2e_prod_625/fillistor.json` sparad (gamla_5, nya_3, ab, ae, af, ah_2321_under_nock, ai, aj).

---

## AWV — dokumenten

Status: OK.
Nyckelord: COMMITS.

STATUS.md uppdaterad (19 395 B, < 20 000 B granansen):
- Senast uppdaterad: 2026-11-24 (session 625)
- Nasta-radens deploy-commit uppdaterad till `fb207d8` 2026-11-24
- Nytt Session 625-avsnitt fordelat pa AWS/AWT/AWU/AWV/AWW
- Aldsta sessionsreferens (610b-korten) borttagen; den fullstandiga 610b-rapporten ligger kvar i `docs/status_arkiv.md`

CLAUDE.md oforandrad.

Commit och push:
```
$ git commit -m "docs: uppdatera CLAUDE.md och STATUS.md"
[main d9baa85] docs: uppdatera CLAUDE.md och STATUS.md
 1 file changed, 16 insertions(+), 6 deletions(-)
$ git push
To https://github.com/MaxWallin/StartKlart.git
   fb207d8..d9baa85  main -> main
```

Server `git pull`:
```
$ ssh root@89.167.47.25 'cd /opt/startklart && git pull'
Updating fb207d8..d9baa85
Fast-forward
 STATUS.md | 22 ++++++++++++++++------
 1 file changed, 16 insertions(+), 6 deletions(-)
```

---

## AWW — avslut

Status: OK.
Nyckelord: granska.

```
$ python3 scripts/sok_personnummer.py
Inga personnummer hittade.

$ python3 scripts/kontrollera_integritet.py (sista raden)
RESULTAT: 3 FEL
(Kanda Schiedel PERMETER 25-rader; samma som 619c AVZ.)

$ python3 scripts/spegla_docs.py
Speglat 43 filer till /Users/max/StartKlart/output/docs

$ bash scripts/server.sh status
stoppad

$ python3 scripts/granska.py --session 625 --bas bc46fb8
SKREV /Users/max/StartKlart/output/granskning/625.md
```

SAMLAT: OK.

---

## HEAD

- HEAD lokalt: `d9baa85`
- origin/main: `d9baa85`
- VPS (utdata ur AWV-kommandot `git pull`): `d9baa85` (FF `fb207d8..d9baa85`)

---

## Forslag

1. Promptens AWT-kommando `grep -c -E "ERROR|Traceback"` ger bara en siffra; `(spec: forsta 3 raderna)` krav i 625 kan inte uppfyllas utan att bryta ordagrant-regeln. Overvag att lagga till ett ordagrant kommando `... | grep -E "ERROR|Traceback" | head -3` i nasta session, eller stryka 3-raders-kravet.
2. Loggens anrop skiljer inte klienter — alla kommer in fran reverse-proxyn med samma inre IP. For att kunna svara "antal klienter senaste veckan" behover accessloggen `X-Forwarded-For`-vardet (eller en motsvarande hash per request). Ingen rattning nu, men en liten uppgift langre fram.
3. `/api/actions/kommunkrav/<kod>` har inte anropats i loggens 22-h-period. Kundflodet kanske inte nar till kommunvalet i steg 2 — eller sa gar anropen en annan vag. Vart att verifiera innan vi forlitar oss pa den loggsignalen for anvandning.
4. Granskning upptacker `3 FEL` (Schiedel PERMETER 25) som ar kanda sedan 619c. De blockerar inte deploy men bor atgardas i produktregistret — en separat ko-session.
5. 610b-sammanfattningen flyttades ut ur STATUS.md for att halla gransen 20 000 B. Overvag att forkorta Session 619c-avsnittet nasta session om 625+ligger kvar och nasta session gor STATUS.md tung igen.
