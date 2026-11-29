# Session 561c — Deploy av samlad 555-560 (mejlvakt, mörkare tak, skorstenshöjd NVI-förval, en utdatamapp, DB_POOL_TIMEOUT 30 s)

Spec: `output/spec/561c_deploy_555_560.md` (4173 B). Max 'Godkanns' 2026-11-18 (DEPLOY_GODKAND).
V (VPS-HEAD ur `output/korningar/554/rapport.md`, raden "VPS") = `b2d882a`.

Loggkrav: ja. Nyckelordskrav: ja. Granskningskrav: ja.

## AJC — forkontroll (OK)

`output/ko/555,556,557,558,559,560,563` KLAR; `output/ko/559b` AVBRUTEN.

`output/korningar/559b/rapport.md` har 4 rader `Status: OK`:
```
Status: OK
Status: OK
Status: OK
Status: OK
```

`output/korningar/563/rapport.md` sista raderna:
```
- HEAD lokalt (main): 2ff04bd5c58c5b08a57fb959b5222cdca443cbff
- origin/main: 2ff04bd5c58c5b08a57fb959b5222cdca443cbff (VPS ej kontrollerad)

SAMLAT: OK
```

`git log --oneline b2d882a..HEAD`:
```
2ff04bd SVIT MEJL_TRANSPORT=mock + kand forekomst fasadritning:1704 (563)
71fa5ba docs: uppdatera CLAUDE.md och STATUS.md
f4b527d En utdatamapp + DB_POOL_TIMEOUT 30 s (560)
ff220ae Skorstenshojd rester: utanpa-NVI, fallback, testrader (559b)
4419cd9 Skorstenshojd: NVI-forval tar over nock+1 (559)
ecd67ee Natt: example.com i mejl_demo_541 (557)
3257f33 Fasad: morkare tak med pannrader (556)
9046912 docs: uppdatera CLAUDE.md och STATUS.md
8a221f6 555: mejlvakt och testadresser example.com
```
(558 var fast-forward-merge av natt/2026-11-18 utan ny commit; ecd67ee 557 hamnade pa main via 558.)

`git diff --stat b2d882a..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/`:
```
 data/regler/_sparrar/kanda_forekomster.json | 8 +++++++-
 1 file changed, 7 insertions(+), 1 deletion(-)
```
(tillatet per spec: 563, Max Regelandring godkand.)

`bash scripts/svit.sh 561c` (svitlogg `SVIT MEJL_TRANSPORT=mock`):
```
FAS A RESULTAT: passed=3865 failed=0 errors=0 skipped=9
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=3941 failed=0 errors=0 skipped=9
```
passed 3941 > 3890. Forvantat `>= 3890`, fick `3941`.

`-rs`-rader (Fas A SKIPPED):
```
SKIPPED [4] tests/test_pdf_layout_370.py:260: ingen innervagg
SKIPPED [1] tests/test_kundguide_r5.py:115: qrcode-paketet installerat men ska ej användas
SKIPPED [1] tests/test_rivning_karta_238.py:240: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karta_238.py:256: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_pilot_laddning_257.py:112: laddning_syns_och_doljs provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karttext_260.py:35: session 268: HTML-default ar gratt; "gult"-texten satts dynamiskt av map.js vid KARTBAKGRUND=flygbild
```
Fas B hade 0 skipped.

Lokal server-logg (`/Users/max/StartKlart/logs/server.log`): 0 riktiga mejl (bara `/api/mejl/kund/skicka → 200 OK`, inga SMTP-/REST-utskick, inga `mock_mejl.eml` skapade utanfor sviten; fas B anvande `MEJL_TRANSPORT=mock`).

Extra KUNDFLODE-filer + de nya 561c-filerna, kord separat efter sviten:
- default-server (MEJL_TRANSPORT=mock), 26 filer (519, 529, 528b, 531, 532, 533, 537, 538, 522, 8 fran 539 (410, 332, 361, 480, 356, 370, 369, 367), 544, 496, 408, 555, 556, 559, 449 hojdreglage, 560 output_dir, 560 db_pool_timeout):
```
244 passed, 4 skipped, 24 warnings in 197.89s (0:03:17)
```
- KUNDFLODE=1-server (MEJL_TRANSPORT=mock), 6 filer (475, 541, 541_playwright, 542, 546, 548):
```
45 passed, 22 warnings in 109.90s (0:01:49)
```

