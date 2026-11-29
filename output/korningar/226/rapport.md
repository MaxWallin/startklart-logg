# AVSLUTSRAPPORT — Session 226

Deploy av 219 (dold stosledtext, text ur installationsanvisningen) och 223 (rivning: pilotkommuner, Nej förvalt, stavning) med 214-218 och 220, 225 till produktion; kontroll i fem kommuner.

## LR — förkontroll

Baslinje enligt CLAUDE.md.

```
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
```

```
On branch main
Your branch is up to date with 'origin/main'.

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	scripts/kontroll_rokror_213.py

nothing added to commit but untracked files present (use "git add" to track)
```

```
968007b data(session225): rokrorsdiameter for 24 Jotul (22x150, 2x125 F 602 ECO) inlast i registret
6e1a10c docs(session224): jamforelse rivningsflodet vs eldstadsflodet
c80c623 feat(session223): rivningsflodet - bara pilotkommuner, forvalt Nej, stavning
df6e321 merge: natt/2026-10-20 (session 216) in i main
e9f6061 feat(session219): dolj stosledtext vid forifyllning + text ur kalla
2d27475 data(session218): nobb.no-sok med Playwright blockerad av Cloudflare Turnstile (STOPP, inga nya dokument)
d9752b3 fix(session217): rattar kalla_rad for F 370-serien och lagger till variantkontroll
665c1dc docs: uppdatera CLAUDE.md och STATUS.md
```

HEAD lokalt `968007b` = `origin/main`. `output/ko/219/KLAR` finns. `output/ko/221/KLAR` saknas (AVVISAD) → F 602 ECO-skott (4) EJ KÖRD. `git log origin/main` innehåller `feat(session219`. `git diff --stat 868537c..HEAD -- migrations/ requirements.txt Dockerfile .dockerignore docker-compose.yml startklart/config.py`: tom (inga infra-ändringar). Diff frontend: `startklart/routes/rivning.py` (+2 rader pilot-check + import), `static/index.html` (checkbox checked + cache-buster v=20261020b x 9), `static/js/eldstad.js` (`eldRokrorForifyll(mm, kalla)` + anvisningstext).

Standardserver startad: `SERVER OK`. Hela sviten en process via Monitor (`bash scripts/k.sh python3 -m pytest tests/ -q`, 2227.09 s):

```
13 failed, 2375 passed, 1 skipped, 54 warnings in 2227.09s (0:37:07)
```

```
FAILED tests/test_fasad_steg2.py::test_platt_tak_doljer_lutning_och_nock - pl...
FAILED tests/test_frontend_m2_m3.py::test_m2_giltig_fasad_tar_bort_raden_och_lagger_i_doclist
FAILED tests/test_frontend_pilot_j4.py::test_pilot_synlig_1280_800 - playwrig...
FAILED tests/test_knapp_efter_utskick.py::test_andrad_kundinfo_aktiverar_knappen
FAILED tests/test_mejl_ui.py::test_ui_a_mejl_sec_dold_nar_aktiv_false - playw...
FAILED tests/test_mejl_ui.py::test_ui_d_forhandsvisa_utan_run_id_visar_fel - ...
FAILED tests/test_mejl_ui.py::test_ui_f_skicka_mockat_200_visar_kvitto - play...
FAILED tests/test_rokror_forifyllning_211.py::test_forifyllning_och_justera
FAILED tests/test_startsida_198.py::test_exakt_fem_blurrade_rutor_ingen_riva
FAILED tests/test_steg3_nara_yttervagg.py::test_nara_vagg_visar_ruta - playwr...
FAILED tests/test_steg3_nara_yttervagg.py::test_saknar_varden_ingen_ruta - pl...
FAILED tests/test_stosledtext_219.py::test_510_style_visar_anvisningstext_och_doljer_ledtext
FAILED tests/test_takform_mobil.py::test_mobil_tva_kolumner_och_bilden_ryms[375-812]
```

Omkörning enskilt — batch 1 (fasad_steg2, frontend_m2_m3, frontend_pilot_j4, knapp_efter_utskick):

```
tests/test_fasad_steg2.py::test_platt_tak_doljer_lutning_och_nock PASSED [ 25%]
tests/test_frontend_m2_m3.py::test_m2_giltig_fasad_tar_bort_raden_och_lagger_i_doclist PASSED [ 50%]
tests/test_frontend_pilot_j4.py::test_pilot_synlig_1280_800 PASSED       [ 75%]
tests/test_knapp_efter_utskick.py::test_andrad_kundinfo_aktiverar_knappen PASSED [100%]

======================== 4 passed in 209.54s (0:03:29) =========================
```

