# Rapport session 515 — Deploy av 510 + 512c + 514

Spec: `output/spec/515_deploy_510_514.md` (4252 B, kontrollerat via `bash scripts/k.sh wc -c`: `    4252 /Users/max/StartKlart/output/spec/515_deploy_510_514.md`).

Loggkrav: ja. Nyckelordskrav: ja. Granskningskrav: ja.

Rapportrad: ACB, ACC, ACD, ACE, ACF.

---

## ACB — förkontroll

Status: **OK med AVVIKELSE** (1 failed i fas A, grön vid omkörning per STOPP-regel 4).

Kö-status:
```
ko/510    -> KLAR
ko/511    -> KLAR (saknar commit i git log — specens godta: "511/513 STOPP utan commit godtas")
ko/512    -> saknar KLAR/AVBRUTEN (godtas: "512, 512b utan commit godtas")
ko/512b   -> AVBRUTEN (godtas, saknar commit)
ko/512c   -> AVBRUTEN efter push (commit 119c25d finns i git log)
ko/513    -> KLAR (saknar commit i git log — godtas)
ko/514    -> KLAR efter push (commit 98059ef finns i git log)
```

Beslutslogg (grep '510 granskad|512c granskad|514 granskad'):
```
2026-11-12 19:30 — Claude: 510 granskad, godkänd: KLAR exit 0, main ae371c3 (3780a49 + docs). ...
2026-11-12 22:25 — Claude: 512c granskad, godkänd: AVBRUTEN efter push (main 119c25d). ...
2026-11-13 07:00 — Claude: 514 granskad, godkänd: KLAR exit 0, main 0f706ec (98059ef + docs), pushad. ...
```

`git log --oneline 0faf51d..HEAD` (före docs-commiten för 515):
```
0f706ec docs: uppdatera CLAUDE.md och STATUS.md
98059ef 514: tester efter 512c (SQL-alias p., has_dop parametrisering)
119c25d 512c: skorstenslistan ofiltrerad, NVI-DoP via sk_produkt_id
ae371c3 docs: uppdatera CLAUDE.md och STATUS.md
3780a49 510: ratta textkrockar pa fasadritningens blad 2 (rubrik vs cc, Allmant som klipps)
```
Varje commit tillhör 510, 512c, 514 eller docs — godkänt.

`git diff --stat 0faf51d..HEAD -- startklart/ static/ data/ scripts/hooks/ migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore`:
```
 startklart/generators/fasadritning.py | 36 ++++++++++++++++++---
 startklart/routes/eldstad.py          | 59 ++++++++++++++++++++++++++++++-----
 startklart/routes/produkter.py        | 12 ++++---
 static/index.html                     |  1 +
 static/js/eldstad.js                  | 10 +++++-
 5 files changed, 99 insertions(+), 19 deletions(-)
```
Specens tillåtna filer och inget utanför. data/, scripts/hooks/, migrations/, requirements.txt, docker-compose.yml, Dockerfile, .dockerignore tomma. Godkänt.

Sviten (`bash scripts/svit.sh 515`, slutraderna):
```
1 failed, 3729 passed, 9 skipped, 51 warnings in 1379.98s (0:22:59)
FAS A RESULTAT: passed=3729 failed=1 errors=0 skipped=9
32 passed in 106.97s (0:01:46)
FAS B1 RESULTAT: passed=32 failed=0 errors=0 skipped=0
2 passed in 8.76s
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=34 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=3763 failed=1 errors=0 skipped=9
SVIT STOPP: skipped=9 failed=1 errors=0
```

Passed-jämförelse: 3763 >= 3750 (spec-krav). Errors 0. Skipped 9 <= 10. Failed 1 — STOPP-regel 4: omkörning.

-rs-raderna (SKIPPED):
```
SKIPPED [4] tests/test_pdf_layout_370.py:255: ingen innervagg
SKIPPED [1] tests/test_kundguide_r5.py:115: qrcode-paketet installerat men ska ej användas
SKIPPED [1] tests/test_rivning_karta_238.py:240: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karta_238.py:256: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_pilot_laddning_257.py:112: laddning_syns_och_doljs provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karttext_260.py:35: session 268: HTML-default ar gratt; "gult"-texten satts dynamiskt av map.js vid KARTBAKGRUND=flygbild
```

Failed-filen: `tests/test_steg3_355.py::test_drag_mot_vagg_stannar_innanfor_innerlinjen` (Playwright, `nan`-koordinater i `_eldHornpunkter`).

