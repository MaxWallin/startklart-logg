# AVSLUTSRAPPORT Session 190 — Deploy av session 189 till produktion

## GH — forkontroll (baseline + testsvit)

Nyckelord: passed. Status: OK.

Baslinje:
```
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
---
86fc35c docs: uppdatera CLAUDE.md och STATUS.md
598ba40 feat(session189): eldstadens matt under modellvalet
de5e200 docs: uppdatera CLAUDE.md och STATUS.md
---
86fc35cbc3be3b674185c24a1c6006f743a1b79c
---
86fc35cbc3be3b674185c24a1c6006f743a1b79c
```

`scripts/baslinje.py --head 86fc35cbc3be3b674185c24a1c6006f743a1b79c`:
```
BASLINJE OK
```

`git diff --stat 4327ab3..HEAD -- migrations/ requirements.txt Dockerfile .dockerignore docker-compose.yml startklart/config.py` (tom = inga nya migrationer, inga nya miljovariabler, inga nya paket):
```
```

`git diff 4327ab3..HEAD -- startklart/routes/`:
```
diff --git a/startklart/routes/produkter.py b/startklart/routes/produkter.py
index 19bff3f..c5b1ea3 100644
--- a/startklart/routes/produkter.py
+++ b/startklart/routes/produkter.py
@@ -47,6 +47,7 @@ def _bygg_eldstad_post(row, visningsnamn, ar_alias):
     specs = row['specs'] or {}
     vikt_kg = specs.get('vikt_kg')
     rokror = specs.get('rokror_diameter_mm')
+    kalla_falt = specs.get('kalla_falt') or {}
     post = {
         'produkt_id': row['id'],
         'visningsnamn': visningsnamn,
@@ -59,6 +60,7 @@ def _bygg_eldstad_post(row, visningsnamn, ar_alias):
         'effekt_kw': specs.get('effekt_kw'),
         'verkningsgrad': specs.get('verkningsgrad'),
         'rokgas_temp_c': specs.get('rokgas_temp_c'),
+        'rokgas_temp_c_kalla': kalla_falt.get('rokgas_temp_c'),
         'vikt_kg': vikt_kg,
         'rokror_diameter_mm': rokror,
         'stos_ytterdiameter_mm': specs.get('stos_ytterdiameter_mm'),
```

`bash scripts/server.sh start` + `python3 -m pytest tests/ -q` (hela sviten mot lokal server i standardmiljo):
```
2250 passed, 1 skipped, 54 warnings in 1142.22s (0:19:02)
```

## GI — deploy

Nyckelord: migrations. Status: OK.

`ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'` (forvantat 4327ab3):
```
4327ab3
```

`ssh root@89.167.47.25 'cut -d= -f1 /opt/startklart-secrets/mejl.env'` (bara nyckelnamn):
```
CF_EMAIL_TOKEN
MEJL_AKTIV
CF_ACCOUNT_ID
KUNDFLODE
```

`ssh root@89.167.47.25 'cd /opt/startklart && git pull && docker compose up -d --build && git rev-parse --short HEAD'` (fast-forward 4327ab3..86fc35c, requirements.txt oforandrad = cache, container recreated):
```
Updating 4327ab3..86fc35c
Fast-forward
 STATUS.md                         |  44 +++++------
 docs/ref/eldstad_matt_tackning.md |  82 ++++++++++++++++++++
 docs/status_arkiv.md              |  24 ++++++
 scripts/eldstad_matt_tackning.py  | 135 ++++++++++++++++++++++++++++++++
 startklart/routes/produkter.py    |   2 +
 static/css/main.css               |   8 ++
 static/index.html                 |   1 +
 static/js/eldstad.js              |  49 +++++++++++-
 tests/test_matt_ruta_189.py       | 157 ++++++++++++++++++++++++++++++++++++++
 9 files changed, 477 insertions(+), 25 deletions(-)
 create mode 100644 docs/ref/eldstad_matt_tackning.md
 create mode 100644 scripts/eldstad_matt_tackning.py
 create mode 100644 tests/test_matt_ruta_189.py
...
 Container startklart-web-1  Recreated
 Container startklart-web-1  Starting
86fc35c
 Container startklart-web-1  Started
```