Batch 2 (mejl_ui_a/d/f + rokror_forifyllning):

```
FAILED tests/test_mejl_ui.py::test_ui_f_skicka_mockat_200_visar_kvitto - play...
============== 1 failed, 3 passed, 1 warning in 144.84s (0:02:24) ==============
```

Enskilt test_ui_f efter batch:

```
tests/test_mejl_ui.py::test_ui_f_skicka_mockat_200_visar_kvitto PASSED   [100%]

============================== 1 passed in 24.94s ==============================
```

Batch 3 (startsida_198, steg3_nara_yttervagg x2, stosledtext_219, takform_mobil):

```
FAILED tests/test_stosledtext_219.py::test_510_style_visar_anvisningstext_och_doljer_ledtext
=================== 1 failed, 4 passed in 176.73s (0:02:56) ====================
```

Enskilt test_stosledtext_219 efter batch:

```
tests/test_stosledtext_219.py::test_510_style_visar_anvisningstext_och_doljer_ledtext PASSED [100%]

============================== 1 passed in 34.17s ==============================
```

AVVIKELSE: 13 Playwright-flaky (TimeoutError 30000ms på Page.goto, samma mönster som 116/209/211-225). Alla 13 passerar enskilt. Nyckelord: passed. Status: OK.

## LS — deploy

Serverloggens tre tal före (sedan deploy 213):

```
0
```

```
0
```

```
0
```

Mejl.env-nycklar:

```
CF_EMAIL_TOKEN
MEJL_AKTIV
CF_ACCOUNT_ID
KUNDFLODE
```

Serverns HEAD före `868537c` (= förväntat). Git pull + build på servern:

```
warning: redirecting to https://github.com/MaxWallin/StartKlart.git/
Updating 868537c..968007b
Fast-forward
```

```
 Container startklart-web-1  Recreate
 Container startklart-web-1  Recreated
 Container startklart-web-1  Starting
968007b
 Container startklart-web-1  Started
```

migrate.py --dry-run:

```
Inga okorda migrationer.
```

GET /health inom 2 min:

```
200
{"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}
```

GET /api/mejl/status (kundflode true):

```
{"aktiv":false,"meddelande_mall":"Hej {fornamn},\n\nHär kommer underlaget till din anmälan om eldstad tillsammans med en steg-för-steg-guide. Du lämnar in anmälan själv i {kommunnamn} kommuns e-tjänst med BankID. Det tar ungefär 10–15 minuter.\n\nHör av dig om du undrar över något.\n{montor}, {firma}","kundflode":true}
```

ERROR eller Traceback i loggen sedan 10m:

```
0
```

Nyckelord: migrations. Status: OK.

## LT — kontroll i fem kommuner

FORE_E2E `POST /api/generate/eldstad` 0160 Contura 510 Style:

```
FORE_E2E status=200 ms=13434
```

Fem kommuner (`scripts/e2e_prod.py --rokkanal befintlig --takform sadeltak --vagghojd 2,7 --taklutning 27 --skorsten-over-nock 1,0`):

```
e2e_prod OK, run_id=eldstad_taby_lahall_12_9_1df867f4
```

```
e2e_prod OK, run_id=eldstad_norrtalje_marum_8_32_0c584482
```

```
e2e_prod OK, run_id=eldstad_vallentuna_hacksta_1_14_4b094360
```

```
e2e_prod OK, run_id=eldstad_osteraker_margretelund_13_4_33e32c6b
```

```
e2e_prod OK, run_id=eldstad_danderyd_menja_6_853798dc
```

EFTER_E2E:

```
EFTER_E2E status=200 ms=4488
```

Zip + forhandsvisning + guidtext per kommun:

```
=== 0160 ===
Archive:  output/e2e_prod_226/0160/paket.zip
  Length      Date    Time    Name
---------  ---------- -----   ----
    50906  10-20-2026 18:10   kundguide.pdf
  1076232  10-20-2026 18:10   1_Situationsplan.pdf
    11445  10-20-2026 18:10   2_Planritning.pdf
    14907  10-20-2026 18:10   3_Fasadritning.pdf
   537334  10-20-2026 18:10   4_Prestandadeklaration_eldstad.pdf
     2779  10-20-2026 18:10   5_Kontrollplan.pdf
---------                     -------
  1693603                     6 files
falt_steg4:
forhandsvisning: ok
fv_tid1_s: 10,8
fv_forsok: 1
=== 0188 ===
Archive:  output/e2e_prod_226/0188/paket.zip
  Length      Date    Time    Name
---------  ---------- -----   ----
    51469  10-20-2026 18:11   kundguide.pdf
  1327809  10-20-2026 18:11   1_Situationsplan.pdf
    11299  10-20-2026 18:11   2_Planritning.pdf
    14814  10-20-2026 18:11   3_Fasadritning.pdf
   537334  10-20-2026 18:11   4_Prestandadeklaration_eldstad.pdf
     2783  10-20-2026 18:11   5_Kontrollplan.pdf
---------                     -------
  1945508                     6 files
falt_steg4:
forhandsvisning: ok
fv_tid1_s: 15,0
fv_tid2_s: 15,0
fv_forsok: 2
=== 0115 ===
Archive:  output/e2e_prod_226/0115/paket.zip
  Length      Date    Time    Name
---------  ---------- -----   ----
    51362  10-20-2026 18:12   kundguide.pdf
    14979  10-20-2026 18:12   1_Fasadritning.pdf
    11117  10-20-2026 18:12   2_Planritning.pdf
  1253126  10-20-2026 18:12   3_Situationsplan.pdf
   537334  10-20-2026 18:12   4_Prestandadeklaration_eldstad.pdf
     2779  10-20-2026 18:12   5_Kontrollplan.pdf
---------                     -------
  1870697                     6 files
falt_steg4:
forhandsvisning: ok
fv_tid1_s: 7,6
fv_forsok: 1
=== 0117 ===
Archive:  output/e2e_prod_226/0117/paket.zip
  Length      Date    Time    Name
---------  ---------- -----   ----
    51728  10-20-2026 18:13   kundguide.pdf
    11266  10-20-2026 18:13   1_Planritning.pdf
    14983  10-20-2026 18:13   2_Fasadritning.pdf
   537334  10-20-2026 18:13   3_Prestandadeklaration_eldstad.pdf
  1353646  10-20-2026 18:13   4_Situationsplan.pdf
     2789  10-20-2026 18:13   5_Kontrollplan.pdf
---------                     -------
  1971746                     6 files
falt_steg4:
forhandsvisning: ok
fv_tid1_s: 12,8
fv_forsok: 1
=== 0162 ===
Archive:  output/e2e_prod_226/0162/paket.zip
  Length      Date    Time    Name
---------  ---------- -----   ----
    51520  10-20-2026 18:14   kundguide.pdf
    11297  10-20-2026 18:14   1_Planritning.pdf
    14825  10-20-2026 18:14   2_Fasadritning.pdf
     2775  10-20-2026 18:14   3_Kontrollplan.pdf
   537334  10-20-2026 18:14   4_Prestandadeklaration_eldstad.pdf
  1051758  10-20-2026 18:14   5_Situationsplan.pdf
---------                     -------
  1669509                     6 files
falt_steg4:
forhandsvisning: ok
fv_tid1_s: 4,5
```

Kundguide sidantal och guidtexter:

```
=== 0160 ===
eget BankID: 1
Fakturamottagare: 0
Medsökande: 0
Efter startbeskedet: 1
=== 0188 ===
eget BankID: 1
Fakturamottagare: 1
Medsökande: 1
Efter startbeskedet: 1
=== 0115 ===
eget BankID: 1
Fakturamottagare: 1
Medsökande: 1
Efter startbeskedet: 1
=== 0117 ===
eget BankID: 1
Fakturamottagare: 1
Medsökande: 1
Efter startbeskedet: 1
=== 0162 ===
eget BankID: 1
Fakturamottagare: 1
Medsökande: 1
Efter startbeskedet: 1
```

Kundguide 1 sida alla fem:

```
=== 0160 ===
sidor: 1
=== 0188 ===
sidor: 1
=== 0115 ===
sidor: 1
=== 0117 ===
sidor: 1
=== 0162 ===
sidor: 1
```

Fasadritningens kommunrad per kommun:

```
=== 0160 ===
Täby kommun
=== 0188 ===
Norrtälje kommun
=== 0115 ===
Vallentuna kommun
=== 0117 ===
Österåkers kommun
=== 0162 ===
Danderyds kommun
```

Mobil e2e_172 mot produktion:

