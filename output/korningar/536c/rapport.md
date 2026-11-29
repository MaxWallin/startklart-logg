# AVSLUTSRAPPORT — Session 536c (Samlad deploy)

## AFW — forkontroll

Status: OK (med AVVIKELSE).

- 15 sessioner i kön har KLAR eller AVBRUTEN (528b och 529b AVBRUTEN efter push, 541b AVBRUTEN 'processen finns inte' = känd bevakarbugg). Beslutsloggen har 'granskad'-rad per session.
- `git log --oneline 424ee8f..HEAD`: 25 commits (session + docs), inget annat.
- Diff mot skyddade sökvägar tom:
```
$ bash scripts/k.sh git diff --stat 424ee8f..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/
(tomt)
```
- Sviten med `bash scripts/svit.sh 536c`:
```
FAS A RESULTAT: passed=3857 failed=2 errors=0 skipped=9
FAS B1 RESULTAT: passed=32 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=3891 failed=2 errors=0 skipped=9
SVIT STOPP: skipped=9 failed=2 errors=0
```
- passed 3891 ≥ 3803 (OK), skipped 9 ≤ 10 (OK), errors 0 (OK), failed 2 → omkörning:
- De 2 fallna = `tests/test_mejl_kund_541_playwright.py::test_{iphone,dator}_steg5_via_riktigt_flode`. Filen saknas i `scripts/svit_kundflode.txt` och kördes i Fas A utan KUNDFLODE=1 (bygger `_KUNDFLODE === true`-check som timeout:ar).
- Omkörning med KUNDFLODE=1 + MEJL_TRANSPORT=mock:
```
$ bash scripts/k.sh bash -c 'python3 -m pytest tests/test_mejl_kund_541_playwright.py -q -rs'
...... [100%]
6 passed in 104.07s (0:01:44)
```
- 'Måste gå gröna'-filer separat (KUNDFLODE=1-server):
```
$ pytest tests/test_cacheversion_519.py ... tests/test_mejl_kund_541.py -q -rs
105 passed, 4 skipped in 146.20s
```
De 4 skipped = `test_pdf_layout_370.py:260 ingen innervagg`, baseline.

- **AVVIKELSE**: `scripts/svit_kundflode.txt` bör utökas med `tests/test_mejl_kund_541_playwright.py` (och ev. `tests/test_mejl_kund_541.py`). Förväntat 0 failed i hela sviten, fick 2 failed i Fas A p.g.a. saknad KUNDFLODE-registrering.
- Rapportrad -rs (de 9 skipped):
```
SKIPPED [4] tests/test_pdf_layout_370.py:260: ingen innervagg
SKIPPED [1] tests/test_kundguide_r5.py:115: qrcode-paketet installerat men ska ej användas
SKIPPED [1] tests/test_rivning_karta_238.py:240: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karta_238.py:256: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karttext_260.py:35: session 268: HTML-default ar gratt; "gult"-texten satts dynamiskt av map.js vid KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_pilot_laddning_257.py:112: laddning_syns_och_doljs provas bara med KARTBAKGRUND=flygbild
```

Nyckelord: passed — svitens slutrad innehåller `passed`.

## AFX — deploy

Status: OK (med AVVIKELSE om saknad bestandig volym).

- Serverns HEAD före = `424ee8f` (matchar spec):
```
$ ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
424ee8f
```
- Serverloggens tre tal:
```
discarding closed connection: 0
DB-fel pa forsta forsok: 0
/api/generate/eldstad.* 503: 0
```
- `df -h /`:
```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   27G  9.6G  74% /
```
- Mejlkontroll före bygget:
```
KUNDFLODE=1 MEJL_TRANSPORT=rest
CF_EMAIL_TOKEN=finns
```
MEJL_TRANSPORT ≠ mock → fortsätter. CF_EMAIL_TOKEN=finns → AFY (j) körs.
- Volym-check:
```
$ grep -nE "output|volumes" docker-compose.yml docker-compose.override.yml
docker-compose.yml:7:    volumes:
```
**AVVIKELSE**: ingen bestandig volym för `output/kund_lankar/` eller körningsmapparna — reservlänken `/h/kund/<token>` försvinner vid container-recreate. Inte STOPP per spec, redovisas.
- Tagg före bygget:
```
$ ssh root@89.167.47.25 'docker tag startklart-web:latest startklart-web:fore536c'
(OK, ingen utdata)
```
- `git pull && docker compose up -d --build`:
```
From https://github.com/MaxWallin/StartKlart
   424ee8f..2580de5  main       -> origin/main
Fast-forward
 36 files changed, 4580 insertions(+), 200 deletions(-)
...
 web  Built
 Container startklart-web-1  Recreate
 Container startklart-web-1  Recreated
 Container startklart-web-1  Starting
2580de5
 Container startklart-web-1  Started

real	0m8.345s
```
HEAD efter = `2580de5`.
- Env efter bygget:
```
KUNDFLODE=1 MEJL_TRANSPORT=rest
CF_EMAIL_TOKEN=finns
```
- Python i container:
```
Python 3.12.16
```
- `ls data/regler docs/regler static/img` (container):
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

