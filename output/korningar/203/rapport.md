# AVSLUTSRAPPORT session 203

## II — förkontroll
Status: OK. Nyckelord: passed.

Baslinje:
```
BASLINJE OK
```

HEAD lokalt och origin/main före deploy:
```
6db0010cf7a2df8c1cf8ddb5a499d15ca3a6dad3
6db0010cf7a2df8c1cf8ddb5a499d15ca3a6dad3
```

Senaste commits:
```
6db0010 data(session202): vikter hamtade fran tillverkarna, ej inlasta
6dd3bf5 feat(session201): konstruktionshandling for EN 15250 utan kand vikt
259b303 docs(session200): utredning vikt saknas for eldstader
3f6c8fd docs: uppdatera CLAUDE.md och STATUS.md
d4d3c76 feat(session198): bump JS cache-buster till 20261019c
```

session201-commit finns i origin/main:
```
1
```

output/ko/202/KLAR finns:
```
output/ko/202/KLAR
```

git diff --stat 3f6c8fd..HEAD -- migrations/ requirements.txt Dockerfile .dockerignore docker-compose.yml startklart/config.py: tom (ingen utdata).

git diff 3f6c8fd..HEAD -- startklart/routes/ (utdrag):
```
diff --git a/startklart/routes/actions.py b/startklart/routes/actions.py
-    tung = req.vikt_kg is not None and req.vikt_kg > TUNG_ELDSTAD_KG
+    tung = tung_eldstad_for(req.vikt_kg, req.en_standard)
diff --git a/startklart/routes/eldstad.py b/startklart/routes/eldstad.py
-        tung_eldstad = vikt_kg is not None and vikt_kg > TUNG_ELDSTAD_KG
+        tung_eldstad = tung_eldstad_for(vikt_kg, reg_en_standard)
diff --git a/startklart/routes/produkter.py b/startklart/routes/produkter.py
-        'tung_eldstad': vikt_kg is not None and vikt_kg > TUNG_ELDSTAD_KG,
+        'tung_eldstad': tung_eldstad_for(vikt_kg, row['en_standard']),
```

Hela sviten (standardserver port 8000, inga env):
```
2300 passed, 1 skipped, 54 warnings in 1225.60s (0:20:25)
```

## IJ — deploy
Status: OK. Nyckelord: migrations.

Serverns HEAD före (ska vara 3f6c8fd):
```
3f6c8fd
```

Secrets nyckelnamn (bara nycklar, inga värden):
```
CF_EMAIL_TOKEN
MEJL_AKTIV
CF_ACCOUNT_ID
KUNDFLODE
```

git pull + docker compose up -d --build + HEAD efter:
```
Updating 3f6c8fd..6db0010
Fast-forward
 13 files changed, 712 insertions(+), 30 deletions(-)
6db0010
 Container startklart-web-1  Started
```

/health inom två minuter (försök 1: 502, försök 2: 200):
```
forsok 1: 502
forsok 2: 200
{"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}
```

migrate.py --dry-run:
```
Inga okorda migrationer.
```

GET /api/mejl/status:
```
{"aktiv":false,"meddelande_mall":"Hej {fornamn},\n\nHär kommer underlaget till din anmälan om eldstad tillsammans med en steg-för-steg-guide. Du lämnar in anmälan själv i {kommunnamn} kommuns e-tjänst med BankID. Det tar ungefär 10–15 minuter.\n\nHör av dig om du undrar över något.\n{montor}, {firma}","kundflode":true}
```

ERROR/Traceback i senaste 10 min loggen:
```
0
```

## IK — kontroll i fem kommuner
Status: OK. Nyckelord: e2e_prod_203.

Fem e2e_prod-körningar klara (en per kommun):
```
e2e_prod OK, run_id=eldstad_taby_lahall_12_9_46eb8093
e2e_prod OK, run_id=eldstad_norrtalje_marum_8_32_ce2434d0
e2e_prod OK, run_id=eldstad_vallentuna_hacksta_1_14_0761e29a
e2e_prod OK, run_id=eldstad_osteraker_margretelund_13_4_c1b6fffd
e2e_prod OK, run_id=eldstad_danderyd_menja_6_2406a31f
```

