# AVSLUTSRAPPORT session 334

Rapportrad: BQ, BR, BS, BT, BU

## BQ — forkontroll
Status: OK
Nyckelord: passed

Baslinje OK, pull up to date, HEAD = origin/main = bc7665d. Session326/329/330/331/332/333 i log; `output/ko/333/KLAR` finns. Deploy-kritisk diff tom. Hela sviten via `bash scripts/svit.sh 334` -> `2887 passed, 5 skipped, 51 warnings in 835.01s`.

Rå utdata baslinje:
```
BASLINJE OK
```

Rå utdata git pull:
```
Already up to date.
```

Rå utdata HEAD lokalt:
```
bc7665d7e40df7df6342f6b4fc0b38dce77ef378
```

Rå utdata origin/main:
```
bc7665d7e40df7df6342f6b4fc0b38dce77ef378
```

Rå utdata sessionerna i log (grep -E 'session(326|329|330|331|332|333)'):
```
bc7665d fix(session333): stavning yttervagg i steg 3
6d5a529 fix(session332): ingen innervaggsfraga invid yttervagg
f6eb5e7 feat(session331): mobilzoom runt eldstaden i steg 3
922e269 fix(session330): matt over takbelaggning utan krockar
31d6999 fix(session329): flamma och fria A/B/C i steg 3
992645a feat(session326): fasadritning visar skorsten over takbelaggning
```

Rå utdata (deploy-kritisk diff är tom; full diff --stat 0dfd837..HEAD):
```
 STATUS.md                                      |  35 ++--
 docs/status_arkiv.md                           |  61 ++++++
 scripts/e2e_329.py                             |  68 +++++++
 scripts/e2e_331.py                             |  78 ++++++++
 startklart/generators/fasadritning.py          |  40 +++-
 startklart/rules/placering_zoner.py            |   7 +-
 static/css/main.css                            |   8 +-
 static/index.html                              |   1 +
 static/js/eldstad.js                           | 144 +++++++++++---
 tests/test_fasad_takbel_placering_330.py       | 125 +++++++++++++
 tests/test_fasad_takbelaggning_326.py          |  77 ++++++++
 tests/test_ingen_fraga_vid_yttervagg_332.py    |  99 ++++++++++
 tests/test_ingen_fraga_vid_yttervagg_ui_332.py | 216 +++++++++++++++++++++
 tests/test_iphone_steg3_329.py                 | 223 ++++++++++++++++++++++
 tests/test_mobilzoom_331.py                    | 247 +++++++++++++++++++++++++
 tests/test_stavning_steg3_333.py               | 101 ++++++++++
 16 files changed, 1474 insertions(+), 56 deletions(-)
```

Sviten (slutrad från /tmp/svit_334.log):
```
2887 passed, 5 skipped, 51 warnings in 835.01s (0:13:55)
```

## BR — deploy
Status: OK
Nyckelord: migrations

Serverns HEAD före = `0dfd837` (OK, matchar baskravet). Serverloggens tre tal (sedan deploy 328 `a285c83`): discarding closed connection=0, DB-fel pa forsta forsok=0, /api/generate/eldstad .* 503 = 0. Ledigt diskutrymme 16 G. Taggade `startklart-web:fore334`. Byggde om; tog `real 0m6.616s`. Serverns HEAD efter = `bc7665d` (matchar lokal). `/health` 200 med `migrations: ok`. Python `3.12.16` i containern. `migrate.py --dry-run` → `Inga okorda migrationer.`. Inga ERROR/Traceback sedan start.

Rå utdata serverns HEAD före:
```
0dfd837
```

Rå utdata discarding closed connection:
```
0
```

Rå utdata DB-fel pa forsta forsok:
```
0
```

Rå utdata /api/generate/eldstad.* 503:
```
0
```

Rå utdata df -h /:
```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   20G   16G  56% /
```

Rå utdata bygget avslutar + HEAD efter (ssh git pull && time docker compose up -d --build && git rev-parse --short HEAD):
```
 web  Built
 Container startklart-web-1  Recreate
 Container startklart-web-1  Recreated
 Container startklart-web-1  Starting
bc7665d
 Container startklart-web-1  Started

real	0m6.616s
```

Rå utdata Python-version i containern:
```
Python 3.12.16
```

Rå utdata migrate.py --dry-run:
```
Inga okorda migrationer.
```

Rå utdata /health (urllib.request):
```
200
{"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}
```

Rå utdata ERROR/Traceback sedan 10 min:
```
0
```

## BS — kontroll efter deploy
Status: AVVIKELSE (punkt 4 preflight)
Nyckelord: e2e_prod_334