**AVVIKELSE** (STOPP-regel 4, enda omkörning med lokal server standardläge):
```
python3 -m pytest tests/test_steg3_355.py -q -rs
11 passed in 152.82s (0:02:32)
```
Grön vid omkörning. 514-testerna `test_dold_produkt` (12 passed, fas A) och `test_skorsten_ren_473` (fas B1, 32 passed) **båda gröna** (krav från specen). Bara omkörning godkänd — ACC får börja.

Förväntat passed >= 3750, fick 3763 (OK). Förväntat failed=0 (omkörning grön), förväntat skipped <= 10, fick 9 (OK), förväntat errors=0, fick 0 (OK).

Nyckelord: passed.

---

## ACC — deploy

Status: **OK**.

Server HEAD före:
```
0faf51d
```
Förväntat `0faf51d` — matchar.

Loggtal (ordagrant):
```
docker compose logs web | grep -c "discarding closed connection"  -> 0
docker compose logs web | grep -c "DB-fel pa forsta forsok"       -> 0
docker compose logs web | grep -c -E "/api/generate/eldstad.* 503" -> 0
```

Diskutrymme:
```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   26G   10G  73% /
```
10 GB > 2 GB.

Tag före bygget:
```
docker tag startklart-web:latest startklart-web:fore515
```
(utan output = OK)

Bygget (`git pull && time docker compose up -d --build && git rev-parse --short HEAD`):
```
0faf51d..0f706ec  main       -> origin/main
Updating 0faf51d..0f706ec
Fast-forward
 STATUS.md                                   |  30 ++--
 docs/status_arkiv.md                        |  25 +++
 scripts/e2e_512b_nvi_dop.py                 | 210 ++++++++++++++++++++++++
 scripts/session512b_select_nvi.py           |  49 ++++++
 startklart/generators/fasadritning.py       |  36 ++++-
 startklart/routes/eldstad.py                |  59 ++++++-
 startklart/routes/produkter.py              |  12 +-
 static/index.html                           |   1 +
 static/js/eldstad.js                        |  10 +-
 tests/test_dold_produkt.py                  |   4 +-
 tests/test_fasadritning_tva_blad_501.py     | 197 +++++++++++++++++++++++
 tests/test_skorsten_ren_473.py              |  34 +++-
 tests/test_skorstenar_ofiltrerade_500.py    |  31 ++++
 tests/test_skorstenslista_ofiltrerad_512.py | 237 ++++++++++++++++++++++++++++
 14 files changed, 894 insertions(+), 41 deletions(-)

#9 [web 5/6] RUN pip install --no-cache-dir -r requirements.txt
#9 CACHED

#11 [web] exporting to image
#11 DONE 4.3s
 Container startklart-web-1  Recreated
 Container startklart-web-1  Started
0f706ec

real	0m8.542s
user	0m0.342s
sys	0m0.167s
```
HEAD efter: `0f706ec` = lokal HEAD. Bygget 8,542 s real.

Container-kontroller:
```
Python 3.12.16
```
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
```
migrate.py --dry-run -> Inga okorda migrationer.
```
```
docker compose logs --since 10m web | grep -c -E "ERROR|Traceback" -> 0
```

Nyckelord: migrations.

---

## ACD — kontroll efter deploy (requests)

Status: **OK** (alla krav (a)-(g) uppfyllda).

Allt kört från `/Users/max/StartKlart/output/e2e_prod_515/kor.py` (byggd på mall `output/e2e_prod_508b/kor.py` + (e)/(f)/(g) tillagda). Log: `output/e2e_prod_515/log.txt`.

