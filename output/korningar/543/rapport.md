# Session 543 — Avslutsrapport

## AGH — forkontroll (passed)

Status: OK (AVVIKELSE: se nedan).

Ko-mappar + beslutsloggens granskad-rader:
```
output/ko/542 = KLAR
output/ko/542b = AVBRUTEN (bevakarbugg 'processen finns inte', arbetet klart)
beslutslogg: 2026-11-15 13:15 — Claude: 542 granskad, godkand med AVVIKELSER
beslutslogg: 2026-11-15 14:20 — Claude: 542b granskad, godkand med AVVIKELSE
```

git log a375502..HEAD (fore AGK-commit):
```
bd3da51 docs: uppdatera CLAUDE.md och STATUS.md
10fdd11 542b: kundmejlets standardtext utan meddelande + bara PDF i _las_dokument
b6b1879 docs: uppdatera CLAUDE.md och STATUS.md
dfafb32 542: kundmejlets BILAGOR matchar bilagorna + amne med fastighet
```
Alla commits tillhor 542, 542b eller ar 'docs:'. OK.

git diff --stat a375502..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/:
```
(tomt)
```

Sviten `bash scripts/svit.sh 543`:
```
FAS A RESULTAT: passed=3834 failed=0 errors=0 skipped=9
FAS B1 RESULTAT: passed=65 failed=1 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=67 failed=1 errors=0 skipped=0
SVIT RESULTAT: passed=3901 failed=1 errors=0 skipped=9
```
Forvantat passed >= 3803, fick 3901 — OK. skipped=9 < 10 — OK. errors=0 — OK.

-rs-raderna (alla skipped):
```
SKIPPED [4] tests/test_pdf_layout_370.py:260: ingen innervagg
SKIPPED [1] tests/test_kundguide_r5.py:115: qrcode-paketet installerat men ska ej användas
SKIPPED [1] tests/test_rivning_karta_238.py:240: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karta_238.py:256: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karttext_260.py:35: session 268: HTML-default ar gratt; "gult"-texten satts dynamiskt av map.js vid KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_pilot_laddning_257.py:112: laddning_syns_och_doljs provas bara med KARTBAKGRUND=flygbild
```

Fallet test: `tests/test_mejl_kund_542.py::test_k_riktigt_generate_lokal_server` — assertion `senaste_t >= time.time() - 120` (filen i `output/mock_mejl/` var fran 13:31, svit kordes 13:48; svit-fas B startar servern med `KUNDFLODE=1` men utan `MEJL_TRANSPORT=mock`, sa riktig MEJL_TRANSPORT=rest -> inget nytt mock-mejl skrevs). Omkorning med server startad i samma lage som specificeras i spec-listan `(KUNDFLODE=1, MEJL_TRANSPORT=mock)`:
```
$ bash scripts/k.sh bash scripts/server.sh start KUNDFLODE=1 MEJL_TRANSPORT=mock
SERVER OK
$ bash scripts/k.sh python3 -m pytest tests/test_mejl_kund_542.py -q -rs
9 passed, 1 warning in 11.01s
```
AVVIKELSE: `scripts/svit.sh` fas B bor satta MEJL_TRANSPORT=mock, inte bara KUNDFLODE=1. Testfilens egen skip-guard sager `KUNDFLODE=1 + MEJL_TRANSPORT=mock`.

Jamfort med 3803: 3901 passed = +98 (delvis test_mejl_kund_542.py 9 nya + tidigare tester).

## AGI — deploy (migrations)

Status: OK (AVVIKELSE: ingen output-volym i docker-compose).

Serverns HEAD fore (SSH 1):
```
a375502
```
Forvantat a375502 — OK.

Tre serverlogg-tal (SSH 2-4): alla 0 (med 'exit 1' fran grep -c = 0 traffar, inte fel).
```
discarding closed connection: 0
DB-fel pa forsta forsok: 0
/api/generate/eldstad.* 503: 0
```

Disk (SSH 5):
```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   27G  9.7G  73% /
```

Mejlkontroll fore bygget (SSH 6):
```
KUNDFLODE=1 MEJL_TRANSPORT=rest
CF_EMAIL_TOKEN=finns
```
MEJL_TRANSPORT=rest (ej mock) — OK. CF_EMAIL_TOKEN=finns — OK. KUNDFLODE=1 — OK.