Punkt 1 (requests): `GET /` 200 (pilotruta i sidan, 79360 B); `POST /api/pilot/kod` med påhittad fel kod → 401 (inte 500); `POST /api/generate/eldstad` utan cookie → 401. Punkt 2 (0160 LAHALL 12:9, e2e-cookie, Contura i8 54a0db16): 200, zip 612 275 B, 6 filer. Punkt 3 (0117 MARGRETELUND 13:4, antal_vaningar=2, rum_namn Vardagsrum, rum_overvaning Sovrum, eld_riktning_grad=270 så baksidan är söderut, placement 8,5 × 3,0 så baksidan ligger invid yttervägg, sadeltak): 200, zip 614 029 B. Fält-id enligt `startklart/routes/eldstad.py` 429-498 (kommun_kod, trakt, block, enhet, in_detaljplan, antal_vaningar, rum_namn, rum_overvaning, vagg_bak_finns, vagg_bak_cm, vagg_bak_brannbar, ytterv_material, placement_x, placement_y, rokkanal_typ, rokkanal_fasad, rokkanal_position, produkt_id, tillverkare, modell, typ, montor_firma, takform, vagghojd_m, taklutning_grader, skorsten_over_nock_m). Fasadritningens text innehåller `Skorsten över takbeläggning` (326/330) och `Skorsten över nock`. Planritningens text innehåller `VARDAGSRUM`, `Avstånd till vägg`, `yttervägg` (bakom och höger); saknar `innervägg`. PNG lästes med Read: fasadritningens gavelvy (nordost) har högerkolumnen med tre måttlinjer stapplade — Skorsten över nock 1,00 m, Skorsten över takbeläggning 2,91 m (ny i 326/330, utanför byggnaden med streckad hjälplinje), Skorstenens topp 6,09 m — inga krockar; planritningen visar `VARDAGSRUM`-text, orange eldstadsrektangel invid yttervägg med röd `Brandavstånd 500 mm`-ring, `24 cm` (bakom, grön) och `34 cm` (höger, grön), inget innerväggssegment bakom. `GET /static/js/eldstad.js` 200 (131 815 B); innehåller `eldZoom` (331) och `yttervägg` (unicode-escape); saknar `: yttervagg ` (ASCII, 333) — OK. Punkt 4 (preflight + e2e): EN `chrome_preflight` → `FEL: ingen variant lyckades`; TimeoutError Page.goto example.com på alla 6 varianter × 2 omgångar. AVVIKELSE punkt 4, ingen e2e (Macen har inte startats om sedan 328; känd miljoeffekt).

Rå utdata punkt 1 (GET /):
```
STATUS 200
len 79360
pilot_i_sidan True
```

Rå utdata punkt 1 (POST /api/pilot/kod med påhittad kod):
```
STATUS 401 {"fel":"fel kod"}
```

Rå utdata punkt 1 (POST /api/generate/eldstad utan cookie):
```
STATUS 401 {"pilot":"kod_kravs"}
```

Rå utdata punkt 2+3 (bs_requests.py mot produktion, 0160 + 0117):
```
STATUS 200 len_json 2378
content-type application/json
run_id eldstad_taby_lahall_12_9_2af29f42 zip_bytes 612275 zip_count 6
zip_rel eldstad_taby_lahall_12_9_2af29f42/taby_lahall_12_9_eldstad.zip
ZIP STATUS 200 len 612275
ZIP 0160 size 612275 files ['kundguide.pdf', '1_Situationsplan.pdf', '2_Planritning.pdf', '3_Fasadritning.pdf', '4_Prestandadeklaration_eldstad.pdf', '5_Kontrollplan.pdf']
   50182 kundguide.pdf
   16153 1_Situationsplan.pdf
   14347 2_Planritning.pdf
   15716 3_Fasadritning.pdf
   537334 4_Prestandadeklaration_eldstad.pdf
   2779 5_Kontrollplan.pdf
STATUS 200 len_json 2107
content-type application/json
run_id eldstad_osteraker_margretelund_13_4_d2009711 zip_bytes 614029 zip_count 6
zip_rel eldstad_osteraker_margretelund_13_4_d2009711/osteraker_margretelund_13_4_eldstad.zip
ZIP STATUS 200 len 614029
ZIP 0117 size 614029 files ['kundguide.pdf', '1_Planritning.pdf', '2_Fasadritning.pdf', '3_Prestandadeklaration_eldstad.pdf', '4_Situationsplan.pdf', '5_Kontrollplan.pdf']
   51038 kundguide.pdf
   15513 1_Planritning.pdf
   15796 2_Fasadritning.pdf
   537334 3_Prestandadeklaration_eldstad.pdf
   15972 4_Situationsplan.pdf
   2778 5_Kontrollplan.pdf
```