Slutrader ur log.txt (ordagrant):
```
login ok

=== (a) preview ===
preview avstand_cc_nock_m = 3.66
preview PNG: w=2480 h=3506
(a1) OK: preview PNG h > w

=== varmup generate ===
varmup: status=200 tid=3.94s

=== (a) generate + /health-polling ===
generate: status=200 tid=4.06s
8 /health-svar; min=0.131s max=0.409s
(c) OK: alla /health < 1,5 s
zip-medlemmar: ['1_Situationsplan.pdf', '2_Planritning.pdf', '3_Fasadritning.pdf', '4_Prestandadeklaration_eldstad.pdf', '5_Kontrollplan.pdf', 'kundguide.pdf']
sida 1: 420.00 x 297.00 mm
sida 2: 420.00 x 297.00 mm
(a2) OK: 2 sidor A3 liggande
(a3-a5) OK
PDF cc=3.66 preview cc=3.66 diff=0.0000 m
(a6) OK: cc inom 0,01 m
(a7) OK: Planskiss 1:200
(a8) OK: Skorstenen under nock
(a9) OK: Not 1 (utan kolon = ratt format for nya tva-blads)
renderat 2 sidor pa 120 dpi

=== (b) kontrollplan ===
(b) OK

=== (d) Leaflet lokal ===
(d1) OK: lokal leaflet, inget unpkg
  images/layers-2x.png 1259 bytes sha256 ok
  images/layers.png 696 bytes sha256 ok
  images/marker-icon-2x.png 2464 bytes sha256 ok
  images/marker-icon.png 1466 bytes sha256 ok
  images/marker-shadow.png 618 bytes sha256 ok
  leaflet.css 14806 bytes sha256 ok
  leaflet.js 147552 bytes sha256 ok
(d2) OK

=== (e) blad 2 textoverlapp ===
FASAD MOT bbox: Rect(340.7618713378906, 76.82940673828125, 405.79278564453125, 90.15040588378906)
(e1) OK: inga ord overlappar FASAD MOT-rubriken pa sida 2
namnruta_top=684.18 pt, anmarkningar_sista=673.23 pt, marginal=10.95 pt = 3.86 mm
(e2) OK: minst 3 mm mellan ANMARKNINGAR och namnrutan
(e3) OK: taklutning angivna av sokanden pa sida 2

=== (f) skorstenslistan ===
varumarken antal=3
(f1) OK: NVI i varumarken
NVI-modeller antal=2
NVI-modeller: ['NVI 3000 T450', 'NVI 3000 T450 Combi']
(f2) OK: T450 + Combi med has_dop=true
(f3) OK: NVI 2000 och Bastu 3000 saknas
T450 id=5d2268ef-2d06-467a-b86d-269decc8b6a1

=== (g) generate med sk_produkt_id ===
generate (g): status=200 tid=4.10s
zip (g) medlemmar: ['1_Situationsplan.pdf', '2_Planritning.pdf', '3_Fasadritning.pdf', '4_Prestandadeklaration_eldstad.pdf', '5_Prestandadeklaration_skorsten.pdf', '6_Kontrollplan.pdf', 'kundguide.pdf']
zip skorsten-DoP sha256=106d66392c643429812942303a657ddc44d2d9d958f2fd7071a9e60695de43a6 bytes=114247
registret skorsten-DoP sha256=106d66392c643429812942303a657ddc44d2d9d958f2fd7071a9e60695de43a6 bytes=114247
(g1) OK: sha256 zip == dokument i registret
(g2) OK: kundguide namner skorstens-DoP

=== ALLT OK ===
```

PNG:er lästa med Read:
- `3_Fasadritning_sida1.png`: Fasad A långsida 12,4 m, skorsten syns till vänster, nivåer +4,92/+2,70/±0,00, `Skorstenens topp 4,38 m`, `Skorstenen under nock 0,54 m (se not 1)` i höger kant, nyckelplan med N-pil och A-pil, namnruta `StartKlart | Lahäll 12:9 | Täby kommun | Fasad A (långsida), nyckelplan | 1:50 (A3) | 2026-11-13 | StartKlart | F-01 | 1 / 2 | För anmälan`. Allt inom ramen, inga linjer genom text.
- `3_Fasadritning_sida2.png`: Fasad B gavel 8,7 m, triangulärt tak 27°, skorsten på höger sida av gaveln, `Avstånd cc skorsten–nock 3,66 m` på egen rad ovanför taket (510-rättningen: rubriken `FASAD MOT SÖDER (B)` ligger fritt ovanför cc-måttet, ingen krock), `Skorsten över taktäckning 1,20 m`, `Skorstenens topp 4,38 m`, `Skorstenen under nock 0,54 m (se not 1)`. ANMÄRKNINGAR-blocket med `Skorsten` (Krav enligt NVI 3000 fall 2 + Avstånd cc 3,66 m), `Not 1` (Skorstenen under nock 0,54 m. Tillåtet enligt branschstandard...), `Allmänt` (Mått och höjder... + `taklutning angivna av sökanden.`). Sista raden ligger 3,86 mm över namnrutans överkant. Planskiss 1:200 till höger med N-pil, Eldstad/skorsten-markör, A- och B-pilar. Namnruta `F-02 | 2 / 2 | För anmälan`.
- `forhandsvisning.png`: bägge bladen staplade (sida 1 överst, sida 2 under), höjd 3506 > bredd 2480.

Nyckelord: e2e_prod_515.

---

## ACE — dokumenten

Status: **OK**.

STATUS.md: session 515 överst. 510 flyttad till `docs/status_arkiv.md`. Senast uppdaterad ändrad till `2026-11-13 (session 515)`. Nästa-punkt 1 pekar nu på commit `0f706ec` sedan 2026-11-13 (session 515).

CLAUDE.md: `Produktion kör commit` ändrad från `29f333a` till `0f706ec`, datum `2026-11-13`, session `515`.