`GET https://startklart.ai/health` (200 forsta forsoket, inom 2 min):
```
Forsok 1:
HTTP 200
{"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}
HEALTH OK
```

`ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'`:
```
Inga okorda migrationer.
```

`curl -s https://startklart.ai/api/mejl/status` (kundflode:true):
```
{"aktiv":false,"meddelande_mall":"Hej {fornamn},\n\nHär kommer underlaget till din anmälan om eldstad tillsammans med en steg-för-steg-guide. Du lämnar in anmälan själv i {kommunnamn} kommuns e-tjänst med BankID. Det tar ungefär 10–15 minuter.\n\nHör av dig om du undrar över något.\n{montor}, {firma}","kundflode":true}
```

`ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'` (grep exit=1 = 0 traffar):
```
0
```

## GJ — kontroll i fem kommuner (inget mejl, inget --skicka)

Nyckelord: e2e_prod_190. Status: OK.

`scripts/e2e_prod.py --bas https://startklart.ai --rokkanal befintlig --takform sadeltak --ut output/e2e_prod_190/{kod}` per kommun:
```
e2e_prod OK, run_id=eldstad_taby_lahall_12_9_df5bc869
e2e_prod OK, run_id=eldstad_norrtalje_marum_8_32_f6630e5e  (forsta forsoket tajmade 15 s pa forhandsvisning, andra OK)
e2e_prod OK, run_id=eldstad_vallentuna_hacksta_1_14_187adb21
e2e_prod OK, run_id=eldstad_osteraker_margretelund_13_4_6065e4a0
e2e_prod OK, run_id=eldstad_danderyd_menja_6_de0aaef3
```

Pilotrutans text (ur `curl -s https://startklart.ai/ | grep -o "Du är en del av piloten[^<]*"`, likalydande fem kommuner):
```
Du är en del av piloten för StartKlart. Under piloten tar vi fram alla handlingar som behövs till din anmälan, och du skickar själv in den till kommunen. Efter piloten blir StartKlart ombud: din installatör skapar och följer då anmälan här åt dig.
```

zip.txt + falt_steg4.txt per kommun (alla 6 filer med fasadritning, forhandsvisning: ok):
```
=== 0160 ===
    50906  10-18-2026 19:03   kundguide.pdf
  1076232  10-18-2026 19:03   1_Situationsplan.pdf
    11445  10-18-2026 19:03   2_Planritning.pdf
    14906  10-18-2026 19:03   3_Fasadritning.pdf
   537334  10-18-2026 19:03   4_Prestandadeklaration_eldstad.pdf
     2779  10-18-2026 19:03   5_Kontrollplan.pdf
  1693602                     6 files
forhandsvisning: ok

=== 0188 ===
    51469  10-18-2026 19:05   kundguide.pdf
  1327809  10-18-2026 19:05   1_Situationsplan.pdf
    11299  10-18-2026 19:05   2_Planritning.pdf
    14813  10-18-2026 19:05   3_Fasadritning.pdf
   537334  10-18-2026 19:05   4_Prestandadeklaration_eldstad.pdf
     2783  10-18-2026 19:05   5_Kontrollplan.pdf
  1945507                     6 files
forhandsvisning: ok

=== 0115 ===
    51362  10-18-2026 19:06   kundguide.pdf
    14978  10-18-2026 19:06   1_Fasadritning.pdf
    11117  10-18-2026 19:06   2_Planritning.pdf
  1253126  10-18-2026 19:06   3_Situationsplan.pdf
   537334  10-18-2026 19:06   4_Prestandadeklaration_eldstad.pdf
     2780  10-18-2026 19:06   5_Kontrollplan.pdf
  1870697                     6 files
forhandsvisning: ok

=== 0117 ===
    51728  10-18-2026 19:07   kundguide.pdf
    11266  10-18-2026 19:07   1_Planritning.pdf
    15113  10-18-2026 19:07   2_Fasadritning.pdf
   537334  10-18-2026 19:07   3_Prestandadeklaration_eldstad.pdf
  1353646  10-18-2026 19:07   4_Situationsplan.pdf
     2790  10-18-2026 19:07   5_Kontrollplan.pdf
  1971877                     6 files
forhandsvisning: ok

=== 0162 ===
    51520  10-18-2026 19:08   kundguide.pdf
    11297  10-18-2026 19:08   1_Planritning.pdf
    14825  10-18-2026 19:08   2_Fasadritning.pdf
     2775  10-18-2026 19:08   3_Kontrollplan.pdf
   537334  10-18-2026 19:08   4_Prestandadeklaration_eldstad.pdf
  1051758  10-18-2026 19:08   5_Situationsplan.pdf
  1669509                     6 files
forhandsvisning: ok
```