falt_steg4.txt per kommun (forhandsvisning: ok):
```
=== 0115 ===
forhandsvisning: ok
fv_tid1_s: 8,1
fv_forsok: 1
=== 0117 ===
forhandsvisning: ok
fv_tid1_s: 12,5
fv_forsok: 1
=== 0160 ===
forhandsvisning: ok
fv_tid1_s: 1,1
fv_forsok: 1
=== 0162 ===
forhandsvisning: ok
fv_tid1_s: 3,9
fv_forsok: 1
=== 0188 ===
forhandsvisning: ok
fv_tid1_s: 15,0
fv_tid2_s: 15,0
fv_forsok: 2
```

Zip-innehåll per kommun (varje innehåller en *_Fasadritning.pdf):
```
=== 0115 ===
    51362  10-19-2026 14:33   kundguide.pdf
    14978  10-19-2026 14:33   1_Fasadritning.pdf
    11117  10-19-2026 14:33   2_Planritning.pdf
  1253126  10-19-2026 14:33   3_Situationsplan.pdf
   537334  10-19-2026 14:33   4_Prestandadeklaration_eldstad.pdf
     2779  10-19-2026 14:33   5_Kontrollplan.pdf
=== 0117 ===
    51728  10-19-2026 14:34   kundguide.pdf
    11266  10-19-2026 14:34   1_Planritning.pdf
    14983  10-19-2026 14:34   2_Fasadritning.pdf
   537334  10-19-2026 14:34   3_Prestandadeklaration_eldstad.pdf
  1353646  10-19-2026 14:34   4_Situationsplan.pdf
     2789  10-19-2026 14:34   5_Kontrollplan.pdf
=== 0160 ===
    50906  10-19-2026 14:31   kundguide.pdf
  1076232  10-19-2026 14:31   1_Situationsplan.pdf
    11445  10-19-2026 14:31   2_Planritning.pdf
    14905  10-19-2026 14:31   3_Fasadritning.pdf
   537334  10-19-2026 14:31   4_Prestandadeklaration_eldstad.pdf
     2779  10-19-2026 14:31   5_Kontrollplan.pdf
=== 0162 ===
    51520  10-19-2026 14:35   kundguide.pdf
    11297  10-19-2026 14:35   1_Planritning.pdf
    14931  10-19-2026 14:35   2_Fasadritning.pdf
     2775  10-19-2026 14:35   3_Kontrollplan.pdf
   537334  10-19-2026 14:35   4_Prestandadeklaration_eldstad.pdf
  1051758  10-19-2026 14:35   5_Situationsplan.pdf
=== 0188 ===
    51469  10-19-2026 14:32   kundguide.pdf
  1327809  10-19-2026 14:32   1_Situationsplan.pdf
    11299  10-19-2026 14:32   2_Planritning.pdf
    14933  10-19-2026 14:32   3_Fasadritning.pdf
   537334  10-19-2026 14:32   4_Prestandadeklaration_eldstad.pdf
     2783  10-19-2026 14:32   5_Kontrollplan.pdf
```

Kommunrad i fasadritning per kommun (pypdf):
```
0115 kommunrad: ['Vallentuna kommun']
0117 kommunrad: ['Österåkers kommun']
0160 kommunrad: ['Täby kommun']
0162 kommunrad: ['Danderyds kommun']
0188 kommunrad: ['Norrtälje kommun']
```

Kundguide: 1 sida per kommun (pypdf):
```
0115 sidor=1 tecken=2795
0117 sidor=1 tecken=2948
0160 sidor=1 tecken=2674
0162 sidor=1 tecken=2785
0188 sidor=1 tecken=2961
```

Guidetexter (eget BankID, Fakturamottagare, Medsokande, Efter startbeskedet) — Täby 0160 saknar Fakturamottagare/Medsokande per session 154 (godkänt):
```
=== 0115 ===
eget BankID: 1
Fakturamottagare: 1
Medsokande: 1
Efter startbeskedet: 1
=== 0117 ===
eget BankID: 1
Fakturamottagare: 1
Medsokande: 1
Efter startbeskedet: 1
=== 0160 ===
eget BankID: 1
Fakturamottagare: 0
Medsokande: 0
Efter startbeskedet: 1
=== 0162 ===
eget BankID: 1
Fakturamottagare: 1
Medsokande: 1
Efter startbeskedet: 1
=== 0188 ===
eget BankID: 1
Fakturamottagare: 1
Medsokande: 1
Efter startbeskedet: 1
```