Nyckelord: passed.

## AJD — deploy (OK)

Serverns HEAD fore: `b2d882a` (= V ur 554-rapporten). Fortsatt.

```
discarding closed connection:   0
DB-fel pa forsta forsok:        0
/api/generate/eldstad 503:      0
df -h /:                        /dev/sda1  38G  27G  9.1G  75% /
```

Env fore bygget:
```
KUNDFLODE=1 MEJL_TRANSPORT=rest
CF_EMAIL_TOKEN=finns
```
(MEJL_TRANSPORT=rest — ej 'mock' eller tomt. Fortsatt per spec.)

`output`-rader i docker-compose-filer:
```
docker-compose.yml:7:    volumes:
```
AVVIKELSE: ingen output-volym nämnd. Bara `volumes:`-rubriken pa rad 7 i docker-compose.yml, inget i docker-compose.override.yml. (Spec: `saknas volym = AVVIKELSE`, inte STOPP.)

Tagg `fore561c`: OK (ingen utdata).

`git pull && docker compose up -d --build`:
```
Updating b2d882a..2ff04bd
Fast-forward
 25 files changed, 965 insertions(+), 130 deletions(-)
 ...
 web  Built
 Container startklart-web-1  Recreated
 Container startklart-web-1  Started
2ff04bd

real	0m8.581s
user	0m0.384s
sys	0m0.161s
```
HEAD efter bygget: `2ff04bd` (= lokal HEAD fore docs-commiten).

`/health` 200 inom 1 s efter deploy (`HEALTH 200 efter 0 s`).

Env efter bygget:
```
KUNDFLODE=1 MEJL_TRANSPORT=rest
CF_EMAIL_TOKEN=finns
```

Python i containern:
```
Python 3.12.16
```

`ls data/regler docs/regler static/img`:
```
data/regler:
_sparrar  kontrollplan_eldstad.json  pbf_6_1_anmalan_eldstad.json
pbf_6_1_anmalan_rivning.json  pbl_9_34_grans.json  rivningsregler.json
skorsten_genomforing.json  skorstenshojd_nvi3000.json

docs/regler:
kallor  kontrollplan_akersberga_foto_2026-11-05.jpg
kontrollplan_eldstad_akersberga.md  nvi3000_skorstenshojd_foto_2026-11-05.jpg
skorsten_genomforing.md  skorstenshojd_nvi3000.md

static/img:
skorstenshojd_branschstandard.svg  takform
```

`migrate.py --dry-run`:
```
Inga okorda migrationer.
```

`ERROR|Traceback` senaste 10 min:
```
0
```

Nyckelord: migrations.

## AJE — kontroll efter deploy (OK, med (h) + (k) som AVVIKELSE)

e2e-skript: `output/e2e_prod_561c/kor.py` (requests, inget mejl, ingen webblasare). Logg: `output/e2e_prod_561c/log.txt`.