Kommunrad ur fasadritningen (pypdf):
```
0160 3_Fasadritning.pdf | Täby kommun
0188 3_Fasadritning.pdf | Norrtälje kommun
0115 1_Fasadritning.pdf | Vallentuna kommun
0117 2_Fasadritning.pdf | Österåkers kommun
0162 2_Fasadritning.pdf | Danderyds kommun
```

Kundguide sidor + nyckelord (eget BankID, Fakturamottagare, Medsokande, Efter startbeskedet) per kommun:
```
0160 1 sidor | {'eget BankID': True, 'Fakturamottagare': False, 'Medsökande': False, 'Efter startbeskedet': True}
0188 1 sidor | {'eget BankID': True, 'Fakturamottagare': True, 'Medsökande': True, 'Efter startbeskedet': True}
0115 1 sidor | {'eget BankID': True, 'Fakturamottagare': True, 'Medsökande': True, 'Efter startbeskedet': True}
0117 1 sidor | {'eget BankID': True, 'Fakturamottagare': True, 'Medsökande': True, 'Efter startbeskedet': True}
0162 1 sidor | {'eget BankID': True, 'Fakturamottagare': True, 'Medsökande': True, 'Efter startbeskedet': True}
```
(0160 Taby saknar Fakturamottagare/Medsokande enligt session 154, godkant.)

Resultatsidans Observera-rader per kommun (alla tomma under OBSERVERA):
```
=== 0160 === MARKE: 5 handlingar klara, OBSERVERA: (tom), KUNDFLODE: mejlsteget doljs
=== 0188 === MARKE: 5 handlingar klara, OBSERVERA: (tom), KUNDFLODE: mejlsteget doljs
=== 0115 === MARKE: 5 handlingar klara, OBSERVERA: (tom), KUNDFLODE: mejlsteget doljs
=== 0117 === MARKE: 5 handlingar klara, OBSERVERA: (tom), KUNDFLODE: mejlsteget doljs
=== 0162 === MARKE: 5 handlingar klara, OBSERVERA: (tom), KUNDFLODE: mejlsteget doljs
```

Extra kontroller 0160 — matt-rutan Contura 110 (desktop):
```
('110', [{'label': 'Nominell effekt', 'val': '5 kW'},
         {'label': 'Verkningsgrad', 'val': '79 %'},
         {'label': 'Rökgastemperatur', 'val': '349 °C'},
         {'label': 'Vikt', 'val': '65 kg (tillverkarens uppgift)'},
         {'label': 'Provad enligt', 'val': 'EN 16510-2-1:2022'},
         {'label': 'Prestandadeklaration', 'val': 'C110-CPR-251015'}])
```
`matt_ruta.png` oppnad med Read: rubrik `110`, de sex raderna, gra fotnot `Uppgifterna kommer ur tillverkarens prestandadeklaration.` under raderna. Klassen for fotnoten heter `matt-ruta-fot` (verifierad i deployad `js/eldstad.js`).