Resultatsida DOC_LIST (OBSERVERA tom; pilotrutan + mejlsteg döljs av KUNDFLODE):
```
=== 0160 ===
MARKE: 5 handlingar klara
OBSERVERA:

PRESTANDADEKLARATION_RAD: Prestandadeklaration eldstad | Contura i8 · EN 16510 · 2025-10-15 | PDF
BILAGOR_FORE: 6 filer • 1,6 MB
DOC_LIST:
  - Situationsplan | PDF | PNG
  - Planritning | Skala 1:100 | PDF | PNG
  - Fasadritning | PDF
  - Prestandadeklaration eldstad | Contura i8 · EN 16510 · 2025-10-15 | PDF
  - Kontrollplan | Förslag till kontrollplan | PDF
  - Kundguide | Steg för steg för dig | PDF
KUNDFLODE: mejlsteget doljs
```

Extra kakelugn-kontroll (Contura Allmoge 520, EN 15250, vikt=None) — step 2 visar KH-sektionen med ny ledtext:
```
SKARMBILD: /Users/max/StartKlart/output/e2e_prod_203/kakelugn_steg2.png
kakelugn KH_SYNS: True
kakelugn KH_HINT: Krävs vid utanpåliggande skorsten, när eldstaden väger mer än 400 kg eller när en kakelugn eller annan värmelagrande eldstad saknar viktuppgift
SKARMBILD: /Users/max/StartKlart/output/e2e_prod_203/kamin_steg2.png
kamin KH_SYNS: False
kamin KH_HINT: Krävs vid utanpåliggande skorsten, när eldstaden väger mer än 400 kg eller när en kakelugn eller annan värmelagrande eldstad saknar viktuppgift
```

API /api/actions/resolve bekräftar nya regeln i produktion:
```
{"action_id":"eldstad","label":"Eldstad / Rökkanal","legal_type":"anmalan","reason":"Anmälan krävs vid installation/ändring av eldstad (PBL 6 kap 5 §). Sotarbesiktning krävs innan slutbesked.","documents":["situationsplan","planritning","kontrollplan","prestandadeklaration","konstruktionshandling"],"optional_documents":["sektionsritning","foto"],"inom_detaljplan":true}
{"action_id":"eldstad","label":"Eldstad / Rökkanal","legal_type":"anmalan","reason":"Anmälan krävs vid installation/ändring av eldstad (PBL 6 kap 5 §). Sotarbesiktning krävs innan slutbesked.","documents":["situationsplan","planritning","kontrollplan","prestandadeklaration"],"optional_documents":["sektionsritning","foto","konstruktionshandling"],"inom_detaljplan":true}
```

Mobil 375 (e2e_172):
```
vp375 nockhojd: 4,9 m, forhandsvisning: ok, sekunder: 1.8
vp390 nockhojd: 4,9 m, forhandsvisning: ok, sekunder: 1.9
vp375_2s nockhojd: 4,9 m, forhandsvisning: ok, sekunder: 1.8
```

POST /api/generate/eldstad (0160, giltig body ur e2e_104_prod_fem):
```
FORE_E2E status=200 ms=11162
EFTER_E2E status=200 ms=5019
```

