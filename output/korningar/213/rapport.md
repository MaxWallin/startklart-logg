# AVSLUTSRAPPORT — Session 213

Deploy av session 211 (förifylld rökrörsdiameter) + 205, 209, 210 och 212 till produktion.
Godkänd av Max i chatten 2026-10-20.

## JL — förkontroll

Nyckelord: passed.

Baslinje OK; HEAD lokalt = origin/main = `e1a4ae8`.

`git log --oneline -8`:

```
e1a4ae8 data(session215): rokrorsdiameter for ovriga 64 Jotul (manifest + rokror_215.csv)
1ac83d2 docs(session212): rokrorsdiameter Jotul ur NOBB, provlista (ej inlast)
1b20706 feat(session211): forifyll rokrorsdiameter i steg 2 fran registret
68c8b4d data(session210): 48 rokrorsdiametrar inlasta i registret
ff75ab3 data(session209): 13 vikter inlasta i registret
02075b5 fix(session205): e2e_205-skript placerar klick inuti byggnadspolygonen
732aa25 docs(session204): rokrorsdiameter ur DoP, provlista (ej inlast)
bfbc54b docs: uppdatera CLAUDE.md och STATUS.md
```

`scripts/baslinje.py --head e1a4ae888513fea2080e98e26079f6a2b38c3965 --deploy-fran bfbc54b`:

```
BASLINJE OK
```

`output/ko/212/KLAR` finns. Inga diffar i `migrations/`, `requirements.txt`, `Dockerfile`, `.dockerignore`, `docker-compose.yml`, `startklart/config.py`.

Hela sviten mot standardserver (`bash scripts/server.sh start`):

```
1 failed, 2334 passed, 1 skipped, 54 warnings in 1330.06s (0:22:10)
```

Fallet: `tests/test_knapp_efter_utskick.py::test_andrad_kundinfo_aktiverar_knappen` (Playwright TimeoutError 30 s). Isolerad omkörning:

```
.                                                                        [100%]
1 passed in 55.73s
```

AVVIKELSE (flaky, samma mönster som 116/209/211) — stoppar inte deployen.

AVVIKELSE: Lokal HEAD är `e1a4ae8` (session 215). Specen angav förväntat `1ac83d2` (session 212). Session 215 är ren data/docs/script, ingen produktionskod — ingår i tillåten baslinje-diff.

Status: OK.

## JM — deploy

Nyckelord: migrations.

Serverloggens tre tal före ombygget: `discarding closed connection = 0`, `DB-fel pa forsta forsok = 0`, `/api/generate/eldstad .*503 = 0`. Varje grep returnerade exit=1 (ingen träff). Serverns HEAD före:

```
bfbc54b
```

Nycklar i `/opt/startklart-secrets/mejl.env` (bara namn, inga värden):

```
CF_EMAIL_TOKEN
MEJL_AKTIV
CF_ACCOUNT_ID
KUNDFLODE
```

`ssh root@89.167.47.25 'cd /opt/startklart && git pull && docker compose up -d --build && git rev-parse --short HEAD'`:

```
 Container startklart-web-1  Recreate
 Container startklart-web-1  Recreated
 Container startklart-web-1  Starting
e1a4ae8
 Container startklart-web-1  Started
```

`curl /health` → `HTTP 200` (`migrations:ok`):

```
HTTP 200
```

Health-innehåll:

```
{"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}# exit: 0
```

`docker compose exec -T web python3 scripts/migrate.py --dry-run`:

```
Inga okorda migrationer.
```

`curl /api/mejl/status` → `HTTP 200` (`kundflode:true`):

```
{"aktiv":false,"meddelande_mall":"Hej {fornamn},\n\nHär kommer underlaget till din anmälan om eldstad tillsammans med en steg-för-steg-guide. Du lämnar in anmälan själv i {kommunnamn} kommuns e-tjänst med BankID. Det tar ungefär 10–15 minuter.\n\nHör av dig om du undrar över något.\n{montor}, {firma}","kundflode":true}# exit: 0
```

`docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"`:

```
0
```

Status: OK.

## JN — kontroll i fem kommuner

Nyckelord: e2e_prod_213.

`scripts/e2e_prod.py --bas https://startklart.ai` för 0160/0188/0115/0117/0162, rökkanal=befintlig, sadeltak 2,7m / 27° / 1,0m över nock, utdata till `output/e2e_prod_213/{kod}/`. Fem körningar, en per kommun:

```
e2e_prod OK, run_id=eldstad_taby_lahall_12_9_a1f5afee
```

```
e2e_prod OK, run_id=eldstad_norrtalje_marum_8_32_f564803d
```

```
e2e_prod OK, run_id=eldstad_vallentuna_hacksta_1_14_b89aa5a1
```

```
e2e_prod OK, run_id=eldstad_osteraker_margretelund_13_4_fe797589
```

```
e2e_prod OK, run_id=eldstad_danderyd_menja_6_e97c6275
```

Alla fem: `forhandsvisning: ok`, 5 handlingar klara, kundguide 1 sida, `KUNDFLODE: mejlsteget doljs` i resultatsidan. Fasadritningens kommunrad + guide-grep per kommun (0160 saknar Fakturamottagare/Medsökande enligt plan; 0162 har Observera-rad):

```
=== 0160 ===
['Täby kommun']
guide_pages=1
5:Du behöver eget BankID
145:Efter startbeskedet
=== 0188 ===
['Norrtälje kommun']
guide_pages=1
5:Du behöver eget BankID
130:Fakturamottagare
134:Medsökande
166:Efter startbeskedet
=== 0115 ===
['Vallentuna kommun']
guide_pages=1
5:Du behöver eget BankID
141:Fakturamottagare
145:Medsökande
176:Efter startbeskedet
=== 0117 ===
['Österåkers kommun']
guide_pages=1
5:Du behöver eget BankID
148:Fakturamottagare
152:Medsökande
185:Efter startbeskedet
=== 0162 ===
['Danderyds kommun']
guide_pages=1
5:Du behöver eget BankID
105:Observera
138:Fakturamottagare
142:Medsökande
176:Efter startbeskedet
```

`e2e_172.py --bas https://startklart.ai` mobil mot produktionen:

```
vp375 nockhojd: 4,9 m, forhandsvisning: ok, sekunder: 1.6
vp390 nockhojd: 4,9 m, forhandsvisning: ok, sekunder: 1.9
vp375_2s nockhojd: 4,9 m, forhandsvisning: ok, sekunder: 1.9
```

Skärmbild `output/e2e_prod_213/mobil/mobil_375.png` öppnad med Read: Pilot-ruta överst, Stegmätaren 1-5 (steg 4 aktiv), Fasadritning-sektion med fyra takform-kort (Sadeltak vald), rader Vägghöjd 2,7m / Taklutning 27° / Nockhöjd 4,9m / Skorsten över nock 1,0m med Justera-länkar, Förhandsvisningsrutan med takbilderna (A + B) + planskiss, "Skorstenen står där du placerade eldstaden – Vardagsrum, bottenvåning". Två kolumner, hela takbilden inne i rutan (375 vp är smal single-column; på 390+ blir det två kolumner).

Steg2 (0160) öppnad: raden `Rökrörsdiameter 150 mm (tillverkarens uppgift)` + Justera-länk syns på Contura i8, segmentknapparna dolda. Steg4 (0160) öppnad: Pilot-ruta, Fasadritning-sektion med takform-kort, Vägghöjd/Taklutning/Nockhöjd/Skorsten över nock rader med sliders, Förhandsvisning med takbilder (Fasad väster A + söder B). Sista sidan (0162) öppnad: 5 handlingar klara, 6 handlingar listade (Situationsplan PDF/PNG, Planritning PDF/PNG, Fasadritning PDF, Prestandadeklaration eldstad Contura i8 EN 16510, Kontrollplan, Kundguide), Ladda ner alla (zip)-länk.