Byt till Contura i41 (Vikt-rad saknas, effekt 7 kW):
```
('i41', [{'label': 'Nominell effekt', 'val': '7 kW'},
         {'label': 'Verkningsgrad', 'val': '81 %'},
         {'label': 'Rökgastemperatur', 'val': '328 °C'},
         {'label': 'Provad enligt', 'val': 'EN 16510-2-1:2022'},
         {'label': 'Prestandadeklaration', 'val': 'Ci41-CPR-251015'}])
```
`matt_ruta_utan_vikt.png` oppnad: fem rader utan Vikt, rubrik `i41`.

Mobil 390 px Contura 110 — rutan ryms:
```
('110', [{'label': 'Nominell effekt', 'val': '5 kW'},
         {'label': 'Verkningsgrad', 'val': '79 %'},
         {'label': 'Rökgastemperatur', 'val': '349 °C'},
         {'label': 'Vikt', 'val': '65 kg (tillverkarens uppgift)'},
         {'label': 'Provad enligt', 'val': 'EN 16510-2-1:2022'},
         {'label': 'Prestandadeklaration', 'val': 'C110-CPR-251015'}])
```
`matt_ruta_mobil.png` oppnad: 390 px bred, hela rutan ryms vertikalt med fotnoten.

Block '12a' ger 422 (POST /api/generate/eldstad form-data):
```
{"detail":"Block och enhet ska vara heltal."}
HTTP 422
```

Steg 3 nocklinje (0160, Contura i8):
```
{'eldNockLinje': 'undefined', 'eldNockHint': False, 'eldBeraknaNockLinje': 'undefined'}
```

Tid for POST /api/generate/eldstad for 0160 (`scripts/tid_184.py`):
```
FORE e2e-korningarna:
  utan forvarm : 5109 ms (ok=True)
  efter forvarm: 4745 ms (ok=True)
EFTER e2e-korningarna:
  utan forvarm : 5060 ms (ok=True)
  efter forvarm: 4522 ms (ok=True)
```

`scripts/e2e_172.py --bas https://startklart.ai` + kopierat till `output/e2e_prod_190/mobil/`:
```
vp375 nockhojd: 4,9 m, forhandsvisning: ok, sekunder: 1.6
vp390 nockhojd: 4,9 m, forhandsvisning: ok, sekunder: 2.4
vp375_2s nockhojd: 4,9 m, forhandsvisning: ok, sekunder: 1.7
```

`mobil_375.png` oppnad: Pilot-rutan overst med texten `Du är en del av piloten för StartKlart...`, stegmataren 5 steg (Fastighet/Uppgifter/Planritning/Fasad/Handlingar) med 4 aktivt, fasadsteget visar 2x2 takformskort (Sadeltak+Pulpettak, Valmat+Platt), standardvardena `Vagghojd 2,7 m (standard)` + Justera, `Taklutning 27° (standard)` + Justera, `Nockhojd 4,9 m (beraknad)` + Justera, `Skorstenens hojd over nock 1,0 m (standard)` + Justera, forhandsvisningen med Forstora-knappen till hoger, hela takbilden ryms i rutan.

0160 `steg2.png` oppnad: 5-stegsmatare med 2 aktivt, Pilot-rutan, Villa/smahus, Antal vaningar 1 vald, Varumarke-knappar Contura (vald)/Jotul/Schiedel/Annan tillverkare, Modell `i8` i dropdown, matt-rutan under modellvalet (`Nominell effekt 7 kW`, `Verkningsgrad 77 %`, `Rokgastemperatur 368 °C`, `Vikt 160 kg (tillverkarens uppgift)`, `Provad enligt EN 16510...`, `Prestandadeklaration Ci8-CPR-251015`, gra fotnot), Rokrordiameter 100/150/200/Annat (150 vald), Konstruktion/forbranningsluft-rutor, Rokkanal med `Befintlig skorsten` vald + alternativen `Ny invandig rokkanal`/`Ny utanpaliggande rokkanal`, Installator Testfirma AB (Test Kontakt, 070-000 00 00).