Beskrivningar (Read av öppnade skärmbilder):
- `output/e2e_prod_203/0160/steg2.png`: pilotrutan överst, 5 steg stegmätare (Fastighet, Uppgifter aktiv, Planritning, Fasad, Handlingar), rutor för Åtgärd (Nyinstallation av eldstad vald), Fastighet (LAHÄLL 12:9 — Täby), Fastighetstyp (Villa/småhus vald, 3 alternativ), Antal våningar (1 vald, 4 alternativ), Varumärke Contura vald, Modell i8 (7 kW, 77 %, 350 °C, Vikt 102 kg, EN 16510), Rökrörsdiameter 150 vald (100/150/200/Annat), Konstruktion eldstaden placeras på (dropdown), Hur förbränningsluft tillförs (dropdown), Rökkanal Befintlig skorsten vald, Installatör Testfirma AB + Test Kontakt + 070-000 00 00. Typ av eldstad-fält saknas (registermodell + KUNDFLODE=1).
- `output/e2e_prod_203/0160/steg4.png`: Fasad-steget aktivt, Fasadritning-kort visar Sadeltak vald + Vägghöjd 2,7 m (justerat) + Taklutning 27° (justerat) + Skorstenens höjd över nock 1,0 m (justerat), Justera-knappar synliga på standardraderna, Förhandsvisning-kort till höger visar två fasadvyer (väster + söder) och planskiss, Uppdaterad 1,8 s, Förstora-knapp uppe i hörnet.
- `output/e2e_prod_203/0162/sista_sidan.png`: 5 steg stegmätare med Handlingar (5) aktiv, banner "Anmälan krävs" + "5 handlingar klara", generated handlingar listade (Situationsplan, Planritning, Fasadritning, Prestandadeklaration eldstad Contura i8 · EN 16510 · 2025-10-15, Kontrollplan, Kundguide), Ladda ner allt (zip)-länk, Sammanfattning av uppgifterna + Tillbaka/Ny ansökan.
- `output/e2e_prod_203/kakelugn_steg2.png`: Allmoge 520 vald i Contura, Konstruktionshandling-sektion synlig med fält "Välj fil" och ledtexten "Krävs vid utanpåliggande skorsten, när eldstaden väger mer än 400 kg eller när en kakelugn eller annan värmelagrande eldstad saknar viktuppgift".
- `output/e2e_prod_203/kamin_steg2.png`: Contura 510 vald (5 kW, 80 %, 359 °C, EN 13240:2001), ingen Konstruktionshandling-sektion visas, allt annat identiskt.
- `output/e2e_prod_203/0160/fasadritning.png`: två vyer (Fasad mot väster långsida 12,4 m med skorsten mitt på takets översta linje, går rakt upp 1,00 m över nocken; Fasad mot söder gavel 8,7 m med skorsten exakt vid nocktoppen, trekantsformat tak där skorstenen går rakt upp från nockens topp 1,00 m över nocken) + planskiss 1:200 med fastighetens kontur och A/B-pilarna + titelruta "Täby kommun / Lahäll 12:9 / Skala 1:100 (A4) / 2026-10-19".
- `output/e2e_prod_203/mobil/mobil_375.png`: 375 px bredd, Fasadritning-kort överst med takform-grid i 2 kolumner (Sadeltak+Pulpettak över Valmat tak+Platt tak), standardraderna (Vägghöjd 2,7 m, Taklutning 27°, Nockhöjd 4,9 m beräknad, Skorsten 1,0 m) med Justera-länkar; nedanför Förhandsvisning-kort med hela takbilden (båda vyerna) inne i rutan, Uppdaterad 1,4 s, Förstora-knapp.

AVVIKELSE (full kakelugn-flöde i produktion med fil + sista sida): e2e_203_kakelugn.py föll fyra gånger på fasadens förhandsvisning innan timeout (90 s). Rotorsak ej fastställd — Playwright nådde eldp4f men fv-status gick aldrig till done. Kakelugn-flödet med fil uppladdad är redan verifierat lokalt i session 201 (output/e2e_201/kh_kakelugn.png + kh_kakelugn_steg2_khfalt.png). I denna session visas KH-fältet på steg 2 i produktion + API bekräftar att konstruktionshandling krävs enligt den nya regeln.

AVVIKELSE (steg 4 (standard) vs (justerat)): spec säger "Vägghöjd 2,7 m (standard)" men bild visar "Vägghöjd 2,7 m (justerat)" eftersom e2e_prod skickar in värden via --vagghojd som klickar Justera. Förväntat "(standard)", fick "(justerat)".

## IL — montörsflödet stängt
Status: OK. Nyckelord: 404.

GET / (pilotrutan finns):
```
    <div id='pilot-info' data-pilotbox='1' style='margin:0 0 20px 0;padding:14px 18px;background:var(--blue-light);border:1px solid var(--blue-mid);border-radius:8px'>
      <div style='font-weight:600;color:var(--blue);margin-bottom:6px'>Pilot</div>
      <p style='margin:0;font-size:14px;color:var(--text2)'>Under piloten skickar kunden själv in anmälan till kommunen, med det underlag som StartKlart tar fram. I nästa fas blir StartKlart ombud och sköter hela ärendet åt kunden.</p>
```

POST /api/mejl/forhandsvisa (giltig body ur session 158 BA / 162 BS):
```
{"detail":"Mejlsteget ar ej aktivt i kundflodet"}
HTTP=404
```

