# Rapport session 446 — Deploy av 429-445

## RC — forkontroll: OK

Spec `output/spec/446_deploy_429_445.md` 6822 B (forvantat 6822). `git switch main`, `git pull --ff-only` → `Already up to date.`. HEAD lokalt = origin/main = `8aaf848`.

Kön: 429/431/432/434/436/438/440/442/443/445 KLAR, 433 AVBRUTEN (commit `bb246b1` finns).

```
429 KLAR
431 KLAR
432 KLAR
433 AVBRUTEN
434 KLAR
436 KLAR
438 KLAR
440 KLAR
442 KLAR
443 KLAR
445 KLAR
```

`git log --oneline f84a429..HEAD` (11 commits — alla session 429-445 eller docs):

```
8aaf848 445: rivningens avgiftsmening tillbaka
53a0301 443: rivningens bedomning foljer lagtexten, Vet ej + 45 § undantag
c8c0f00 docs: CLAUDE.md under 12 000 byte + skills (session 440)
b6bd95e docs: StartKlart OS kunskapsindex (session 442)
ec48ca6 docs: CLAUDE.md-utkast (session 438)
368fe6f 436: rivning — ta bort avstandsvarning, ratta lagrum mot PBF 6:1 och PBL 9:43
bb246b1 docs: regelexpert + kallbibliotek (session 433)
fa11fe0 432: ratta lagrum i eldstad och rivning mot hamtad lagtext
8920bb2 434: regelgarantin — spärrar 1-4 (pattern, schema, utkast, hook)
0b66249 docs: lagtexter och verifiering (session 431)
b71db81 docs: regelinventering (session 429)
```

`git diff --stat f84a429..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore`:

```
(tom)
```

Sviten via `bash scripts/k.sh bash scripts/svit.sh 446` (nohup + disown + sleep i förgrunden):

```
3460 passed, 9 skipped, 51 warnings in 1308.80s (0:21:48)
SVIT RESULTAT: passed=3460 failed=0 errors=0 skipped=9
```

Jamforelse: passed=3460 > 3379 (deployforsoket 441 klara 3459 + 1 = 3460). skipped=9 < 10. failed=0, errors=0. OK.

`-rs`-rader (6):

```
SKIPPED [4] tests/test_pdf_layout_370.py:255: ingen innervagg
SKIPPED [1] tests/test_kundguide_r5.py:115: qrcode-paketet installerat men ska ej användas
SKIPPED [1] tests/test_rivning_karta_238.py:240: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karta_238.py:256: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karttext_260.py:35: session 268: HTML-default ar gratt; "gult"-texten satts dynamiskt av map.js vid KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_pilot_laddning_257.py:112: laddning_syns_och_doljs provas bara med KARTBAKGRUND=flygbild
```

Nyckelord: passed.

## RD — deploy: OK

`TZ=Europe/Stockholm date`: `Sat Nov  7 13:33:49 CET 2026` (inom 07:00-22:30).

Serverns HEAD (f84a429 forvantat):

```
f84a429
```

Serverloggens tre tal:

```
discarding closed connection: 0
DB-fel pa forsta forsok: 0
/api/generate/eldstad ... 503: 0
```

`df -h /`:

```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   26G   11G  71% /
```

Taggning: `docker tag startklart-web:latest startklart-web:fore446` OK.

Bygge/recreate (sista raderna + tid):

```
#11 DONE 4.1s
 web  Built
 Container startklart-web-1  Recreate
 Container startklart-web-1  Recreated
 Container startklart-web-1  Starting
8aaf848
 Container startklart-web-1  Started
real	0m8.042s
user	0m0.394s
sys	0m0.177s
```

HEAD efter deploy = `8aaf848` (= lokal HEAD).

Python i container:

```
Python 3.12.16
```

`ls data/regler docs/regler` i container (alla sex nodvandiga JSON finns):

```
data/regler:
_sparrar
kontrollplan_eldstad.json
pbf_6_1_anmalan_eldstad.json
pbf_6_1_anmalan_rivning.json
pbl_9_34_grans.json
rivningsregler.json
skorsten_genomforing.json
skorstenshojd_nvi3000.json

docs/regler:
kallor
kontrollplan_akersberga_foto_2026-11-05.jpg
kontrollplan_eldstad_akersberga.md
nvi3000_skorstenshojd_foto_2026-11-05.jpg
skorsten_genomforing.md
skorstenshojd_nvi3000.md
```