```
vp375 nockhojd: 4,9 m, forhandsvisning: ok, sekunder: 2.3
vp390 nockhojd: 4,9 m, forhandsvisning: ok, sekunder: 2.2
vp375_2s nockhojd: - m, forhandsvisning: saknas, sekunder: 2.0
```

Cache-buster på produktion:

```
9
```

Extra skärmbilder (`scripts/extra_lt_226.py` → `output/e2e_prod_226/extra/`):

```
total 1960
drwxr-xr-x  8 max  staff     256 Oct 20 20:25 .
drwxr-xr-x  9 max  staff     288 Oct 20 20:16 ..
-rw-r--r--  1 max  staff  213700 Oct 20 20:25 kakelugn_steg2.png
-rw-r--r--  1 max  staff   43701 Oct 20 20:25 rivning_steg1.png
-rw-r--r--  1 max  staff  137431 Oct 20 20:25 rivning_steg3.png
-rw-r--r--  1 max  staff  197648 Oct 20 20:25 rokror_510.png
-rw-r--r--  1 max  staff  197595 Oct 20 20:25 rokror_f305.png
-rw-r--r--  1 max  staff  198292 Oct 20 20:25 rokror_i20.png
```

Rivnings-API dropdown (DOM-check):

```
ANTAL: 6
OPT: -- Välj kommun --
OPT: Danderyd
OPT: Norrtälje
OPT: Täby
OPT: Vallentuna
OPT: Österåker
```

(9) POST rivnings-API för kommun 0180 (utanför pilot):

```
422
{"detail":"StartKlart finns i piloten bara för Danderyd, Norrtälje, Täby, Vallentuna och Österåker."}
```

Beskrivningar (Read-öppnade skärmbilder):
- `rokror_510.png`: 510 Style vald, texten "Rökrörsdiameter 150 mm (enligt installationsanvisningen) Justera" syns under "RÖKRÖRSDIAMETER (MM) *"; ingen "Anvisningen anger Ø150 mm utvändigt ..."-ledtext (korrekt per session 219).
- `rokror_i20.png`: i20 vald, "Anvisningen anger Ø200 mm utvändigt ..."-ledtexten syns ovanför knapparna 100 / 150 / **200** / Annat (200 vald).
- `rokror_f305.png`: F 305 B vald, "Rökrörsdiameter 150 mm (enligt installationsanvisningen) Justera" syns.
- (4) EJ KÖRD — `output/ko/221/KLAR` saknas (221 AVVISAD, F 602 ECO ej inlast via den vägen).
- `kakelugn_steg2.png`: Allmoge 520 vald (EN 15250), KONSTRUKTIONSHANDLING-sektionen syns med "Välj fil" + "Ingen fil har valts".
- `rivning_steg1.png`: wizard 1 Fastighet aktiv; Kommun = Täby, Trakt = LAHÄLL, Block = 12, Enhet = 9; "Sök fastighet"-knapp med korrekt å/ä/ö.
- `rivning_steg3.png`: wizard 1-2 gröna, 3 Bedömning aktiv; "Inom detaljplan" checked; "SÄRSKILDA FÖRUTSÄTTNINGAR" med tre val, "Nej, inget särskilt gäller" (CHECKED, blå ram); "JURIDISK BEDÖMNING" visar "Rivningslov krävs — Inom detaljplan krävs rivningslov...".
- Mobil `mobil_375.png`: pilotrutan överst; Fasadritning-kort med 2x2 grid (Sadeltak, Pulpettak, Valmat tak, Platt tak); standardrader (Vägghöjd 2,7 m, Taklutning 27°, Nockhöjd 4,9 m, Skorsten 1,0 m) med Justera-länkar; Förhandsvisning-kort med Förstora-knapp och takbilden ryms helt (båda vyerna + planskiss).
- `0160/steg2.png`: 5-stegs stegmätare, Åtgärd Nyinstallation vald, Fastighet LAHÄLL 12:9 Täby, Fastighetstyp Villa/småhus, Antal våningar 1, Varumärke Contura, Modell i8 (7 kW, 77 %, 350 °C, EN 16510); "Rökrörsdiameter 150 mm (enligt installationsanvisningen) Justera"; Rökkanal Befintlig skorsten vald; Installatör Testfirma AB.
- `0162/sista_sidan.png`: 5 steg (alla gröna, Handlingar vald), "Anmälan krävs — 5 handlingar klara"; GENERERADE HANDLINGAR: Situationsplan, Planritning, Fasadritning, Prestandadeklaration eldstad (Contura i8 · EN 16510 · 2025-10-15), Kontrollplan, Kundguide; "Ladda ner allt (zip)"-länk, Sammanfattning + Tillbaka/Ny ansökan.
- `0160/fasadritning.png`: Fasad mot väster (långsida) (A) 12,4 m — skorsten mitt på nocken, 1,00 m över; Fasad mot söder (gavel) (B) 8,7 m sadeltak — skorsten rakt på nocktoppen, 1,00 m över; Planskiss 1:200 med fastighetens kontur, N-pil och A/B-pilar; Titelruta "Fasadritning / Täby kommun / Lahäll 12:9 / Skala 1:100 (A4) / 2026-10-20".

