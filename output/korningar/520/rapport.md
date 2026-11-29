# Avslutsrapport session 520 — Deploy av 516 + 518 + 519

Max B-519 Godkänns 2026-11-13 (DEPLOY_GODKAND, dagtid). Loggkrav: ja, Nyckelordskrav: ja, Granskningskrav: ja.

## ACR — förkontroll — OK med AVVIKELSE

Spec `output/spec/520_deploy_519.md` 4149 B (matchar).

Kön: 516/518/519 KLAR; 517 kartläggning utan commit (godtas). Beslutsloggen har '516 granskad', '518 granskad' och '519 granskad' med tid + Claude.

```
$ bash scripts/k.sh ls output/ko/516 output/ko/518 output/ko/519
output/ko/516:
KLAR
KOR
PAGAR
fortsatt.md
prompt.md
settings.json

output/ko/518:
DEPLOY_GODKAND.anvand
KLAR
...

output/ko/519:
KLAR
...
```

```
$ bash scripts/k.sh git log --oneline 2ffc48b..HEAD
2e6833e 519: cacheversion ?v=20261109b -> ?v=20261113a (iPhone hamtar nya eldstad.js)
5273a9c docs: uppdatera CLAUDE.md och STATUS.md
7ebb169 518: NVI 3000-namn (skript + tester) — 'NVI 3000 T450' -> 'NVI 3000', 'NVI 3000 T450 Combi' -> 'NVI 3000 Combi'
c51d8c9 516: hookarna stabila efter cd (absolut sokvag + rot ur __file__)
```

Alla commits tillhör 516/518/519 eller docs.

```
$ bash scripts/k.sh git diff --stat 2ffc48b..HEAD -- startklart/ static/ data/ scripts/hooks/ migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore
 scripts/hooks/sparra_kommando.py | 29 ++++++++++++++++++++++++++++-
 static/index.html                | 24 ++++++++++++------------
 2 files changed, 40 insertions(+), 13 deletions(-)
```

Bara static/index.html och scripts/hooks/sparra_kommando.py. Diff av static/index.html: bara 12 `?v=20261109b` -> `?v=20261113a` (1 CSS + 11 JS), inga andra rader.

Svit `bash scripts/svit.sh 520`:

```
FAS A RESULTAT: passed=3762 failed=1 errors=0 skipped=9
FAS B1 RESULTAT: passed=32 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=34 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=3796 failed=1 errors=0 skipped=9
```

Förväntat passed >= 3763, fick 3796 (> 3763). Skipped 9 ≤ 10. Errors 0.

Fallen: `tests/test_fasad_forhandsvisning_463.py::test_bild_laddas_inom_5s_och_nockhojd_har_siffra` (Playwright `Page.wait_for_function: Timeout 5000ms exceeded`).

**AVVIKELSE (STOPP-regel 4):** 1 failed i fas A. Omkörning utan KUNDFLODE enligt stopp-regel 4:

```
$ python3 -m pytest tests/test_fasad_forhandsvisning_463.py -q -rs
4 passed in 52.72s
```

Grön. ACS får börja.

`test_cacheversion_519` och `test_hook_rot_516`:

```
$ python3 -m pytest tests/test_cacheversion_519.py tests/test_hook_rot_516.py -q
18 passed in 1.93s
```

SKIPPED-rader (9 st): `[4] test_pdf_layout_370.py:255 ingen innervagg`, `[1] test_kundguide_r5.py:115 qrcode-paketet`, `[1] test_rivning_karta_238.py:240 flygbildslaget`, `[1] test_rivning_karta_238.py:256 flygbildslaget`, `[1] test_rivning_karttext_260.py:35 KARTBAKGRUND`, `[1] test_rivning_pilot_laddning_257.py:112 laddning_syns_och_doljs`.

Nyckelord: passed.

## ACS — deploy — OK

ACS-1 serverns HEAD före:

```
$ ssh root@... 'cd /opt/startklart && git rev-parse --short HEAD'
2ffc48b
```