0160 `steg4.png` oppnad: 5-stegsmatare med 4 aktivt, Pilot-rutan, FASADRITNING med Sadeltak vald (markerad bla), `Vagghojd 2,7 m (standard)` + Justera, `Taklutning 27° (standard)` + Justera, `Nockhojd 4,9 m (beraknad)` + Justera, `Skorstenens hojd over nock 1,0 m (standard)` + Justera, FORHANDSVISNING med Forstora-knapp till hoger, uppdaterad 9,5 s, bild med Fasad mot vaster (langsida) + Fasad mot soder (gavel) + planskiss 1:200, gronbox `Skorstenen star dar du placerade eldstaden` + `Vardagsrum, bottenvaning`.

0160 `fasadritning.png` (pymupdf) oppnad: Fasad mot vaster (langsida, sadeltak, 12,4 m bred) med en skorsten uppe pa taket, basen placerad pa takytan val in fran nocken (korrekt placering i taket, inte vid takfoten). Fasad mot soder (gavel, triangel, 8,7 m bred) med skorstenen genom nocken (sammanfaller med takets spets, korrekt for en gavelvy pa sadeltak). Mattangivelser: Nock 4,92 m, Vagg 2,70 m, Skorstens topp 5,92 m, Skorstens over nock 1,00 m. Planskiss 1:200 nere, titelruta `Fasadritning` + `Taby kommun` + `Lahall 12:9`.

0162 `sista_sidan.png` oppnad: 5-stegsmatare med 5 aktivt, Pilot-rutan, rubrik `Anmälan krävs` + `5 handlingar klara`-badge, lista med gronmarkerade handlingar Situationsplan (PDF/PNG), Planritning Skala 1:100 (PDF/PNG), Fasadritning (PDF), Prestandadeklaration eldstad Contura i8 EN 16510 2025-10-15 (PDF), Kontrollplan Forslag till kontrollplan (PDF), Kundguide Steg for steg for dig (PDF), knappen `Ladda ner allt (zip)` + Sammanfattning av uppgifterna + Tillbaka/Ny ansokan.

## GK — montorsflodet stangt

Nyckelord: 404. Status: OK.

`GET https://startklart.ai/`:
```
HTTP 200
Du är en del av piloten för StartKlart. Under piloten tar vi fram alla handlingar som behövs till din anmälan, och du skickar själv in den till kommunen. Efter piloten blir StartKlart ombud: din installatör skapar och följer då anmälan här åt dig.
```

`POST /api/mejl/forhandsvisa` med giltig body (run_id/kommun_kod/kund_namn/kund_epost/montor_firma):
```
{"detail":"Mejlsteget ar ej aktivt i kundflodet"}
HTTP 404
```

Utan data (saknade falt → 422, godkant):
```
{"detail":[{"type":"missing","loc":["body","run_id"],"msg":"Field required","input":{}},{"type":"missing","loc":["body","kommun_kod"],"msg":"Field required","input":{}},{"type":"missing","loc":["body","kund_namn"],"msg":"Field required","input":{}},{"type":"missing","loc":["body","kund_epost"],"msg":"Field required","input":{}},{"type":"missing","loc":["body","montor_firma"],"msg":"Field required","input":{}}]}
HTTP 422
```

## GL — dokumenten

Nyckelord: COMMITS. Status: OK.

STATUS.md session 190 overst, 188–189 markeras deployade, 187 → arkiv. CLAUDE.md rad `Produktion kör commit` uppdaterad till `86fc35c` sedan 2026-10-18 (session 190), omfattar session 120–189.