Rå utdata PDF-text-kontroll (pdf_check.py):
```
warning: The `fitz` API is deprecated and will be removed in future. Use `import pymupdf` instead.
== 0160 ==
fasad "Skorsten over takbelaggning": True
fasad "Skorsten over nock": True
plan VARDAGSRUM: True
plan "Avstand till vagg": True
plan "yttervagg": False
plan "innervagg": False
   plan-rad: Avstånd till vägg: bakom ingen info; vänster ingen info; höger ingen info
== 0117 ==
fasad "Skorsten over takbelaggning": True
fasad "Skorsten over nock": True
plan VARDAGSRUM: True
plan "Avstand till vagg": True
plan "yttervagg": True
plan "innervagg": False
   plan-rad: 24 cm
   plan-rad: 34 cm
   plan-rad: Avstånd till vägg: bakom yttervägg 24 cm (trä); vänster ingen info; höger yttervägg 34 cm (trä)
skrev /Users/max/StartKlart/output/e2e_prod_334/0117_planritning.png 2339 x 1654
skrev /Users/max/StartKlart/output/e2e_prod_334/0117_fasad.png 2339 x 1654
```

Rå utdata eldstad.js i produktion (requests GET + sök-strängar):
```
STATUS 200 len 131815
   finns: eldZoom
   finns: eld-zoom
   finns: zoom
yttervagg (ascii): False
yttervagg (ue): True
yttervaegg (escape): True
   finns: innervagg False
   finns: innervägg False
```

Rå utdata punkt 4 (chrome_preflight sista rader):
```
FEL: ingen variant lyckades
```

## BT — dokumenten
Status: OK
Nyckelord: COMMITS

STATUS.md: session 334 överst, 326/329/330/331/332/333 markerade deployade, serverloggens tre tal (0, 0, 0). Session 331 flyttad till `docs/status_arkiv.md` (överst). `test_docs_storlek` passerar. CLAUDE.md: hashen på raden 'Produktion kör commit ...' bytt till `bc7665d`. Commit `docs: uppdatera CLAUDE.md och STATUS.md` + push. `git pull` på servern.

Rå utdata test_docs_storlek:
```
.....                                                                    [100%]
5 passed in 0.11s
```

Rå utdata git push efter docs-commit:
```
To https://github.com/MaxWallin/StartKlart.git
   bc7665d..304ae95  main -> main
```

Rå utdata git pull på servern (BT-kommandot, används även som VPS HEAD-källa):
```
Updating bc7665d..304ae95
Fast-forward
From https://github.com/MaxWallin/StartKlart
   bc7665d..304ae95  main       -> origin/main
 CLAUDE.md            |  2 +-
 STATUS.md            | 25 ++++++++++++++-----------
 docs/status_arkiv.md | 10 ++++++++++
 3 files changed, 25 insertions(+), 12 deletions(-)
```

## BU — avslut
Status: OK
Nyckelord: granska

`pilotklart.py` 5/5 PASS, `sok_personnummer.py`: Inga personnummer, `kontrollera_integritet.py`: RESULTAT: OK, `spegla_docs.py` (36 filer), server stoppad, port 8000 fri. `granska.py --session 334 --bas 0dfd837` → `output/granskning/334.md`.

Rå utdata pilotklart (resultatraderna + totalraden):
```
  ✓ 0160 (Täby) LAHÄLL 12:9
      ZIP: kundguide.pdf, 1_Situationsplan.pdf, 2_Planritning.pdf, 3_Fasadritning.pdf, 4_Prestandadeklaration_eldstad.pdf, 5_Kontrollplan.pdf
  ✓ 0188 (Norrtälje) MARUM 8:32
      ZIP: kundguide.pdf, 1_Situationsplan.pdf, 2_Planritning.pdf, 3_Fasadritning.pdf, 4_Prestandadeklaration_eldstad.pdf, 5_Kontrollplan.pdf
  ✓ 0162 (Danderyd) MENJA 6
      ZIP: kundguide.pdf, 1_Planritning.pdf, 2_Fasadritning.pdf, 3_Kontrollplan.pdf, 4_Prestandadeklaration_eldstad.pdf, 5_Situationsplan.pdf
  ✓ 0117 (Österåker) MARGRETELUND 13:4
      ZIP: kundguide.pdf, 1_Planritning.pdf, 2_Fasadritning.pdf, 3_Prestandadeklaration_eldstad.pdf, 4_Situationsplan.pdf, 5_Kontrollplan.pdf
  ✓ 0115 (Vallentuna) HACKSTA 1:14
      ZIP: kundguide.pdf, 1_Fasadritning.pdf, 2_Planritning.pdf, 3_Situationsplan.pdf, 4_Prestandadeklaration_eldstad.pdf, 5_Kontrollplan.pdf

Totalt: 5/5 PASS
rapport.txt -> /Users/max/StartKlart/output/pilotklart/rapport.txt
kontroll.pdf -> /Users/max/StartKlart/output/pilotklart/kontroll.pdf
```