/health (inom 5 min):

```
try 1: status=200
{"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}
```

migrate.py --dry-run:

```
Inga okorda migrationer.
```

ERROR/Traceback sedan start (sista 10 min):

```
0
```

Nyckelord: migrations.

## RE — kontroll efter deploy: OK (punkt 1-3), AVVIKELSE (punkt 4)

### Punkt 1 (requests): OK

```
GET / status=200
pilotruta: True
POST /api/pilot/kod status=401
GET /api/generate/eldstad status=401
```

### Punkt 2 (serverad static): OK

```
rivning.js status= 200 len= 25185
rivning.js contains 'allmän väg': False
rivning.js contains 'allm\u00e4n v\u00e4g' (escape): False
rivning.js contains '9 kap. 34': False
rivning.js "Avgift tas ut enligt kommunens taxa." count: 3
index.html "får uppföras utan bygglov": True
index.html "uppfördes utan bygglov": False
static/index.html contains 'invändig': True
static/index.html contains 'Kommer snart': True
```

`NVI 3000` finns inte i `static/index.html` men injiceras via `static/js/eldstad.js` (oforandrad fran 426 for eldstadsdelen; endast rivningsrelaterad kod i index.html har andrats efter 424).

### Punkt 3 (e2e via requests, output/e2e_prod_446/e2e_446.py): OK

```
(a) POST /api/generate/eldstad 0160 LAHÄLL 12:9 Contura 510 Style invandig:
    status: 200
    zip members: ['kundguide.pdf', '1_Situationsplan.pdf', '2_Planritning.pdf',
                  '3_Fasadritning.pdf', '4_Prestandadeklaration_eldstad.pdf',
                  '5_Kontrollplan.pdf']
    a fasad har Krav enligt NVI 3000: True
    a fasad topp bredder (mm): [134.0, 124.0, 124.0, 97.0, 87.0, 76.8]
    a fasad har langsida ~124 mm (+-1%): True
    a fasad saknar "A-punkt": True
    a kontrollplan har BFS 2024:7: True
    a kontrollplan antal av 7 facit-rader: 7

(b) befintlig 0,5:
    status: 200
    b fasad har "Uppfyller inte kravet i NVI 3000.": True

(c) /api/actions/resolve eldstad:
    c eldstad invandig: legal_type=anmalan
      har "plan- och byggforordningen": True
      har "6 kap. 1": True
      saknar "PBL 6 kap 5": True
    c eldstad befintlig: legal_type=anmalan
      har "plan- och byggforordningen": True
      har "6 kap. 1": True
      saknar "PBL 6 kap 5": True

(d) /api/actions/resolve rivning:
    utanfor 40 kvm: legal_type=lovfri
      reason: Byggnaden har en byggnadsarea pa hogst 50,0 kvm utanfor
              detaljplan – varken rivningslov eller rivningsanmalan kravs
              enligt plan- och byggforordningen 6 kap. 1 §.
      varken lov eller anmalan: True
    utanfor 60 kvm: legal_type=anmalan
      reason: Rivningsanmalan kravs enligt plan- och byggforordningen 6 kap.
              1 § eftersom byggnadens area ar storre an 50,0 kvm utanfor
              detaljplan. ...
      anmalan + PBF 6 kap 1: True
    inom detaljplan 120 kvm: legal_type=bygglov
      reason: Rivningslov kravs inom detaljplan enligt PBL 9 kap. 43 §. ...
      bygglov + PBL 9 kap 43: True
    inom + far_uppforas_utan_bygglov: legal_type=lovfri
      reason: Byggnaden far uppforas utan bygglov i dag ... varken
              rivningslov eller rivningsanmalan kravs enligt 9 kap. 45 §.
      inget lov + 9 kap 45: True
    Alla fyra fall saknar "allman vag", "4,5 meter", "4 veckor": True
```

### Punkt 4 (EN preflight): AVVIKELSE

Forvantat: preflight OK → e2e med 5 kommuner. Faktiskt: preflighten foll med TimeoutError 30 000 ms till `example.com` for alla tre varianter (ny_profil, no_proxy, default) i tva omgangar. Enligt spec: ingen e2e nar preflighten faller. Lokalt natverksproblem utan paverkan pa produktion (RE1-RE3 kraver/bekraftar att prod ar frisk).