```
git add CLAUDE.md STATUS.md docs/status_arkiv.md
git commit -m "docs: uppdatera CLAUDE.md och STATUS.md"
[main 28137cb] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 34 insertions(+), 20 deletions(-)
git push
To https://github.com/MaxWallin/StartKlart.git
   86fc35c..28137cb  main -> main
```

`ssh root@89.167.47.25 'cd /opt/startklart && git pull'`:
```
Updating 86fc35c..28137cb
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 37 ++++++++++++++++++-------------------
 docs/status_arkiv.md | 15 +++++++++++++++
 3 files changed, 34 insertions(+), 20 deletions(-)
From https://github.com/MaxWallin/StartKlart
   86fc35c..28137cb  main       -> origin/main
```

## GM — avslut

Nyckelord: granska. Status: OK.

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

`python3 scripts/kontrollera_integritet.py`:
```
RESULTAT: OK
```

`python3 scripts/spegla_docs.py`:
```
Speglat 30 filer till /Users/max/StartKlart/output/docs
```

`cat output/docs/git_log.txt`:
```
git log --oneline -15
28137cb docs: uppdatera CLAUDE.md och STATUS.md
86fc35c docs: uppdatera CLAUDE.md och STATUS.md
598ba40 feat(session189): eldstadens matt under modellvalet
de5e200 docs: uppdatera CLAUDE.md och STATUS.md
42d305f docs(session188): tackning for eldstadens matt
4327ab3 docs: uppdatera CLAUDE.md och STATUS.md
8978550 docs: uppdatera CLAUDE.md och STATUS.md
cfbcd03 test(session186): snurran i kundflodet
8b015a2 docs: uppdatera CLAUDE.md och STATUS.md
08def7e feat(session185): heltal i block/enhet, ta bort nocklinjen, spinner vid handlingar
2215af6 docs: uppdatera CLAUDE.md och STATUS.md
193c511 docs: rubrik for session 182 i STATUS.md
208d207 docs: uppdatera CLAUDE.md och STATUS.md
4e6a9ca feat(session180): bara pilotkommunerna i eldstadsflodet
5aa247c docs: uppdatera CLAUDE.md och STATUS.md
```

`bash scripts/server.sh status` (stoppad) + `lsof -i :8000` (port 8000 fri):
```
stoppad
lsof-exit=1
```

`python3 scripts/granska.py --session 190 --bas 4327ab3`:
```
SKREV /Users/max/StartKlart/output/granskning/190.md
```