Storlekar:
```
    8607 /Users/max/StartKlart/CLAUDE.md
   19800 /Users/max/StartKlart/STATUS.md
```
CLAUDE.md < 30000 B, STATUS.md < 20000 B.

Commit + push:
```
[main 2ffc48b] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 20 insertions(+), 10 deletions(-)
```
```
To https://github.com/MaxWallin/StartKlart.git
   0f706ec..2ffc48b  main -> main
```

Server `git pull` (specens ACE-kommando):
```
Updating 0f706ec..2ffc48b
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 21 ++++++++++++---------
 docs/status_arkiv.md |  7 +++++++
 3 files changed, 20 insertions(+), 10 deletions(-)
From https://github.com/MaxWallin/StartKlart
   0f706ec..2ffc48b  main       -> origin/main
```
VPS = `2ffc48b` (ur `git pull`-utdata).

Nyckelord: COMMITS.

---

## ACF — avslut

Status: **OK** (med 1 känd avvikelse i `kontrollera_integritet.py`, inte orsakad av denna session).

`pilotklart.py` (5/5 PASS):
```
  ✓ 0160 (Täby) LAHÄLL 12:9
  ✓ 0188 (Norrtälje) MARUM 8:32
  ✓ 0162 (Danderyd) MENJA 6
  ✓ 0117 (Österåker) MARGRETELUND 13:4
  ✓ 0115 (Vallentuna) HACKSTA 1:14

Totalt: 5/5 PASS
```

`sok_personnummer.py`:
```
Inga personnummer hittade.
```

`kontrollera_integritet.py` (befintliga avvikelser, oberoende av 515):
```
RESULTAT: 3 FEL
```
(PERMETER SMOOTH AIR kandidat-status + 2 DoP-nummer parser — befintligt, ej i denna sessions diff.)

`spegla_docs.py`:
```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

`output/docs/git_log.txt`:
```
git log --oneline -15
2ffc48b docs: uppdatera CLAUDE.md och STATUS.md
0f706ec docs: uppdatera CLAUDE.md och STATUS.md
98059ef 514: tester efter 512c (SQL-alias p., has_dop parametrisering)
119c25d 512c: skorstenslistan ofiltrerad, NVI-DoP via sk_produkt_id
ae371c3 docs: uppdatera CLAUDE.md och STATUS.md
3780a49 510: ratta textkrockar pa fasadritningens blad 2 (rubrik vs cc, Allmant som klipps)
```

Serverstatus lokalt:
```
stoppad
```

`granska.py --session 515 --bas 0faf51d`:
```
SKREV /Users/max/StartKlart/output/granskning/515.md
```

Nyckelord: granska.

---

## HEAD

- HEAD lokalt: `2ffc48b`
- origin/main: `2ffc48b`
- VPS (ur `ssh … git pull`): `Updating 0f706ec..2ffc48b` → `2ffc48b`

---

## Förslag

- `scripts/kontrollera_integritet.py` rapporterar 3 FEL som inte rör 515:
  (a) 5 PERMETER SMOOTH AIR-kandidater som enligt skriptet bör bli verifierade (`kor omvardera_status.py`),
  (b) 2 NVI 3000 T450-rader där DoP-numrets format inte parsas (`DOPSE-T450-CPR-265403`),
  (c) 7 Schiedel PERMETER 25-rader med `009-DOP-2018-06-04` (parser=None).
  Dessa är befintliga från 507/509b-piloten — föreslår egen session som (i) kör `omvardera_status.py` för SMOOTH AIR-kandidaterna och (ii) utökar DoP-nummerparsern med `DOPSE-<modell>-CPR-<nn>` och `nnn-DOP-YYYY-MM-DD`-formaten. Ingen regression från 515.
- Fas A:s `tests/test_steg3_355.py::test_drag_mot_vagg_stannar_innanfor_innerlinjen` har fallit tidigare med Playwright `nan`-koordinater (`_eldHornpunkter` returnerar nan), nu grönt vid omkörning. Mönstret matchar 362-undantagsregeln (Playwright-rendering flakig i xdist-paralell). Föreslår att lägga till 355 i undantagslistan i STOPP-regel 4 eller köra 355 seriellt i fas A.
- Pilotklartens 0115/0117/0162 har annan filordning i zip än pilot-paketets 0160/0188 (Danderyd: 1_Planritning... 5_Situationsplan; Österåker: 1_Planritning… 4_Situationsplan; Vallentuna: 1_Fasadritning… 3_Situationsplan). Detta följer kommunens bilagekrav men är värt en kort anteckning i `docs/ref/kommuner_byggr.md` eftersom testande ofta antar den numrering 0160 har.