Förväntat 2ffc48b, fick 2ffc48b.

ACS-2/3/4 loggräknare (exit 1 = grep -c 0 träffar, tolkas som 0):

```
$ docker compose logs web | grep -c "discarding closed connection"
0
$ docker compose logs web | grep -c "DB-fel pa forsta forsok"
0
$ docker compose logs web | grep -c -E "/api/generate/eldstad.* 503"
0
```

ACS-5 disk:

```
$ df -h /
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   26G  9.8G  73% /
```

9.8 GB avail > 2 GB.

ACS-6 tagg: `docker tag startklart-web:latest startklart-web:fore520` utan utdata (OK).

ACS-7 pull+build+HEAD:

```
$ ssh root@... 'cd /opt/startklart && git pull && time docker compose up -d --build && git rev-parse --short HEAD'
2ffc48b..2e6833e  main -> origin/main (19 filer, fast-forward)
... bygget: #11 exporting layers 3.4s done, exporting manifest OK
 web  Built
 Container startklart-web-1  Recreated / Starting / Started
2e6833e
real	0m8.047s
```

HEAD efter = 2e6833e (= lokal).

Direkt efter deploy /health:

```
$ curl -s https://startklart.ai/health
{"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}
```

200 inom 0 s.

ACS-8/9/10/11:

```
$ docker compose exec -T web python3 --version
Python 3.12.16
$ docker compose exec -T web ls data/regler docs/regler static/img
data/regler: _sparrar  kontrollplan_eldstad.json  pbf_6_1_anmalan_eldstad.json  pbf_6_1_anmalan_rivning.json  pbl_9_34_grans.json  rivningsregler.json  skorsten_genomforing.json  skorstenshojd_nvi3000.json
docs/regler: kallor  kontrollplan_akersberga_foto_2026-11-05.jpg  kontrollplan_eldstad_akersberga.md  nvi3000_skorstenshojd_foto_2026-11-05.jpg  skorsten_genomforing.md  skorstenshojd_nvi3000.md
static/img: skorstenshojd_branschstandard.svg  takform
$ docker compose exec -T web python3 scripts/migrate.py --dry-run
Inga okorda migrationer.
$ docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"
0
```

Nyckelord: migrations.

## ACT — kontroll efter deploy — OK

Allt under `output/e2e_prod_520/kor.py` (mall `output/e2e_prod_508b/kor.py` utökad med (e)/(f)/(g)/(h)). Rå utdata:

```
login ok
=== (a) preview ===
preview avstand_cc_nock_m = 3.66
preview PNG: w=2480 h=3506
(a1) OK: preview PNG hojd > bredd
=== varmup generate ===
varmup: status=200 tid=3.93s
=== generate (a) + /health-polling ===
generate: status=200 tid=3.89s
7 /health-svar; min=0.135s max=0.391s
(c) OK: alla /health < 1,5 s
=== hamta zip + extrahera PDF ===
zip-medlemmar: ['1_Situationsplan.pdf', '2_Planritning.pdf', '3_Fasadritning.pdf', '4_Prestandadeklaration_eldstad.pdf', '5_Prestandadeklaration_skorsten.pdf', '6_Kontrollplan.pdf', 'kundguide.pdf']
sida 1: 420.00 x 297.00 mm
sida 2: 420.00 x 297.00 mm
(a2) OK: 2 sidor, bada A3 liggande
(a3) OK: FASADRITNING
(a4) OK: F-01 pa sida 1, F-02 pa sida 2
(a5) OK: Lahall 12:9 och Taby kommun i namnrutan (bada bladen)
PDF cc = 3.66; PREVIEW cc = 3.66
diff = 0.0000 m
(a6) OK: cc PDF == preview inom 0,01 m
(a7) OK: Planskiss 1:200
(a8) OK: Skorstenen under nock
(a9) OK: "Not 1" utan kolon (ratt format enligt 520)
=== (b) kontrollplan ===
(b) OK
=== (d) Leaflet lokal ===
(d1) OK: startsidan refererar lokal leaflet.js, inget unpkg
(d2) OK: alla filer 200 och sha256 matchar SHA256SUMS
=== (e) sida 2 bbox-kontroller ===
FASAD MOT: "FASAD MOT SÖDER (B)" bbox=(340.76, 76.83, 464.31, 90.15)
bbox-konflikter mot FASAD MOT: 0
(e1) OK: FASAD MOT overlappar inga andra textrader
anmark_lagsta_y1=661.86 pt, namnrute_y0=727.10 pt, marginal=23.02 mm
(e2) OK: ANMARKNINGAR-marginal 23.02 mm (>= 3 mm)
(e3) OK: "taklutning angivna av sokanden" pa sida 2
=== (f) skorstenslistan ===
varumarken: ['NVI', 'Premodul', 'Schiedel']
modeller: ['NVI 3000', 'NVI 3000 Combi']
(f) OK: exakt NVI 3000 + NVI 3000 Combi, has_dop true, inga kandidater
NVI 3000 produkt_id = 5d2268ef-2d06-467a-b86d-269decc8b6a1 (forvantat 5d2268ef-2d06-467a-b86d-269decc8b6a1)
=== (g) generate med sk_produkt_id ===
Neon: storage_key=dop/106d66392c643429812942303a657ddc44d2d9d958f2fd7071a9e60695de43a6.pdf sha256=106d66392c643429812942303a657ddc44d2d9d958f2fd7071a9e60695de43a6
generate (g): status=200 tid=4.91s
zip-medlemmar (g): ['1_Situationsplan.pdf', '2_Planritning.pdf', '3_Fasadritning.pdf', '4_Prestandadeklaration_eldstad.pdf', '5_Prestandadeklaration_skorsten.pdf', '6_Kontrollplan.pdf', 'kundguide.pdf']
zip DoP skorsten: namn=5_Prestandadeklaration_skorsten.pdf sha256=106d66392c643429812942303a657ddc44d2d9d958f2fd7071a9e60695de43a6
(g1) OK: sha256 == Neon-dokumentet
(g2) OK: kundguide namner skorsten-DoP
=== (h) cache-version ===
alla ?v=: ['20261113a' x 12]
(h1) OK: alla ?v= ar 20261113a
(h2) OK: _skToggleDop(!mod.has_dop) i eldstad.js?v=20261113a
=== ALLT OK ===
```

Rendering 120 dpi (`3_Fasadritning_sida1.png`, `3_Fasadritning_sida2.png`), Claude läst båda sidorna:
- Sida 1 (F-01, Fasad A långsida): rubrik `FASAD MOT ÖSTER (A)` + Långsida · Skala 1:50, byggnad med skorsten, nivåmått +4.92/+2.70/±0.00, breddmått 12.4 m, ANMÄRKNINGAR (Skorsten/Not 1/Allmänt), nyckelplan N+A högerut, namnruta nederst: StartKlart/Lahäll 12:9/Täby kommun/Fasad A (långsida), nyckelplan/1:50 (A3)/2026-11-13/F-01/1 av 2/För anmälan. Inga linjer genom text, allt inom ramen.
- Sida 2 (F-02, Fasad B gavel): rubrik `FASAD MOT SÖDER (B)` + Gavel · Skala 1:50, gavel med 27° taklutning, skorsten med mått `Avstånd cc skorsten–nock 3.66 m` högt, `Skorsten över taktäckning 1.20 m`, `Skorstenens topp 4.38 m`, `Skorsten under nock 0.54 m (se not 1)`, breddmått 8.7 m, ANMÄRKNINGAR (Skorsten/Not 1/Allmänt med `taklutning angivna av sökanden`), nyckelplan högerut, namnruta nederst: F-02/2 av 2/Fasad B (gavel), planskiss. Inga linjer genom text, ANMÄRKNINGAR slutar 23.02 mm över namnrutan.