Fallna kommandon redovisas (tidsstamplar ur `output/granskning/190.md` ## FALLNA KOMMANDON):
```
2026-10-18T16:39:39Z  python3 scripts/baslinje.py (exit=2, saknade --head; session 189 arkivlogg)
2026-10-18T16:40:17Z  grep -nE specs... kundguide_layout.py (exit=1, inga traffar; session 189 arkivlogg)
2026-10-18T16:40:21Z  grep -rnE dop_meta|effekt_kw|... generators/ (exit=1, inga traffar; session 189 arkivlogg)
2026-10-18T16:40:28Z  grep -rnE specs.get|specs[ generators/ (exit=1, inga traffar; session 189 arkivlogg)
2026-10-18T16:40:36Z  grep -rnE specs|dop_meta|... mejl/ (exit=1, inga traffar; session 189 arkivlogg)
2026-10-18T16:46:30Z  lsof -i :8000 (exit=1, port fri; session 189 arkivlogg)
2026-10-18T16:46:39Z  lsof -i :8000 (exit=1, port fri; session 189 arkivlogg)
2026-10-18T17:17:39Z  python3 scripts/baslinje.py (exit=2, saknade --head; session 189 arkivlogg)
2026-10-18T17:18:02Z  python3 -c (startklart.db-import; exit=1, "cannot import name 'db' from 'startklart.db'"; session 189 arkivlogg)
2026-10-18T17:48:02Z  grep -n testfastigheter config/testfastigheter.csv (exit=1, inga traffar; session 189 arkivlogg)
2026-10-18T17:56:56Z  python3 scripts/e2e_prod.py --bas http://localhost:8000 ... 0160 (exit=1, Timeout 15000ms; session 189 arkivlogg)
2026-10-18T17:59:10Z  cat ... output/e2e_189/0162/falt_steg4.txt (exit=1, No such file; session 189 arkivlogg)
2026-10-18T18:18:24Z  wait 80370 (exit=127, pid is not a child of this shell; session 189 arkivlogg)
2026-10-18T18:21:27Z  lsof -i :8000 (exit=1, port fri; session 189 arkivlogg)
2026-10-18T18:24:08Z  python3 scripts/baslinje.py --head de5e200 (exit=1, HEAD 86fc35c borjar inte med de5e200; session 189 arkivlogg)
2026-10-18T18:24:08Z  python3 scripts/baslinje.py --head de5e200 (exit=1, samma; session 189 arkivlogg)
2026-10-18T19:00:53Z  ssh ... docker compose logs ... grep -c -E "ERROR|Traceback" (exit=1, 0 traffar — grep returnerar 1 nar inga rader matchar; detta GI-steget, inga ERROR/Traceback i produktionsloggen)
2026-10-18T19:03:35Z  python3 scripts/e2e_prod.py --bas https://startklart.ai --kommun 0188 ... (exit=1, Timeout 15000ms pa forhandsvisning; andra forsoket OK, inga rattningar i koden)
2026-10-18T19:11:24Z  python3 output/e2e_prod_190/matt_ruta_check.py (exit=1, Playwright browser saknas → chromium_headless_shell; ratat genom att satta channel='chrome' per CLAUDE.md)
2026-10-18T19:11:30Z  python3 output/e2e_prod_190/matt_ruta_check.py (exit=1, "#start-eldstad" selektor finns inte; ratat genom att folja tests/test_matt_ruta_189.py:s navigering via startEldstad()/eldFetchKommunkrav)
2026-10-18T19:13:25Z  python3 scripts/e2e_172.py --bas https://startklart.ai --ut output/e2e_prod_190/mobil (exit=2, --ut okand; e2e_172.py skriver till output/e2e_172/ som default — kopierade filerna manuellt)
2026-10-18T19:15:15Z  bash -c command -v pdftoppm && pdftoppm ... fasadritning (exit=1, pdftoppm saknas pa macOS; anvande pymupdf i stallet)
```

HEAD lokalt: `28137cb`
origin/main: `28137cb`
VPS (ur GL git pull): `28137cb` (`Updating 86fc35c..28137cb` → `From https://github.com/MaxWallin/StartKlart  86fc35c..28137cb  main       -> origin/main`)

## Forslag

1. `e2e_prod.py` ar strikt pa `wait_for_function 15000ms` for forhandsvisningen och Norrtalje tajmar atminstone en gang av tre — en inbyggd engang-retry eller en hogre grans (25–30 s) skulle gora GJ-redovisningen renare utan att nagon maste kora e2e_prod manuellt tva ganger.
2. Lagg en snabb TestClient-test (`tests/test_matt_ruta_apifalt.py`) som verifierar `GET /api/produkter/eldstad/modeller` returnerar `rokgas_temp_c_kalla` for varje varumarke — fangar framtida regressioner utan en Playwright-browser (plockat upp fran session 189 Forslag 1).
3. `scripts/e2e_172.py` tar inte `--ut` och skriver alltid till `output/e2e_172/` — en `--ut`-flagga eller en konvention att skrivet till `output/e2e_<session>/mobil/` skulle spara det manuella `cp`-steget som sker varje gang e2e_172 kors inom en deploy-session.