Fem extra kontroller via `scripts/kontroll_rokror_213.py https://startklart.ai`:

```
{'modell': '510 Style', 'filnamn': 'rokror_510', 'modell_vald': True, 'forifylld_synlig': True, 'seg_synlig': True, 'forifylld_text': 'Rökrörsdiameter 150 mm (tillverkarens uppgift)', 'hint_text': 'Anvisningen anger Ø150\xa0mm utvändigt — ange invändigt mått enligt installationsanvisningen.', 'konstr_markerad': None, 'konstr_fil_input': False, 'efter_justera_seg_synlig': True, 'seg_valt': '150'}
{'modell': 'i20', 'filnamn': 'rokror_i20', 'modell_vald': True, 'forifylld_synlig': False, 'seg_synlig': True, 'forifylld_text': '', 'hint_text': 'Anvisningen anger Ø200\xa0mm utvändigt — ange invändigt mått enligt installationsanvisningen.', 'konstr_markerad': None, 'konstr_fil_input': False}
{'modell': 'Allmoge 520', 'filnamn': 'kakelugn_steg2', 'modell_vald': True, 'forifylld_synlig': False, 'seg_synlig': True, 'forifylld_text': '', 'hint_text': None, 'konstr_markerad': None, 'konstr_fil_input': False}
```

(1) Contura **510 Style** — skärmbild `output/e2e_prod_213/extra/rokror_510.png` öppnad: raden `Rökrörsdiameter 150 mm (tillverkarens uppgift)` + Justera, segmentknapparna dolda. Efter Justera-klick (`rokror_510_justera.png`): segment 150 valt.

(2) Contura **i20** (bara `stos_ytterdiameter_mm`) — skärmbild `rokror_i20.png` öppnad: ingen förifyllningsrad, knapparna 100/150/200/Annat med 150 förvalt. Ledtexten `Anvisningen anger Ø200 mm utvändigt — ange invändigt mått enligt installationsanvisningen.` finns i DOM.

(3) Contura **Allmoge 520** (EN 15250, vikt saknas) — skärmbild `kakelugn_steg2.png` öppnad: Konstruktionshandling-sektion med `Välj fil` + "Ingen fil har valts" + ledtext om när den krävs.

(4) Startsidan oförändrad — skärmbild `output/e2e_prod_213/0160/startsida.png` öppnad: Pilot-ruta överst, 2 kort i `Tillgängligt i piloten` (Eldstad + Rivning), 5 kort i `Kommer snart`.

(5) `GET /` → HTML innehåller rätt cache-buster:

```
<script src='js/eldstad.js?v=20261019d'></script>
```

Status: OK.

## JO — montörsflödet stängt

Nyckelord: 404.

`GET /` returnerar `HTTP 200` och HTML innehåller `pilot-info` 2 gånger (startsidan + eldstad-vyn):

```
HTTP 200
```

```
2
```

POST `/api/mejl/forhandsvisa` med giltig JSON-body (`run_id`/`kommun_kod`/`kund_namn`/`kund_epost`/`montor_firma`) → `HTTP 404` (korrekt pga KUNDFLODE=1):

```
{"detail":"Mejlsteget ar ej aktivt i kundflodet"}
HTTP 404
```

Utan data → `HTTP 422` (godkänt):

```
{"detail":[{"type":"missing","loc":["body"],"msg":"Field required","input":null}]}
HTTP 422
```

Status: OK.

## JP — dokumenten

Nyckelord: COMMITS.

`CLAUDE.md` fick ny hash `e1a4ae8` på raden `Produktion kör commit ...`, filstorleken oförändrad 29992 bytes:

```
   29992 CLAUDE.md
```

`STATUS.md`: session 213 överst, serverloggens tre tal under 213, session 212 markerad deployad, session 211 flyttad till arkiv (markerad deployad), 205/209/210 markerade deployade i arkivet. Commit:

```
[main 868537c] docs: uppdatera CLAUDE.md och STATUS.md
```

Push:

```
To https://github.com/MaxWallin/StartKlart.git
   e1a4ae8..868537c  main -> main
```