Alla fem kommuner godkända (pilotruta ✓, fasadritning i zip ✓, kundguide 1 sida ✓, fyra guide-texter ✓ eller 0160/Täby undantag 154, forhandsvisning: ok ✓, sista sidan listar handlingarna ✓). Nyckelord: e2e_prod_226. Status: OK.

## LU — montörsflödet stängt

GET / (med pilotrutan):

```
GET / 200
1
```

POST /api/mejl/forhandsvisa med giltig body:

```
POST /api/mejl/forhandsvisa (valid body) 404
{"detail":"Mejlsteget ar ej aktivt i kundflodet"}
```

POST /api/mejl/forhandsvisa utan data (422 godkänt):

```
POST /api/mejl/forhandsvisa (empty body) 422
{"detail":[{"type":"missing","loc":["body","run_id"],"msg":"Field required","input":{}},{"type":"missing","loc":["body","kommun_kod"],"msg":"Field required","input":{}},{"type":"missing","loc":["body"
```

Nyckelord: 404. Status: OK.

## LV — dokumenten

CLAUDE.md: raden `Produktion kör commit` uppdaterad till `968007b` sedan 2026-10-20 (session 226), omfattar session 120-225. Storlek `29992` byte (oförändrad). STATUS.md: session 226 överst, 225 & 224 kvar, 223 flyttad till `docs/status_arkiv.md` (märkt "deployad 2026-10-20 (session 226)"). Senast uppdaterad: 2026-10-20 (session 226). `test_docs_storlek.py` passerar (5/5).

```
[main 97ce99a] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 25 insertions(+), 14 deletions(-)
```

Push origin/main:

```
To https://github.com/MaxWallin/StartKlart.git
   968007b..97ce99a  main -> main
```

LV-kommandot (git pull på servern, ingen ombyggnad):

```
warning: redirecting to https://github.com/MaxWallin/StartKlart.git/
From https://github.com/MaxWallin/StartKlart
   968007b..97ce99a  main       -> origin/main
Updating 968007b..97ce99a
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 27 ++++++++++++++-------------
 docs/status_arkiv.md | 10 ++++++++++
 3 files changed, 25 insertions(+), 14 deletions(-)
```

Nyckelord: COMMITS. Status: OK.

## LW — avslut

pilotklart (5/5 PASS):

```
  ✓ 0162 (Danderyd) MENJA 6
      ZIP: kundguide.pdf, 1_Fasadritning.pdf, 2_Kontrollplan.pdf, 3_Prestandadeklaration_eldstad.pdf, 4_Situationsplan.pdf
  ✓ 0117 (Österåker) MARGRETELUND 13:4
      ZIP: kundguide.pdf, 1_Fasadritning.pdf, 2_Prestandadeklaration_eldstad.pdf, 3_Situationsplan.pdf, 4_Kontrollplan.pdf
  ✓ 0115 (Vallentuna) HACKSTA 1:14
      ZIP: kundguide.pdf, 1_Fasadritning.pdf, 2_Situationsplan.pdf, 3_Prestandadeklaration_eldstad.pdf, 4_Kontrollplan.pdf

Totalt: 5/5 PASS
rapport.txt -> /Users/max/StartKlart/output/pilotklart/rapport.txt
kontroll.pdf -> /Users/max/StartKlart/output/pilotklart/kontroll.pdf
```

sok_personnummer:

```
Inga personnummer hittade.
```

kontrollera_integritet (pre-existerande 1 FEL om rokror_diameter_mm med endast_ytterdiameter — ej relaterat till denna deploy):