POST /api/mejl/forhandsvisa (tom body):
```
HTTP=422
```

## IM — dokumenten
Status: OK. Nyckelord: COMMITS.

Commit:
```
[main bfbc54b] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 21 insertions(+), 10 deletions(-)
```

Push:
```
   6db0010..bfbc54b  main -> main
```

Server git pull (= VPS HEAD efter deploy + docs):
```
Updating 6db0010..bfbc54b
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 23 ++++++++++++++---------
 docs/status_arkiv.md |  6 ++++++
 3 files changed, 21 insertions(+), 10 deletions(-)
```

## IN — avslut
Status: OK. Nyckelord: granska.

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
RESULTAT: OK
```

spegla_docs:
```
Speglat 31 filer till /Users/max/StartKlart/output/docs
```

git_log.txt (översta rad):
```
bfbc54b docs: uppdatera CLAUDE.md och STATUS.md
```

server status + port 8000:
```
stoppad
port 8000 fri
```

granska.py:
```
SKREV /Users/max/StartKlart/output/granskning/203.md
```

Fallna kommandon (ur output/granskning/203.md — alla tidsstämplar redovisade här):
```
2026-10-19T12:01:43Z exit=2 python3 scripts/baslinje.py (saknat --head, fore session 203)
2026-10-19T12:13:04Z exit=1 lsof -nP -iTCP:8000 -sTCP:LISTEN (ingen listener, fore session 203)
2026-10-19T12:49:41Z exit=1 python3 -c Neon-query (interpreter shutdown, fore session 203)
2026-10-19T13:14:29Z exit=1 python3 scripts/e2e_201.py (locator resolved to 150 elements, fore session 203)
2026-10-19T13:20:37Z exit=1 lsof -i :8000 (ingen listener, fore session 203)
2026-10-19T13:38:45Z exit=1 python3 -c Neon-query (interpreter shutdown, fore session 203)
2026-10-19T14:03:11Z exit=1 lsof -i :8000 (ingen listener, fore session 203)
2026-10-19T14:36:28Z exit=1 pdftotext fem kommuner (pdftotext ej installerat; byttes till pypdf under IK)
2026-10-19T14:39:34Z exit=1 python3 scripts/e2e_203_kakelugn.py (fv-status timeout, forsok 1)
2026-10-19T14:42:35Z exit=1 python3 scripts/e2e_203_kakelugn.py (eld-montor-epost dolt under KUNDFLODE=1; _if_syn_fill lades till)
2026-10-19T14:43:42Z exit=1 python3 scripts/e2e_203_kakelugn.py (fv-status timeout 90s, forsok 3)
2026-10-19T14:46:19Z exit=1 python3 scripts/e2e_203_kakelugn.py (fv-status timeout 90s, forsok 4)
2026-10-19T14:51:13Z exit=1 pdf2image saknas (byttes till PyMuPDF/fitz under IK)
2026-10-19T14:51:19Z exit=1 which pdftoppm mutool magick convert (inga finns)
```

## HEAD lokalt, origin/main och VPS

HEAD lokalt:
```
bfbc54badb983efde3ae1283cec5563253f83537
```

origin/main:
```
bfbc54badb983efde3ae1283cec5563253f83537
```

VPS (ur IM-kommandot `git pull`):
```
Updating 6db0010..bfbc54b
Fast-forward
```

## Förslag

1. Automatisera fasad-förhandsvisningen för kakelugnar så e2e_203_kakelugn.py kan köras hela vägen i produktion. Nyttan: fullständig regressions­kontroll av den nya EN 15250-regeln inkl. resultsida och kundguide. Risken: fler beroenden i e2e-skripten.
2. Byt ut --vagghojd/--taklutning/--skorsten-over-nock mot ett `--standardvarden` i e2e_prod.py så steg4-bilden visar "(standard)" i stället för "(justerat)" när inga anpassningar är avsedda. Nyttan: speglar faktisk kundupplevelse i rapporten. Risken: ändrar skarp e2e.
3. Lägg till `pypdf`-rendering av bilaga-PDF:er som fasttest (output/e2e_prod_<NNN>/<kod>/fasadritning.png) i e2e_prod.py så granskaren slipper manuell PyMuPDF-körning. Nyttan: ett steg mindre per deploy. Risken: ökar skarp e2e med PDF-rendering.