```
=== (a) preview ===
preview avstand_cc_nock_m = 3.66
preview PNG: w=2480 h=3506
(a1) OK: preview PNG hojd > bredd

=== varmup generate ===
varmup: status=200 tid=11.10s

=== (a) generate + /health-polling (c) ===
generate: status=200 tid=5.68s
11 /health-svar; min=0.135s max=0.366s
(c) OK: alla /health < 1,5 s

=== (a) zip ===
zip-medlemmar: ['1_Situationsplan.pdf', '2_Planritning.pdf', '3_Fasadritning.pdf', '4_Prestandadeklaration_eldstad.pdf', '5_Kontrollplan.pdf', 'kundguide.pdf']
sida 1: 420.00 x 297.00 mm
sida 2: 420.00 x 297.00 mm
PDF cc = 3.66; PREVIEW cc = 3.66
(a) OK: 2 sidor A3, cc-diff 0.0000
(b) OK: kontrollplan
(d) status 200 pa generate + zip

=== (e) index.html + eldstad.js ===
alla ?v=-varden: ['20261118a']
lokal ?v=-varden: ['20261118a']
(e1) OK: ?v=20261118a overensstammer
(e2) OK: eld-trakt placeholder BRYGGAN
(e3) OK: ingen STOCKHOLM-placeholder
(e4) OK: eld-kund-btn med "Skicka handlingarna till kunden"
(e5) OK: zip-lanken finns kvar
(e6) OK: alla text-markorer finns i eldstad.js + index.html

=== (f) NVI 3000 yttermatt_bredd_m ===
(f) OK: NVI 3000 yttermatt_bredd_m = 0.224

=== (g) generate NVI 3000 + innervagg hoger 0,60 m ===
generate (g): status=200 tid=6.76s
(g.pr) OK: planritning har PLANRITNING, A-01, Taby kommun, 0,60 m, sett framifran; ingen Stockholm
(g.fp) OK: fasadritning har "Skorsten 0,22 m" och Taby kommun

=== (h) skorsten-DoP sha256 mot registret ===
zip DoP sha256 = 106d66392c643429812942303a657ddc44d2d9d958f2fd7071a9e60695de43a6
(h) AVVIKELSE: inget dop_sha256 eller dop_url i modeller-API

=== (i) ogiltig e-post ===
(i) status=400 body=b'{"detail":"Ogiltiga tecken i e-postadress"}'
(i) OK: 4xx med svensk text; inget skickat

=== (j) 1,0 m -> uppfyllt=true ; 0,95 m -> false ===
(j) 1,0: meta uppfyllt=True, over_nock=0.66, over_tak=1.0, cc=0.8
(j1) OK: 1,0 m uppfyllt=true, ingen "Uppfyller inte kravet"
(j) 0,95: meta uppfyllt=False, over_nock=0.61, over_tak=0.95
(j2) OK: 0,95 m uppfyllt=false

=== (k) arende.json innehaller LAHALL 12:9 ===
(k) AVVIKELSE: arende.json saknas i zip:en

=== (l) index.html har inget value 1.0/1,0 pa skorsten-over-nock ===
(l) OK: inga forvalda 1.0/1,0 pa skorsten-over-nock-r/-m

=== (m) Lahall fall 2, utan skorsten_over_nock_m ===
(m) preview: cc=3.64 fall=2 topp=4.33 over_tak=1.2 nock=4.92
(m.preview) OK: topp=4.33 nock=4.92 over_tak=1.2
(m) generate status=200
(m) renderade 2 sidor; sida2=/Users/max/StartKlart/output/e2e_prod_561c/3_Fasadritning_m_sida2.png
(m) OK: zip innehaller fasadritning, 2 sidor renderade

=== (n) ogiltig e-post inte 503 (MEJL_TRANSPORT finns) ===
(n) status=400 body=b'{"detail":"Ogiltiga tecken i e-postadress"}'
(n) OK: 4xx (ej 503)
```

(m) `3_Fasadritning_m_sida2.png` — lasning via Read: FASAD MOT SÖDER (B), Gavel 1:50; mörkare tak (556); Skorsten 0,25 m; Skorstens topp 4,32 m; Skorsten under nock 0,60 m (se not 1); Skorsten över taktäckning 1,20 m; Avstånd cc skorsten-nock 3,65 m; taklutning 27°; Nock 4,92 m; Taktfot 2,70 m; bredd 8,7 m; Planskiss 1:200 med nordpil och A/B-fasadriktningar; ANMÄRKNINGAR → Skorsten `Krav enligt NVI 3000 (fall 2): minst 1,2 m över taktäckningen`, Not 1 `Skorstenen under nock 0,60 m. Tillåtet enligt branschstandard (NVI 3000, fall 2): avstånd skorsten-nock 3,65 m (minst 2,3 m) och taklutning 27° (över 25°) ger krav minst 1,2 m över taktäckningen.`; titelblock Lahäll 12:9, Täby kommun, F-02, Blad 2/2, 1:50 (A3), 2026-11-18, För anmälan. Inga linjer genom text, allt inom ramen.

Forvantat kontra faktiskt (m): topp 4,25-4,40 → 4,33 OK; aldrig >= nock + 0,9 = 5,82 → 4,33 OK; over_tak 1,20 ± 0,05 → 1,20 OK; nvi_fall 2 → 2 OK.