```
FEL: 48 rader har rokror_diameter_mm med flagga endast_ytterdiameter: ['i40', 'Connect 596', 'Connect 556', 'i400', 'Connect 510']
OK : Inga (varumarke, modell) finns som bade eldstad och skorsten
OK : Ingen rad har bade stos_ytterdiameter_mm och anslutning_alternativ
OK : Alla verifierade rader har kalla_falt for obligatoriska falt
OK : Alla skorsten-rader med modellnamnsdiameter har kalla_falt=modellnamn/katalog
OK : Inga soknamn-kollisioner
OK : Inga kandidat-rader kan uppgraderas till verifierad
OK : Parserns nummer matchar registret dar formatet ar giltigt

RESULTAT: 1 FEL
```

spegla_docs:

```
Speglat 33 filer till /Users/max/StartKlart/output/docs
```

git_log (output/docs/git_log.txt):

```
git log --oneline -15
97ce99a docs: uppdatera CLAUDE.md och STATUS.md
968007b data(session225): rokrorsdiameter for 24 Jotul (22x150, 2x125 F 602 ECO) inlast i registret
6e1a10c docs(session224): jamforelse rivningsflodet vs eldstadsflodet
c80c623 feat(session223): rivningsflodet - bara pilotkommuner, forvalt Nej, stavning
df6e321 merge: natt/2026-10-20 (session 216) in i main
e9f6061 feat(session219): dolj stosledtext vid forifyllning + text ur kalla
2d27475 data(session218): nobb.no-sok med Playwright blockerad av Cloudflare Turnstile (STOPP, inga nya dokument)
d9752b3 fix(session217): rattar kalla_rad for F 370-serien och lagger till variantkontroll
665c1dc docs: uppdatera CLAUDE.md och STATUS.md
73ff245 feat(session216-KA): regressionsskript fem kommuner mot lokal server
d417e0d data(session214): rokrorsdiameter 150 mm for 8 Jotul F 305 inlast i registret
868537c docs: uppdatera CLAUDE.md och STATUS.md
e1a4ae8 data(session215): rokrorsdiameter for ovriga 64 Jotul (manifest + rokror_215.csv)
1ac83d2 docs(session212): rokrorsdiameter Jotul ur NOBB, provlista (ej inlast)
```

Server stoppad:

```
stoppad
```

granska:

```
SKREV /Users/max/StartKlart/output/granskning/226.md
```

Fallna kommandons tidsstämplar (ur `output/granskning/226.md ## FALLNA KOMMANDON`, 265 st):