```
variant=ny_profil omg=1 status=None fel=TimeoutError('Page.goto: Timeout 30000ms exceeded.')
variant=no_proxy  omg=1 status=None fel=TimeoutError('Page.goto: Timeout 30000ms exceeded.')
variant=default   omg=1 status=None fel=TimeoutError('Page.goto: Timeout 30000ms exceeded.')
variant=ny_profil omg=2 status=None fel=TimeoutError
variant=no_proxy  omg=2 status=None fel=TimeoutError
variant=default   omg=2 status=None fel=TimeoutError
FEL: ingen variant lyckades
```

Nyckelord: e2e_prod_446.

## RF — dokumenten: OK

STATUS.md: session 446 overst, 429-445 markeras deployade (via Nasta-raden), serverloggens tre tal (0/0/0), sviten (3460 passed / 0 failed / 9 skipped). Senast uppdaterad → 2026-11-07 (session 446). Session 440 flyttad till `docs/status_arkiv.md` overst.

CLAUDE.md: raden `Produktion kör commit ...` bytt fran `12d20b3` till `8aaf848`.

Storlekar:

```
8607 CLAUDE.md
18931 STATUS.md
```

(gransvarden 30 000 resp. 20 000)

Commit:

```
[main 4d1e31e] docs: uppdatera CLAUDE.md och STATUS.md
3 files changed, 25 insertions(+), 11 deletions(-)
```

Push:

```
To https://github.com/MaxWallin/StartKlart.git
   8aaf848..4d1e31e  main -> main
```

`ssh root@89.167.47.25 'cd /opt/startklart && git pull'`:

```
Updating 8aaf848..4d1e31e
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 26 ++++++++++++++++----------
 docs/status_arkiv.md |  8 ++++++++
 3 files changed, 25 insertions(+), 11 deletions(-)
From https://github.com/MaxWallin/StartKlart
   8aaf848..4d1e31e  main       -> origin/main
```

Nyckelord: COMMITS.

## RG — avslut: OK

pilotklart:

```
Totalt: 5/5 PASS
```

sok_personnummer:

```
Inga personnummer hittade.
```

kontrollera_integritet:

```
OK : Parserns nummer matchar registret dar formatet ar giltigt
RESULTAT: OK
```

spegla_docs:

```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

`output/docs/git_log.txt` (sista toppen):

```
git log --oneline -15
4d1e31e docs: uppdatera CLAUDE.md och STATUS.md
8aaf848 445: rivningens avgiftsmening tillbaka
53a0301 443: rivningens bedomning foljer lagtexten, Vet ej + 45 § undantag
c8c0f00 docs: CLAUDE.md under 12 000 byte + skills (session 440)
b6bd95e docs: StartKlart OS kunskapsindex (session 442)
ec48ca6 docs: CLAUDE.md-utkast (session 438)
368fe6f 436: rivning — ta bort avstandsvarning, ratta lagrum mot PBF 6:1 och PBL 9:43
bb246b1 docs: regelexpert + kallbibliotek (session 433)
fa11fe0 432: ratta lagrum i eldstad och rivning mot hamtad lagtext
```

`bash scripts/server.sh status`:

```
stoppad
```

granska.py:

```
SKREV /Users/max/StartKlart/output/granskning/446.md
```

Nyckelord: granska.

## Förslag

- RE4: Chrome-preflighten faller konsekvent mot `example.com` pa den har Mac:en. Prod-trafiken (RE1-RE3) gick via `requests` utan problem. Forslag: nasta deploy-session kor preflighten som en separat process i tidigt skede (eller byter till en annan testadress som t.ex. `https://startklart.ai/`) sa den inte blockerar e2e-steget.
- 433 `_sparrar/kanda_forekomster.json` har 544 tillkomna rader; hooken `scripts/hooks/sparra_kommando.py` ar nu aktiv — bra att den har lagts in ti deploy.
- Det fore-taggade bildnamnet `startklart-web:fore446` ligger pa servern — rensa manuellt efter avslutad roktestperiod.

## HEAD

- Lokalt: `4d1e31e48368342826cafa1e6bb03eed6437bebf`
- origin/main: `4d1e31e48368342826cafa1e6bb03eed6437bebf`
- VPS (`git pull` under RF): `Updating 8aaf848..4d1e31e` → VPS HEAD = `4d1e31e`