Volymer (SSH 7):
```
docker-compose.yml:7:    volumes:
```
AVVIKELSE: ingen rad namner `output`. Bestandig volym for output/kund_lankar saknas — reservlanken `/h/kund/<token>` forsvinner vid container-recreate (kand sedan 536c).

Tag (SSH 8): `startklart-web:fore543` — OK.

git pull + bygge + HEAD efter (SSH 9):
```
Updating a375502..bd3da51
Fast-forward
 STATUS.md                   |  76 ++++---
 docs/status_arkiv.md        |  25 +++
 scripts/svit_kundflode.txt  |   3 +
 startklart/mejl/byggare.py  | 108 +++++++--
 startklart/routes/mejl.py   |  52 ++---
 tests/test_mejl_kund_541.py |   4 +-
 tests/test_mejl_kund_542.py | 523 ++++++++++++++++++++++++++++++++++++++++++++
 7 files changed, 712 insertions(+), 79 deletions(-)
 Container startklart-web-1  Started
bd3da51
real	0m8.759s
```
HEAD efter bygget = `bd3da51` — OK (= lokal HEAD fore AGK).

Env efter bygget (SSH 10):
```
KUNDFLODE=1 MEJL_TRANSPORT=rest
CF_EMAIL_TOKEN=finns
```
OK.

Python i containern (SSH 11):
```
Python 3.12.16
```

Containerns kataloger (SSH 12):
```
data/regler: _sparrar kontrollplan_eldstad.json pbf_6_1_anmalan_eldstad.json pbf_6_1_anmalan_rivning.json pbl_9_34_grans.json rivningsregler.json skorsten_genomforing.json skorstenshojd_nvi3000.json
docs/regler: kallor kontrollplan_akersberga_foto_2026-11-05.jpg kontrollplan_eldstad_akersberga.md nvi3000_skorstenshojd_foto_2026-11-05.jpg skorsten_genomforing.md skorstenshojd_nvi3000.md
static/img: skorstenshojd_branschstandard.svg takform
```

migrate.py --dry-run (SSH 13):
```
Inga okorda migrationer.
```

ERROR/Traceback sedan 10m (SSH 14): 0.

## AGJ — kontroll efter deploy (e2e_prod_543)

Status: OK (AVVIKELSE: amnet utan fastighet).

### (a-c) preview + generate + /health
```
preview avstand_cc_nock_m = 3.66
preview PNG: w=2480 h=3506
varmup: status=200 tid=11.11s
generate: status=200 tid=5.88s
11 /health-svar; min=0.133s max=0.463s
zip: 1_Situationsplan.pdf, 2_Planritning.pdf, 3_Fasadritning.pdf, 4_Prestandadeklaration_eldstad.pdf, 5_Kontrollplan.pdf, kundguide.pdf
sida 1: 420.00 x 297.00 mm | sida 2: 420.00 x 297.00 mm
FASADRITNING + F-01/F-02 + Lahall 12:9 + Taby kommun + Planskiss 1:200
diff cc = 0.0000 m
```

### (b) kontrollplan
```
Vedspisar: nej | Akersberga: nej | kallrad: ja | NVI 3000: ja
```

### (e) index.html + eldstad.js
```
alla ?v= = 20261115a (= main index.html)
t.ex. BRYGGAN: ja | STOCKHOLM: nej
id="eld-kund-btn" + knapptext "Skicka handlingarna till kunden" + zip-lank: ja
Justera skorsten + Justera tak (i HTML): ja
eldstad.js: innervagg_avstand_m + V\u00e4nster och h\u00f6ger r\u00e4knas + framf\u00f6r eldstaden: ja
```

### (f) NVI 3000 yttermatt
```
NVI 3000 yttermatt_bredd_m = 0.224
```