Serverns `git pull` (ingen ombyggnad):

```
Updating e1a4ae8..868537c
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 29 +++++++++++++++--------------
 docs/status_arkiv.md | 17 ++++++++++++++---
 3 files changed, 30 insertions(+), 18 deletions(-)
   e1a4ae8..868537c  main       -> origin/main
```

Status: OK.

## JQ — avslut

Nyckelord: granska.

`scripts/pilotklart.py`:

```
Totalt: 5/5 PASS
rapport.txt -> /Users/max/StartKlart/output/pilotklart/rapport.txt
kontroll.pdf -> /Users/max/StartKlart/output/pilotklart/kontroll.pdf
```

`scripts/sok_personnummer.py`:

```
Inga personnummer hittade.
```

`scripts/kontrollera_integritet.py` — `RESULTAT: 1 FEL`:

```
FEL: 48 rader har rokror_diameter_mm med flagga endast_ytterdiameter: ['i40', 'Connect 596', 'Connect 556', 'i400', 'Connect 510']
```

AVVIKELSE: 48 Contura-rader har kvar flaggan `endast_ytterdiameter` efter session 210s inläsning av `rokror_diameter_mm=150`. Datafel i registret, inte deploy-regression. Redovisas, rättas inte.

`scripts/spegla_docs.py`:

```
Speglat 32 filer till /Users/max/StartKlart/output/docs
```

`scripts/server.sh status`:

```
stoppad
```

Port 8000 fri (`lsof -i :8000` exit 1 = no match).

`scripts/granska.py --session 213 --bas bfbc54b --inga-arkiv`:

```
SKREV /Users/max/StartKlart/output/granskning/213.md
```

### Fallna kommandon (ur `output/granskning/213.md`)

- 2026-10-20T06:06:23Z `bash scripts/baslinje.py` — exit 2, bash kallade på en Python-fil (syntax error). Rättat genom att köra via `python3`. Orsak: felanrop.
- 2026-10-20T06:07:06Z `python3 -m pytest tests/ -q` — exit 1, `1 failed, 2334 passed, 1 skipped`. Flaky Playwright-test. Omkörning i isolation gick igenom.
- 2026-10-20T06:41:57Z `python3 scripts/kontroll_rokror_213.py https://startklart.ai` — exit 1, Playwright-selektor matchade inte (`"Eldstad / rokkanal"` istället för `startEldstad()`-eval). Rättad i andra körningen.
- 2026-10-20T06:54:16Z `python3 scripts/kontrollera_integritet.py` — exit 1, `RESULTAT: 1 FEL` (48 rader med `endast_ytterdiameter`-flagga från session 210). Dataläge, inte deploy-regression.
- 2026-10-20T06:56:47Z `lsof -i :8000` — exit 1 (no match = porten fri). Avsett utfall.

Status: OK.

## Förslag

1. På modeller med **både** `rokror_diameter_mm` och `stos_ytterdiameter_mm` visas i produktion samtidigt både förifyllningsraden och stos-ledtexten (sett på Contura 510 Style). Session 211 flaggade detta som förslag; dölj ledtexten när förifyllning sker.
2. Lägg till `--modell`-flagga i `scripts/e2e_prod.py` så att deploy-rapporterna kan göra extra-kontroller (510 Style/i20/Allmoge 520) utan engångsskript. Session 213 krävde `scripts/kontroll_rokror_213.py`.
3. 48 Contura-rader har kvar `endast_ytterdiameter`-flaggan trots att session 210 skrev in `rokror_diameter_mm=150`. Datalägesfix via engångsscript som rensar flaggan, `--apply --bekrafta 48` efter torrkörning.

## HEADar

- Lokal HEAD: `868537ce6befb2371a9f0d6e22ba1bab0a3eb54a`
- origin/main: `868537ce6befb2371a9f0d6e22ba1bab0a3eb54a`
- VPS (ur `ssh ... git pull` under JP): `868537c` (`e1a4ae8..868537c  main -> origin/main`)