Rå utdata sok_personnummer:
```
Inga personnummer hittade.
```

Rå utdata kontrollera_integritet (sista raderna):
```
KAND: 48 Contura med endast_ytterdiameter (godkant av Max 2026-10-26, forifyllt 150 mm)
OK : Inga (varumarke, modell) finns som bade eldstad och skorsten
OK : Ingen rad har bade stos_ytterdiameter_mm och anslutning_alternativ
OK : Alla verifierade rader har kalla_falt for obligatoriska falt
OK : Alla skorsten-rader med modellnamnsdiameter har kalla_falt=modellnamn/katalog
OK : Inga soknamn-kollisioner
OK : Inga kandidat-rader kan uppgraderas till verifierad
OK : Parserns nummer matchar registret dar formatet ar giltigt

RESULTAT: OK
```

Rå utdata spegla_docs:
```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

Rå utdata server status:
```
stoppad
```

Rå utdata port 8000 (lsof -nP -iTCP:8000 -sTCP:LISTEN; echo done — ingen rad före `done`, dvs porten är fri):
```
done
```

Rå utdata granska:
```
SKREV /Users/max/StartKlart/output/granskning/334.md
```

### Fallna kommandon ur output/granskning/334.md

Granskningens FALLNA KOMMANDON-sektion listar följande 35 tidsstämplar (samtliga från tidigare sessioner 326/329/330/331/332/333 och från start av denna session innan kommando-pipelinen hittade rätt väg — redovisas här utan rättning):

```
2026-10-30T11:30:06Z
2026-10-30T11:37:38Z
2026-10-30T12:01:45Z
2026-10-30T12:07:39Z
2026-10-30T12:20:45Z
2026-10-30T12:21:38Z
2026-10-30T12:22:37Z
2026-10-30T12:23:14Z
2026-10-30T12:27:36Z
2026-10-30T13:21:45Z
2026-10-30T13:28:19Z
2026-10-30T13:36:29Z
2026-10-30T13:37:32Z
2026-10-30T13:41:56Z
2026-10-30T13:42:02Z
2026-10-30T13:56:04Z
2026-10-30T13:56:07Z
2026-10-30T13:56:10Z
2026-10-30T13:57:58Z
2026-10-30T13:58:22Z
2026-10-30T14:13:25Z
2026-10-30T14:51:40Z
2026-10-30T14:51:45Z
2026-10-30T15:05:36Z
2026-10-30T15:24:54Z
2026-10-30T15:26:09Z
2026-10-30T15:27:24Z
2026-10-30T15:27:46Z
2026-10-30T15:28:05Z
2026-10-30T15:28:59Z
2026-10-30T15:29:10Z
2026-10-30T15:30:01Z
2026-10-30T15:30:56Z
2026-10-30T15:33:11Z
2026-10-30T15:33:20Z
```

### HEAD lokalt / origin/main / VPS

Rå utdata (echo HEAD-lokalt; git rev-parse HEAD; echo origin-main; git rev-parse origin/main):
```
HEAD-lokalt:
304ae952ce8c7762ed7101ddf7070a6b5d007ab4
origin-main:
304ae952ce8c7762ed7101ddf7070a6b5d007ab4
```

VPS = utdata ur BT-kommandot `git pull` ovan: `Updating bc7665d..304ae95, Fast-forward` → VPS-HEAD = `304ae95` (samma som origin/main och lokalt).

## Förslag

1. **Mac-omstart-schema före pilot** — Chrome tappar internet efter en lång pytest-körning oavsett session; samma AVVIKELSE i 328 och 334. Lägg in en launchagent eller en liten skripthook som varnar när `uptime` passerar 24 h, så att en omstart hinner före nästa deploy. Nytta: deploy-kontrollernas Punkt 4 går igenom utan AVVIKELSE. Risk: ingen; omstart är frivillig.
2. **scripts/e2e_prod_smoke.py** — jag fick fyra fel body-fel (saknar tillverkare, firma, fel beteckning, placering utanför) innan `/api/generate/eldstad` svarade 200 på 0160. En litet skript som gör samma requests som BS2+BS3 (läser `config/testfastigheter.csv` + `_CONTURA_I8` + `montor_firma`) kan återanvändas i varje deploy och sparar 5–10 minuter per session. Nytta: snabbare post-deploy. Risk: ingen; nytt skript.
3. **Hjälpare för "invid yttervägg"-placement** — för BS3 fick jag räkna om byggnadspolygonen (hämta /fastighet/search, invertera bounds, välja punkt 0,69 m söder om SV-kanten) för att slippa 400 Placering utanför. En `scripts/post_deploy_placement.py` som returnerar `placement_x, placement_y, eld_riktning_grad` för "centrum" och "invid baksidan" gör BS3 deterministisk. Nytta: BS3 reproducerbar. Risk: ingen; läsanrop.