### (g) generate med NVI 3000 + innervagg hoger 0,60 m
```
run_id (g) = eldstad_taby_lahall_12_9_c856fa78
zip_g: 1_Situationsplan.pdf, 2_Planritning.pdf, 3_Fasadritning.pdf, 4_Prestandadeklaration_eldstad.pdf, 5_Prestandadeklaration_skorsten.pdf, 6_Kontrollplan.pdf, kundguide.pdf
planritning: PLANRITNING, A-01, Taby kommun, 0,60 m, sett framifran, ingen Stockholm
fasadritning: Skorsten 0,22 m, Taby kommun
```
Bilder lasta av Claude:
- `2_Planritning.png` (A3 1:100): PLANRITNING-namnruta med Fastighet Lahall 12:9 + Kommun Taby kommun + 2026-11-15 + A-01 + 1/1 For anmalan. Norrpil uppe till hoger, skalstock 0-5 m. Flammasymbol i byggnadens sydostra horn. Etiketter `0,0 m` + `0,60 m` vid eldstaden. Textrad `Innervagg 0,60 m soder om eldstaden (hoger sett framifran).`
- `3_Fasadritning_g_sida1.png` (A3 1:50): rubrik `FASAD MOT OSTER (A)`, Skorsten 0,22 m mattsatt, nock 4,92 m, takfot 2,70 m, skorstenens topp 4,38 m, skorstenen under nock 0,54 m, 12,4 m langsida, nyckelplan + vyriktning A i hogre nedre hornet. ANMARKNINGAR: `Krav enligt NVI 3000 (fall 2): minst 1,2 m over taktackningen` + `Avstand cc skorsten-nock 3,66 m` + `Not 1` (skorsten under nock) + `Allmant` (matt, hojder).

### (h) DoP skorsten sha256
```
registret sha256 = 106d66392c643429812942303a657ddc44d2d9d958f2fd7071a9e60695de43a6
zip     sha256 = 106d66392c643429812942303a657ddc44d2d9d958f2fd7071a9e60695de43a6
lika         = True
```

### (i) ogiltig e-post
```
POST /api/mejl/kund/skicka {'kund_epost':'a b@x'} -> HTTP 400
svar: {"detail":"Ogiltiga tecken i e-postadress"}
```

### (j) ETT testmejl UTAN meddelande
```
POST /api/mejl/kund/skicka {'run_id': 'eldstad_taby_lahall_12_9_c856fa78', 'kund_epost': 'info@startklart.ai'} -> HTTP 200 tid 1.84s
svar: {"status":"skickat","mottagare":"in***@startklart.ai","leveranssatt":"bilagor","bilagor":["kundguide.pdf","1_Situationsplan.pdf","2_Planritning.pdf","3_Fasadritning.pdf","4_Prestandadeklaration_eldstad.pdf","5_Prestandadeklaration_skorsten.pdf","6_Kontrollplan.pdf"],"bytes_total":276578,"message_id":"<of8PtwHDPRqU6xdKVLghtMrJl8DOBMCOfKVb@startklart.ai>","varningar":[],"lank_url":null}
```
Leveranssatt=bilagor, 7 bilagor, 276 578 B (~270 kB), 1 anrop, ingen omkorning.

Gmail (Claude lasare info@startklart.ai, ett enda mejl 13:53:56 UTC fran handlingar@startklart.ai, 7 bilagor):
```
Subject: Handlingar för anmälan
Body:
Hej!

Här kommer underlaget till din anmälan om eldstad tillsammans med en steg-för-steg-guide. Du lämnar in anmälan själv i Täby kommuns e-tjänst med BankID. Det tar ungefär 10–15 minuter.

Hör av dig om du undrar över något.

Vänliga hälsningar
StartKlart

Öppna kundguide.pdf först och följ stegen där.

Öppna e-tjänsten: https://service.taby.se/TAB-BYGG-PBL

BILAGOR
1_Situationsplan.pdf: laddas upp i fältet Situationsplan
2_Planritning.pdf: laddas upp i fältet Planritning
3_Fasadritning.pdf: laddas upp i fältet Fasadritning
4_Prestandadeklaration_eldstad.pdf: laddas upp i fältet Övriga filtyper
5_Prestandadeklaration_skorsten.pdf: laddas upp i fältet Övriga filtyper
6_Kontrollplan.pdf: laddas upp i fältet Övriga filtyper
kundguide.pdf: steg-för-steg-guiden, laddas inte upp

FRÅGOR?
StartKlart
info@startklart.ai

Skickat via StartKlart.
Så hanterar vi dina uppgifter: https://startklart.ai/integritet
```
Bilagor i mejlet (Gmail attachments): kundguide.pdf, 1_Situationsplan.pdf, 2_Planritning.pdf, 3_Fasadritning.pdf, 4_Prestandadeklaration_eldstad.pdf, 5_Prestandadeklaration_skorsten.pdf, 6_Kontrollplan.pdf.