```
2026-10-20T07:23:47Z
2026-10-20T07:43:43Z
2026-10-20T07:44:01Z
2026-10-20T07:47:56Z
2026-10-20T07:58:18Z
2026-10-20T08:30:47Z
2026-10-20T08:42:21Z
2026-10-20T08:43:14Z
2026-10-20T09:00:03Z
2026-10-20T09:21:02Z
2026-10-20T09:26:11Z
2026-10-20T09:26:12Z
2026-10-20T09:31:30Z
2026-10-20T09:32:15Z
2026-10-20T10:00:23Z
2026-10-20T10:08:13Z
2026-10-20T10:13:36Z
2026-10-20T10:19:49Z
2026-10-20T10:52:20Z
2026-10-20T10:53:59Z
2026-10-20T11:00:06Z
2026-10-20T11:01:00Z
2026-10-20T11:07:08Z
2026-10-20T12:16:42Z
2026-10-20T12:16:46Z
2026-10-20T12:16:52Z
2026-10-20T13:31:13Z
2026-10-20T13:33:07Z
2026-10-20T13:35:36Z
2026-10-20T14:06:32Z
2026-10-20T14:10:06Z
2026-10-20T14:11:00Z
2026-10-20T14:13:18Z
2026-10-20T14:17:53Z
2026-10-20T14:18:28Z
2026-10-20T14:30:29Z
2026-10-20T14:37:47Z
2026-10-20T14:45:28Z
2026-10-20T14:46:29Z
2026-10-20T14:47:29Z
2026-10-20T14:47:42Z
2026-10-20T14:48:28Z
2026-10-20T14:58:39Z
2026-10-20T15:02:54Z
2026-10-20T15:12:13Z
2026-10-20T15:12:25Z
2026-10-20T15:13:17Z
2026-10-20T15:19:08Z
2026-10-20T15:25:56Z
2026-10-20T15:28:00Z
2026-10-20T15:29:17Z
2026-10-20T15:32:51Z
2026-10-20T15:42:02Z
2026-10-20T15:45:49Z
2026-10-20T15:47:12Z
2026-10-20T15:54:39Z
2026-10-20T16:05:04Z
2026-10-20T16:11:17Z
2026-10-20T16:13:12Z
2026-10-20T16:15:06Z
2026-10-20T16:17:07Z
2026-10-20T16:21:58Z
2026-10-20T16:23:29Z
2026-10-20T16:30:21Z
2026-10-20T16:46:51Z
2026-10-20T16:47:54Z
2026-10-20T16:51:01Z
2026-10-20T16:51:37Z
2026-10-20T16:53:40Z
2026-10-20T16:53:46Z
2026-10-20T16:53:48Z
2026-10-20T16:54:01Z
2026-10-20T16:55:21Z
2026-10-20T16:56:41Z
2026-10-20T16:57:34Z
2026-10-20T17:12:24Z
2026-10-20T17:19:01Z
2026-10-20T17:21:41Z
2026-10-20T17:56:48Z
2026-10-20T18:00:34Z
2026-10-20T18:03:38Z
2026-10-20T18:17:21Z
2026-10-20T18:17:52Z
2026-10-20T18:19:33Z
2026-10-20T18:20:18Z
2026-10-20T18:21:10Z
2026-10-20T18:22:17Z
2026-10-20T18:23:09Z
2026-10-20T18:37:45Z
2026-10-20T18:37:49Z
2026-10-20T18:38:24Z
2026-10-20T07:12:40Z
2026-10-20T16:10:38Z
2026-10-20T18:07:47Z
2026-10-20T18:07:52Z
2026-10-20T18:07:57Z
2026-10-20T18:08:02Z
2026-10-20T18:08:07Z
2026-10-20T18:08:11Z
2026-10-20T18:08:25Z
2026-10-20T18:08:30Z
2026-10-20T18:08:32Z
2026-10-20T18:08:35Z
2026-10-20T18:08:39Z
2026-10-20T18:08:49Z
2026-10-20T18:08:54Z
2026-10-20T18:09:42Z
2026-10-20T18:10:38Z
2026-10-20T18:12:10Z
2026-10-20T18:13:04Z
2026-10-20T18:14:05Z
2026-10-20T18:15:02Z
2026-10-20T18:25:44Z
2026-10-20T18:25:51Z
2026-10-20T18:26:35Z
2026-10-20T18:29:33Z
2026-10-20T18:29:42Z
2026-10-20T18:29:48Z
2026-10-20T18:34:16Z
2026-10-20T07:12:27Z
2026-10-20T07:33:57Z
2026-10-20T07:38:58Z
2026-10-20T07:39:17Z
2026-10-20T07:42:46Z
2026-10-20T07:50:47Z
2026-10-20T07:58:18Z
2026-10-20T08:27:55Z
2026-10-20T08:30:16Z
2026-10-20T08:42:21Z
2026-10-20T08:43:14Z
2026-10-20T08:45:55Z
2026-10-20T09:00:03Z
2026-10-20T09:17:08Z
2026-10-20T09:20:27Z
2026-10-20T09:34:23Z
2026-10-20T10:00:23Z
2026-10-20T10:04:49Z
2026-10-20T10:04:54Z
2026-10-20T10:05:57Z
2026-10-20T10:19:49Z
2026-10-20T11:00:06Z
2026-10-20T11:00:17Z
2026-10-20T14:15:55Z
2026-10-20T14:17:53Z
2026-10-20T14:18:28Z
2026-10-20T14:30:29Z
2026-10-20T14:31:34Z
2026-10-20T14:32:41Z
2026-10-20T14:33:30Z
2026-10-20T14:37:47Z
2026-10-20T14:43:32Z
2026-10-20T14:45:28Z
2026-10-20T14:46:10Z
2026-10-20T14:48:28Z
2026-10-20T14:58:39Z
2026-10-20T15:02:54Z
2026-10-20T15:13:17Z
2026-10-20T15:19:08Z
2026-10-20T15:32:51Z
2026-10-20T15:39:26Z
2026-10-20T16:03:26Z
2026-10-20T16:10:26Z
2026-10-20T16:11:21Z
2026-10-20T16:13:12Z
2026-10-20T16:15:06Z
2026-10-20T16:16:03Z
2026-10-20T16:17:07Z
2026-10-20T16:21:58Z
2026-10-20T16:23:02Z
2026-10-20T16:23:29Z
2026-10-20T16:28:52Z
2026-10-20T16:29:10Z
2026-10-20T16:29:47Z
2026-10-20T16:30:21Z
2026-10-20T16:34:57Z
2026-10-20T16:47:16Z
2026-10-20T16:47:54Z
2026-10-20T16:50:17Z
2026-10-20T16:51:24Z
2026-10-20T16:54:24Z
2026-10-20T16:54:29Z
2026-10-20T16:54:48Z
2026-10-20T16:55:11Z
2026-10-20T16:55:29Z
2026-10-20T16:57:13Z
2026-10-20T16:57:34Z
2026-10-20T17:00:53Z
2026-10-20T17:07:09Z
2026-10-20T17:08:01Z
2026-10-20T17:11:54Z
2026-10-20T17:56:48Z
2026-10-20T18:07:37Z
2026-10-20T07:12:27Z
2026-10-20T07:33:57Z
2026-10-20T07:38:58Z
2026-10-20T07:39:17Z
2026-10-20T07:42:46Z
2026-10-20T07:50:47Z
2026-10-20T07:58:18Z
2026-10-20T08:27:55Z
2026-10-20T08:30:16Z
2026-10-20T08:42:21Z
2026-10-20T08:43:14Z
2026-10-20T08:45:55Z
2026-10-20T09:00:03Z
2026-10-20T09:17:08Z
2026-10-20T09:20:27Z
2026-10-20T09:34:23Z
2026-10-20T10:00:23Z
2026-10-20T10:04:49Z
2026-10-20T10:04:54Z
2026-10-20T10:05:57Z
2026-10-20T10:19:49Z
2026-10-20T11:00:06Z
2026-10-20T11:00:17Z
2026-10-20T14:15:55Z
2026-10-20T14:17:53Z
2026-10-20T14:18:28Z
2026-10-20T14:30:29Z
2026-10-20T14:31:34Z
2026-10-20T14:32:41Z
2026-10-20T14:33:30Z
2026-10-20T14:37:47Z
2026-10-20T14:43:32Z
2026-10-20T14:45:28Z
2026-10-20T14:46:10Z
2026-10-20T14:48:28Z
2026-10-20T14:58:39Z
2026-10-20T15:02:54Z
2026-10-20T15:13:17Z
2026-10-20T15:19:08Z
2026-10-20T15:32:51Z
2026-10-20T15:39:26Z
2026-10-20T16:03:26Z
2026-10-20T16:10:26Z
2026-10-20T16:11:21Z
2026-10-20T16:13:12Z
2026-10-20T16:15:06Z
2026-10-20T16:16:03Z
2026-10-20T16:17:07Z
2026-10-20T16:21:58Z
2026-10-20T16:23:02Z
2026-10-20T16:23:29Z
2026-10-20T16:28:52Z
2026-10-20T16:29:10Z
2026-10-20T16:29:47Z
2026-10-20T16:30:21Z
2026-10-20T16:34:57Z
2026-10-20T16:47:16Z
2026-10-20T16:47:54Z
2026-10-20T16:50:17Z
2026-10-20T16:51:24Z
2026-10-20T16:54:24Z
2026-10-20T16:54:29Z
2026-10-20T16:54:48Z
2026-10-20T16:55:11Z
2026-10-20T16:55:29Z
2026-10-20T16:57:13Z
2026-10-20T16:57:34Z
2026-10-20T17:00:53Z
2026-10-20T17:07:09Z
2026-10-20T17:08:01Z
2026-10-20T17:11:54Z
2026-10-20T17:56:48Z
2026-10-20T18:07:37Z
```

Nyckelord: granska. Status: OK.

## Förslag

1. Städa ospårade `scripts/kontroll_rokror_213.py` — rapporterad sedan session 214 utan åtgärd (upprepat från 220, 222, 223, 224, 225).
2. Lägg till `scripts/kor_svit.py` som pre-importerar `playwright.sync_api` + `startklart.db/storage` innan `pytest.main()` så att sviten blir stabil (upprepat från 223, 225).
3. `test_knapp_efter_utskick::test_andrad_kundinfo_aktiverar_knappen` (`wait_until='networkidle'`) flaky i 10+ sessioner — byt till `'load'` + explicit `wait_for_function`.

## HEAD lokalt / origin / VPS

- HEAD lokalt: `97ce99a` (docs: uppdatera CLAUDE.md och STATUS.md)
- origin/main: `97ce99a`
- VPS (ur LV `git pull`-utdata): `968007b..97ce99a  main -> origin/main` → VPS på `97ce99a`