static/img:
skorstenshojd_branschstandard.svg
takform
```
- `migrate.py --dry-run`:
```
Inga okorda migrationer.
```
- ERROR/Traceback sedan 10 min: 0 (`grep -c` exit 1 utan träffar).
- `/health` 200 vid första försöket (<1 s).

Nyckelord: migrations — AFX-utdata innehåller `migrations`.

## AFY — kontroll efter deploy

Status: OK (med AVVIKELSE om spec-text + mejltextens BILAGOR-lista).

Skript: `output/e2e_prod_536c/kor.py` (requests, inget mejl utom (j)).

### (a) fasadritning + preview
```
=== (a) preview ===
preview avstand_cc_nock_m = 3.66
preview PNG: w=2480 h=3506
(a1) OK: preview PNG hojd > bredd
...
sida 1: 420.00 x 297.00 mm
sida 2: 420.00 x 297.00 mm
(a2) OK: 2 sidor A3 liggande
(a3-5) OK: FASADRITNING, F-01/F-02, Lahall 12:9, Taby kommun
diff cc = 0.0000 m
(a6) OK: cc PDF == preview inom 0,01 m
(a7) OK: Planskiss 1:200
```

### (c) /health-polling under genereringen
```
=== generate (a) + /health-polling (c) ===
generate: status=200 tid=5.59s
11 /health-svar; min=0.144s max=0.409s
(c) OK: alla /health < 1,5 s
```

### (b) kontrollplan
```
=== (b) kontrollplan ===
(b) OK
```
Ingen Vedspisar/Åkersberga, kallrad finns, NVI 3000 i fasadritningen.

### (e) index.html + eldstad.js
```
=== (e) index.html + eldstad.js ===
alla ?v=-varden i HTML: ['20261115a']
(e1) OK: alla ?v=20261115a
(e2) OK: index.html har t.ex. BRYGGAN, ingen STOCKHOLM
(e3) OK: eld-kund-btn + Skicka handlingarna till kunden + zip-lank
(e4a) OK: index.html har Justera skorsten + Justera tak
(e4b) OK: eldstad.js innehaller innervagg_avstand_m + Vanster/hoger-text (konkatenerad)
```

**AVVIKELSE mot spec**: 'Justera skorsten' och 'Justera tak' finns i `static/index.html:793/854` (HTML-rubriker), inte i `eldstad.js`. Spec sa att eldstad.js skulle innehålla dem; verifierade i HTML istället. Förväntat: strängarna i eldstad.js. Fick: strängarna i index.html.

### (f) NVI 3000 yttermått
```
=== (f) NVI 3000 yttermatt ===
NVI 3000 yttermatt_bredd_m = 0.224
(f) OK: NVI 3000 yttermatt_bredd_m = 0.224
```

### (g) generate med NVI 3000 + innervagg höger 0,60 m
```
=== (g) generate med NVI 3000 + innervagg hoger 0,60 m ===
generate (g): status=200 tid=6.71s
run_id (g) = eldstad_taby_lahall_12_9_b527c653
zip_g-medlemmar: ['1_Situationsplan.pdf', '2_Planritning.pdf', '3_Fasadritning.pdf', '4_Prestandadeklaration_eldstad.pdf', '5_Prestandadeklaration_skorsten.pdf', '6_Kontrollplan.pdf', 'kundguide.pdf']
(g1) OK: planritning PLANRITNING, A-01, Taby kommun, 0,60 m, sett framifran, ingen Stockholm
(g2) OK: fasadritning Skorsten 0,22 m, Taby kommun
(g3) renderat planritning sida1 och fasad sida1
```

Bilder lästa av Claude:
- `output/e2e_prod_536c/2_Planritning.png` — A3 1:100 i landskap. Titel 'Planritning – Eldstad (skala 1:100) Täby Lahäll 12:9'. Norrpil 'N' uppe till höger. Skalstock 0-5 m nere vänster. Fastighetsytans polygon ritad med ytterväggens insida (streckad svart) och brandavstånd 500 mm runt eldstaden (röd streckad). Eldstad i hörn med måttpilar: '0,0 m' upp mot norra ytterväggen och '0,60 m' ner mot södra innerväggen. Rumsrad under: 'Innervägg 0,60 m söder om eldstaden (höger sett framifrån).'. Namnruta nere höger: StartKlart, Fastighet=Lahäll 12:9, Kommun=Täby kommun, Innehåll=Plan, eldstadens placering, Skala=1:100 (A3), Datum=2026-11-15, Ritningsnummer=A-01, Blad=1 / 1, Status=För anmälan. Ingen Stockholm någonstans.
- `output/e2e_prod_536c/3_Fasadritning_g_sida1.png` — F-01 blad 1/2, 'FASAD MOT ÖSTER (A)', Långsida · Skala 1:50. Byggnadens längd 12,4 m. Skorstenen uppe på taket med måttpil 'Skorsten 0,22 m' (NVI 3000 yttermått ur Neon). Nock-höjd 4,92 m, Takfot 2,70 m, nivåer ±0,00 / +2,70 / +4,92. Vid skorstenen: 'Skorstenens topp 4,38 m' och 'Skorstenen under nock 0,54 m (se not 1)'. Nyckelplan med vyriktning A (pil österut) och norrpil. ANMÄRKNINGAR-ruta höger med rubrikerna 'Skorsten', 'Not 1' och 'Allmänt' — innehåll stämmer med NVI 3000 fall 2 och Max B-508b-besluten. Namnruta: Fastighet=Lahäll 12:9, Kommun=Täby kommun, Innehåll=Fasad A (långsida), nyckelplan, Skala=1:50 (A3), Datum=2026-11-15, Ritningsnummer=F-01, Blad=1 / 2, Status=För anmälan.

### (h) DoP skorsten sha256
```
DoP skorsten sha256 = 106d66392c643429812942303a657ddc44d2d9d958f2fd7071a9e60695de43a6
```
SELECT mot Neon:
```
$ python3 -c "...SELECT sha256 FROM dokument WHERE produkt_id='5d2268ef-2d06-467a-b86d-269decc8b6a1' AND doktyp='dop'..."
[{'doktyp': 'dop', 'sha256': '106d66392c643429812942303a657ddc44d2d9d958f2fd7071a9e60695de43a6'}]
```
Matchar.

### (i) ogiltig e-post
```
=== (i) POST /api/mejl/kund/skicka ogiltig e-post ===
(i) status=400 svar=b'{"detail":"Ogiltiga tecken i e-postadress"}'
(i) OK: 4xx med svensk text
```

### (j) ETT testmejl till info@startklart.ai
```
=== (j) ETT testmejl till info@startklart.ai ===
(j) status=200 tid=2.88s svar={"status":"skickat","mottagare":"in***@startklart.ai","leveranssatt":"bilagor","bilagor":["kundguide.pdf","1_Situationsplan.pdf","2_Planritning.pdf","3_Fasadritning.pdf","4_Prestandadeklaration_eldstad.pdf","5_Prestandadeklaration_skorsten.pdf","6_Kontrollplan.pdf"],"bytes_total":276578,"message_id":"<K9pwRzd3yvLncGWwmRkRNM0fpNvOhPOjhPFC@startklart.ai>","varningar":[],"lank_url":null}
```

Gmail-kontroll:
- Thread `1a1deb1d16a9ae77`, 10:12:29 UTC
- Avsändare: `StartKlart <handlingar@startklart.ai>`
- Mottagare: `info@startklart.ai`
- Subject: `Handlingar för anmälan — eldstad`
- 7 bilagor: kundguide.pdf, 1_Situationsplan.pdf, 2_Planritning.pdf, 3_Fasadritning.pdf, 4_Prestandadeklaration_eldstad.pdf, 5_Prestandadeklaration_skorsten.pdf, 6_Kontrollplan.pdf

Mejlets text (ordagrant):
```
Testmejl deploy 536c