Nyckelord: e2e_prod_561c.

## AJF — dokumenten (OK)

STATUS.md: `## Session 561c` lagd overst (session 554 flyttad till `docs/status_arkiv.md`); `Senast uppdaterad: 2026-11-18 (session 561c)`; Nasta-raden `Produktion = 2ff04bd sedan 2026-11-18 (session 561c)` (tidigare `f464df3 (session 554)` som 'Tidigare deploy').

CLAUDE.md: `Produktion kör commit 2ff04bd sedan 2026-11-18 (session 561c)` (8608 B, under 30000).

`tests/test_docs_storlek.py`:
```
5 passed in 0.13s
```

`scripts/spegla_docs.py`:
```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

Commit + push:
```
[main c850042] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 52 insertions(+), 26 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   2ff04bd..c850042  main -> main
```

VPS git pull (AJF-kommandot):
```
$ ssh root@89.167.47.25 'cd /opt/startklart && git pull'
Updating 2ff04bd..c850042
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 53 +++++++++++++++++++++++++++-------------------------
 docs/status_arkiv.md | 23 +++++++++++++++++++++++
 3 files changed, 52 insertions(+), 26 deletions(-)
   2ff04bd..c850042  main       -> origin/main
```
VPS nu pa `c850042`.

Nyckelord: COMMITS.

## AJG — avslut (OK)

`python3 scripts/pilotklart.py`:
```
Totalt: 5/5 PASS
rapport.txt -> /Users/max/StartKlart/output/pilotklart/rapport.txt
kontroll.pdf -> /Users/max/StartKlart/output/pilotklart/kontroll.pdf
```

`python3 scripts/sok_personnummer.py`:
```
Inga personnummer hittade.
```

`python3 scripts/kontrollera_integritet.py` (AVVIKELSE: 3 FEL / 7 pre-existing Bet.-DoP-raden utan giltigt format — Schiedel PERMETER 25, redan kant som orort fore 561c):
```
VARNING: 7 rader har registret ett varde utan giltigt format
     Schiedel PERMETER 25 DN (80-300) Bet.1 reg='009-DOP-2018-06-04' parser=None
     ...
RESULTAT: 3 FEL
```

`bash scripts/server.sh status`:
```
stoppad
```

`python3 scripts/granska.py --session 561c --bas b2d882a`:
```
SKREV /Users/max/StartKlart/output/granskning/561c.md
```

Nyckelord: granska.

## Förslag

1. **output-volym i docker-compose saknas** (AJD AVVIKELSE, upprepat från 554 AHY). `output/kund_lankar/` och körningsmappar försvinner vid container-recreate. Nasta session: lägg till `./output:/app/startklart/output` som bind-mount i `docker-compose.override.yml`, så reservlänken `/h/kund/<token>` och mock-mejl-arkivet överlever rebuilds.
2. **modeller-API saknar `dop_sha256`/`dop_url`** (AJE (h) AVVIKELSE, upprepat från 554). Lagga till `dop_sha256` + `dop_url` i `/api/produkter/skorsten/modeller`-svaret så e2e-test kan verifiera zipens DoP mot registret utan separat kall.
3. **arende.json saknas i zip** (AJE (k) AVVIKELSE, upprepat från 554). Kontrollera varför generators skippar arende.json för eldstadsflödet; om det är avsiktligt (ingen e-tjänstinlämning i KUNDFLODE) borde det dokumenteras explicit som "zip-medlemmar for KUNDFLODE".
4. **Schiedel PERMETER 25 Bet.1-7: `reg='009-DOP-2018-06-04' parser=None`** (AJG kontrollera_integritet). 7 rader med DoP-nummerformat servern inte känner igen. Antingen: utvidga parsern i integritet-skriptet att acceptera format `NNN-DOP-ÅÅÅÅ-MM-DD`, eller uppdatera registret med korrekt DoP-nummer.

## HEAD

- HEAD lokalt (main): `c850042a25d00ab223c494d5aa23278c0b0a9351`
- origin/main: `c850042a25d00ab223c494d5aa23278c0b0a9351`
- VPS: `c850042` (utdata från AJF-kommandot `git pull`: `Updating 2ff04bd..c850042` → VPS nu på c850042)