Nyckelord: e2e_prod_520.

## ACU — dokumenten — OK

STATUS.md uppdaterad: session 520 överst (med ACR/ACS/ACT/ACU/ACV-punkter och Produktion-rad `2e6833e`), 516 flyttad överst i `docs/status_arkiv.md`, "Senast uppdaterad: 2026-11-13 (session 520)". Nästa punkt 1 uppdaterad: commit `2e6833e` sedan session 520 (tidigare `0f706ec` sedan session 515).

CLAUDE.md: raden `Produktion kör commit 0f706ec sedan 2026-11-13 (session 515)` -> `2e6833e sedan 2026-11-13 (session 520)`. Ingen annan ändring.

Storlek: STATUS.md 18125 B (< 20000), CLAUDE.md 8607 B (< 30000), docs/status_arkiv.md 1433586 B.

```
$ bash scripts/k.sh git add CLAUDE.md STATUS.md docs/status_arkiv.md && bash scripts/k.sh git commit -m "docs: uppdatera CLAUDE.md och STATUS.md"
[main f506004] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 21 insertions(+), 11 deletions(-)

$ bash scripts/k.sh git push origin main
   2e6833e..f506004  main -> main

$ bash scripts/k.sh ssh root@... 'cd /opt/startklart && git pull'
From https://github.com/MaxWallin/StartKlart
   2e6833e..f506004  main       -> origin/main
Updating 2e6833e..f506004
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 22 ++++++++++++----------
 docs/status_arkiv.md |  8 ++++++++
 3 files changed, 21 insertions(+), 11 deletions(-)
```

Nyckelord: COMMITS.

## ACV — avslut — OK

```
$ python3 scripts/pilotklart.py
Totalt: 5/5 PASS

$ python3 scripts/sok_personnummer.py
Inga personnummer hittade.

$ python3 scripts/kontrollera_integritet.py
RESULTAT: 3 FEL
```

3 FEL i integritetskontrollen är samma som efter 518 (inga NYA FEL av 520): 6 PERMETER SMOOTH AIR-kandidater som bör omvärderas, 2 NVI 3000 DOPSE-T450-CPR-265403-rader med parserns nummer skiljer, 7 Schiedel PERMETER 25-rader utan giltigt format.

```
$ python3 scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs

$ bash scripts/server.sh status
stoppad

$ python3 scripts/granska.py --session 520 --bas 2ffc48b
SKREV /Users/max/StartKlart/output/granskning/520.md

$ python3 scripts/granska_kort.py --session 520
SKREV /Users/max/StartKlart/output/granskning/520_kort.md
```

Granska_kort: 9 fallna kommandon, varav 8 från tidigare sessioner (517/518) och 1 från 520 (första e2e-körningen `output/e2e_prod_520/kor.py` som föll på kolumn `bytes` i Neon-SELECT; rättad genom att ta bort `bytes`, därefter grön). Inga SVIT-rader, inga teständringar, inga borttagna/skippade.

Nyckelord: granska.

## Förslag

1. **Skipped-raderna sedan länge (6 st, 9 fall)** är inte lokala regressioner utan KARTBAKGRUND-styrda eller miljöberoende (`ingen innervagg` i 370, qrcode-paketet i r5). Går att städa i en separat session om Max vill ha noll skipped.
2. **`test_fasad_forhandsvisning_463::test_bild_laddas_inom_5s_och_nockhojd_har_siffra`** föll i fas A (5000 ms timeout för `window.onload` på bilden) men grön på omkörning utan KUNDFLODE. Playwright-test; kan läggas till i listan över kända instabila (tillsammans med 362/355) om det faller igen.

## HEAD

- HEAD lokalt: `f506004318d26303a739c001ae27611cacd7afd4`
- origin/main: `f506004318d26303a739c001ae27611cacd7afd4`
- VPS (utdata från ACU-kommandot `git pull`): `2e6833e..f506004  main -> origin/main; Updating 2e6833e..f506004; Fast-forward`