Öppna kundguide.pdf först och följ stegen där.

Öppna e-tjänsten: https://service.taby.se/TAB-BYGG-PBL

BILAGOR
1_Situationsplan.pdf: laddas upp i fältet Situationsplan
2_Planritning.pdf: laddas upp i fältet Planritning
3_Fasadritning_1.pdf: laddas upp i fältet Fasadritning
4_Fasadritning_2.json: laddas upp i fältet Fasadritning
5_Prestandadeklaration_eldstad.pdf: laddas upp i fältet Övriga filtyper
6_Prestandadeklaration_skorsten.pdf: laddas upp i fältet Övriga filtyper
7_Kontrollplan.pdf: laddas upp i fältet Övriga filtyper
kundguide.pdf: steg-för-steg-guiden, laddas inte upp

FRÅGOR?
StartKlart
info@startklart.ai

Skickat via StartKlart.
Så hanterar vi dina uppgifter: https://startklart.ai/integritet
```

**AVVIKELSE (j)**: BILAGOR-listan i mejltexten namnger `3_Fasadritning_1.pdf` + `4_Fasadritning_2.json` (!) och skiftar DoP/kontrollplan till 5-7, men de verkliga bilagorna i mejlet (och i zip:en) heter `3_Fasadritning.pdf` (en PDF) + `4_Prestandadeklaration_eldstad.pdf` + `5_Prestandadeklaration_skorsten.pdf` + `6_Kontrollplan.pdf`. Rotorsak oklar — pekar mot urval-byggaren i `startklart/mejl/byggare.py` vs. `arcname_map`. Förväntat: bilagorna i texten matchar zip:ens innehåll. Lagd i Kända rester; ingen rättning i denna session.

(a)-(i) är krav för Status — OK. (j) redovisad.

Nyckelord: e2e_prod_536c — AFY-utdata innehåller `e2e_prod_536c`.

## AFZ — dokumenten

Status: OK.

- STATUS.md: ny `## Session 536c` överst, `## Session 539` flyttad till `docs/status_arkiv.md` (överst). 'Senast uppdaterad: 2026-11-15 (session 536c)'. Nästa punkt 1 uppdaterad med commit `2580de5`. Kända rester utökade (rate-limit in-memory; `_OUTPUT_DIR` vs `config.OUTPUT_DIR`; mejltextens BILAGOR-lista; output-volym saknas).
- CLAUDE.md: hashen `2580de5` på raden 'Produktion kör commit ...'.
- `tests/test_docs_storlek.py`: 5 passed (STATUS.md 19879 B < 20000, CLAUDE.md 8608 B < 30000).
- Commit + push:
```
$ git add CLAUDE.md STATUS.md docs/status_arkiv.md
$ git commit -m 'docs: uppdatera CLAUDE.md och STATUS.md'
[main a375502] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 59 insertions(+), 35 deletions(-)
$ git push origin main
   2580de5..a375502  main -> main
```
- Server git pull:
```
$ ssh root@89.167.47.25 'cd /opt/startklart && git pull'
Updating 2580de5..a375502
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 60 +++++++++++++++++++++++-----------------------------
 docs/status_arkiv.md | 32 ++++++++++++++++++++++++++++
 3 files changed, 59 insertions(+), 35 deletions(-)
From https://github.com/MaxWallin/StartKlart
   2580de5..a375502  main       -> origin/main
```