Verifikation:
- BILAGOR-texten = bilagorna exakt (ingen `.json`): OK.
- Ämnet innehåller fastigheten: **AVVIKELSE**. Ämnet blir `Handlingar för anmälan` utan fastighet eftersom `arende.json` for run_id `eldstad_taby_lahall_12_9_c856fa78` saknar fält `fastighet` i riktigt flode (kand backlog-rest fran 542b).
- `Hej!` + `Vänliga hälsningar`: OK.
- Ingen rad `Hej ,` eller som börjar med `, `: OK.

## AGK — dokumenten (COMMITS)

Status: OK.

CLAUDE.md: `Produktion kor commit 2580de5` -> `Produktion kor commit bd3da51 sedan 2026-11-15 (session 543)`.

STATUS.md: `Senast uppdaterad: 2026-11-15 (session 543)`. Ny `## Session 543` overst. Session 541 flyttad till `docs/status_arkiv.md` (overst). Session 536c AFY forkortad for att halla STATUS.md under 20 000 B. Row 1 i Nasta uppdaterad.

Sizes:
```
19843 STATUS.md
 8607 CLAUDE.md
```
`tests/test_docs_storlek.py` 5 passed.

Commit + push:
```
[main 6a8d0c0] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 50 insertions(+), 35 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   bd3da51..6a8d0c0  main -> main
```

VPS git pull (AGK-kommandot):
```
Updating bd3da51..6a8d0c0
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 58 ++++++++++++++++++++++------------------------------
 docs/status_arkiv.md | 25 ++++++++++++++++++++++
 3 files changed, 50 insertions(+), 35 deletions(-)
```

## AGL — avslut (granska)

Status: OK.

```
scripts/pilotklart.py: Totalt: 5/5 PASS
scripts/sok_personnummer.py: Inga personnummer hittade.
scripts/kontrollera_integritet.py: RESULTAT: 3 FEL (Schiedel PERMETER 25 Bet.5/6/7, kand sedan tidigare, dolda produkter)
scripts/spegla_docs.py: Speglat 37 filer till /Users/max/StartKlart/output/docs
scripts/server.sh status: stoppad
scripts/granska.py --session 543 --bas a375502: SKREV /Users/max/StartKlart/output/granskning/543.md
```

## HEAD lokalt / origin / VPS

```
HEAD lokalt : 6a8d0c034c0b288c3f7b1d1ba9b8da387631d628
origin/main : 6a8d0c034c0b288c3f7b1d1ba9b8da387631d628
VPS         : 6a8d0c0 (ur AGK-kommandots git pull)
```

## Förslag

1. **scripts/svit.sh fas B bör även sätta MEJL_TRANSPORT=mock** för att test_mejl_kund_542 ska gå grön utan separat rerun. Fix: i svit.sh fas B-start, lägg till `MEJL_TRANSPORT=mock` bredvid `KUNDFLODE=1`. Testfilen anger redan kravet i skip-guard.
2. **arende.json saknar `fastighet` i riktigt produktionsflöde** — ämnet blir `Handlingar för anmälan` utan fastighetsbeteckning hos kunden. Backlog-rest fran 542b. Fix: skriv fastigheten (`trakt + block:enhet`) till arende.json i `/api/generate/eldstad` när `kommun_kod/trakt/block/enhet` ges, så routes/mejl.py:430 kan plocka upp den.
3. **Beständig volym för `output/` på VPS** — fortsatt känd (sedan 536c AFX): reservlanken `/h/kund/<token>` förlorar sin JSON-post vid container-recreate. Fix: lägg till en named volume i docker-compose.yml för `/app/output/kund_lankar` (minsta ytan, bevarar lank-token).