Nyckelord: COMMITS — AFZ-utdata innehåller `COMMITS`.

## AGA — avslut

Status: OK.

- `pilotklart.py`: 5/5 PASS (0160/0188/0162/0117/0115).
- `granska.py --session 536c --bas 424ee8f`:
```
SKREV /Users/max/StartKlart/output/granskning/536c.md
```
- `scripts/server.sh status`: `stoppad`.

Nyckelord: granska — AGA-utdata innehåller `granska`.

## Förslag

1. Utöka `scripts/svit_kundflode.txt` med `tests/test_mejl_kund_541.py` och `tests/test_mejl_kund_541_playwright.py` så svit.sh startar Fas B-server med KUNDFLODE=1 och filerna inte faller i Fas A.
2. Rätta mejltextens BILAGOR-lista i `startklart/mejl/byggare.py` — just nu listar texten `3_Fasadritning_1.pdf` + `4_Fasadritning_2.json` (!) medan zip:en bara har en `3_Fasadritning.pdf`. Prio: AVVIKELSE syns för varje kund som får mejl.
3. Lägg till en bestandig volym för `output/kund_lankar/` i `docker-compose.yml` på servern innan reservlänken (>4,8 MB) används skarpt. I dag försvinner lagrade token-filer vid container-recreate.
4. Städa dubbel-sökvägen `_OUTPUT_DIR` vs `config.OUTPUT_DIR` i `routes/mejl.py` — produktionen skriver till `config.OUTPUT_DIR`, men reservlänken och mock-utskick skriver fortfarande till `_OUTPUT_DIR`.
5. Rätta spec-formuleringen 'eldstad.js innehåller Justera skorsten / Justera tak' — strängarna sitter i `static/index.html:793/854`.

## HEAD lokalt / origin/main / VPS

- HEAD lokalt: `a375502` (docs-commit efter session 536c).
- origin/main: `a375502` (push 'docs: uppdatera CLAUDE.md och STATUS.md').
- VPS (ur AFZ-kommandot `git pull`): `Updating 2580de5..a375502 ... Fast-forward ... 2580de5..a375502 main -> origin/main` → serverns HEAD = `a375502`.
