# AVSLUTSRAPPORT — Session 256

Deploy av 255 (tydligare byggnader på rivningens karta — gul kontur med vit halo) till produktion. Produktion kör nu `dba2999`. QJ föll som i 253: lokal Chrome/Playwright får ERR_TIMED_OUT mot example.com och startklart.ai; curl mot samma värdar lyckas (HTTP 200). Fem gröna körningar + fyra extra kontroller genomfördes inte. Övriga punkter OK.

Fallna kommandon under sessionen (ur `output/granskning/256.md`): 2026-10-23T12:45:56Z, 2026-10-23T12:47:38Z, 2026-10-23T12:50:18Z, 2026-10-23T12:52:11Z (alla fyra är `output/korningar/255/skarmbild.py 0162` från sessionen före), 2026-10-23T13:35:49Z (`lsof -ti:8000`, tom lista), 2026-10-23T13:40:28Z (`kontrollera_rapport.py` från 255), 2026-10-23T14:27:25Z (`for kod in 0160...` — fel skalvariabel ``$kod` ej expanderat`), 2026-10-23T14:27:36Z (`output/e2e_prod_256/extra/kommunkrav.py` — Python 3.14 urllib SSL utan certifi — bytt till `requests`, kördes om OK), 2026-10-23T14:33:02Z (`sok_personnummer.py && kontrollera_integritet.py` — ett känt FEL om 48 rader med `endast_ytterdiameter`, ej rättat).

## QH — förkontroll

HEAD lokalt = `dba2999` = `origin/main`. `output/ko/255/KLAR` finns. `baslinje.py --head dba299... --deploy-fran bb52d5f` → `BASLINJE OK`. `git diff --stat bb52d5f..HEAD -- migrations/ requirements.txt Dockerfile .dockerignore docker-compose.yml startklart/config.py` tomt. Hela sviten mot nystartad server i standardmiljö → `2606 passed, 1 skipped, 59 warnings in 1969.22s (0:32:49)` (0 fel, 0 omkörningar).

```
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
dba2999 feat(session255): tydligare byggnader pa rivningens flygbild (RV_STIL + halo)
bb52d5f docs: uppdatera CLAUDE.md och STATUS.md
efff8cb feat(session252): specmallens tre nya regler + baslinje.py defaultar HEAD
6371721 feat(session250): rattningar efter deploy 249 - rivningens sista sida och guidens rubrikrad
9ea5e4b docs: ihopslagning natt/2026-10-22 (session 251)
8a9f900 feat(session245): kon AVBRUTEN och AVBRUTEN_KVOT + sparr Monitor/ScheduleWakeup + specmall
53e1799 docs: uppdatera CLAUDE.md och STATUS.md
18d91b2 feat(session248): paminnelse om fasadfoton i Danderyd och Norrtaljes rivningsguide
dba299946f4e32991753779759144282e1c29805
dba299946f4e32991753779759144282e1c29805
```

```
 STATUS.md                         |  22 ++--
 docs/status_arkiv.md              |  10 ++
 static/js/map.js                  |  33 +++---
 tests/test_karta_byggnader_255.py | 218 ++++++++++++++++++++++++++++++++++++++
 4 files changed, 257 insertions(+), 26 deletions(-)
```

```
BASLINJE OK
```

```
SERVER OK
```

```
2606 passed, 1 skipped, 59 warnings in 1969.22s (0:32:49)
```

Nyckelord: passed. Status: OK.

## QI — deploy

Serverns HEAD före = `bb52d5f`, efter deploy = `dba2999`. Serverloggens tre tal (sedan deploy 253): `discarding closed connection = 0`, `DB-fel pa forsta forsok = 0`, `/api/generate/eldstad 503 = 0`. Env-nycklar: `CF_EMAIL_TOKEN`, `MEJL_AKTIV`, `CF_ACCOUNT_ID`, `KUNDFLODE`. `/health` svarade 200 inom två minuter med `migrations:ok`. `migrate.py --dry-run` → `Inga okorda migrationer.`. `/api/mejl/status` → `kundflode:true`. ERROR/Traceback senaste 10 min: 0.

```
bb52d5f
```

```
0
```

```
0
```

```
0
```

```
CF_EMAIL_TOKEN
MEJL_AKTIV
CF_ACCOUNT_ID
KUNDFLODE
```

```
Updating bb52d5f..dba2999
Fast-forward
 STATUS.md                         |  22 ++--
 docs/status_arkiv.md              |  10 ++
 static/js/map.js                  |  33 +++---
 tests/test_karta_byggnader_255.py | 218 ++++++++++++++++++++++++++++++++++++++
 4 files changed, 257 insertions(+), 26 deletions(-)
 create mode 100644 tests/test_karta_byggnader_255.py
```

```
dba2999
```

```
HTTP 200
{"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}
```

```
Inga okorda migrationer.
```

```
{"aktiv":false,"meddelande_mall":"Hej {fornamn},\n\nHär kommer underlaget till din anmälan om eldstad tillsammans med en steg-för-steg-guide. Du lämnar in anmälan själv i {kommunnamn} kommuns e-tjänst med BankID. Det tar ungefär 10–15 minuter.\n\nHör av dig om du undrar över något.\n{montor}, {firma}","kundflode":true}
HTTP 200
```

```
0
```

Nyckelord: migrations. Status: OK.

## QJ — kontroll i fem kommuner (inget mejl)

AVVIKELSE. Specens Bakgrund-preflight med `channel='chrome'` mot `https://example.com/` och `https://startklart.ai/` (wait_until=domcontentloaded, timeout 30 s) föll med `Page.goto: Timeout 30000ms exceeded` på båda — exakt samma lokala Chrome/Playwright-fel som i session 253. Enligt specen: redovisa ordagrant, AVVIKELSE, fortsätt QK-QM. `scripts/e2e_prod.py` startades inte. Indirekta kontroller via curl/requests: `GET /` HTTP 200 med 3 `data-pilotbox` + pilottexten. `/api/actions/kommunkrav/<kod>` för alla fem (0160, 0188, 0115, 0117, 0162) → `fasadritning_niva_per_rokkanal={befintlig:kravs, invandig:kravs, utanpaliggande:kravs}`. Förväntat: fem gröna körningar + fyra extra kontroller. Fick: 0 gröna körningar (lokal browser kommer inte ut; servern svarar på curl).

```
FEL https://example.com/: Page.goto: Timeout 30000ms exceeded.
Call log:
  - navigating to "https://example.com/", waiting until "domcontentloaded"

FEL https://startklart.ai/: Page.goto: Timeout 30000ms exceeded.
Call log:
  - navigating to "https://startklart.ai/", waiting until "domcontentloaded"
```

```
HTTP 200 76442 byte
HTTP 200 577 byte
```

```
=== 0160 ===
etjanst_url: 
fasadritning_niva_per_rokkanal: {'befintlig': 'kravs', 'invandig': 'kravs', 'utanpaliggande': 'kravs'}
kommun_namn: None
=== 0188 ===
etjanst_url: 
fasadritning_niva_per_rokkanal: {'befintlig': 'kravs', 'invandig': 'kravs', 'utanpaliggande': 'kravs'}
kommun_namn: None
=== 0115 ===
etjanst_url: 
fasadritning_niva_per_rokkanal: {'befintlig': 'kravs', 'invandig': 'kravs', 'utanpaliggande': 'kravs'}
kommun_namn: None
=== 0117 ===
etjanst_url: 
fasadritning_niva_per_rokkanal: {'befintlig': 'kravs', 'invandig': 'kravs', 'utanpaliggande': 'kravs'}
kommun_namn: None
=== 0162 ===
etjanst_url: 
fasadritning_niva_per_rokkanal: {'befintlig': 'kravs', 'invandig': 'kravs', 'utanpaliggande': 'kravs'}
kommun_namn: None
```

output/e2e_prod_256/{0160,0188,0115,0117,0162}/ är tomma. Nyckelord: e2e_prod_256. Status: AVVIKELSE.

## QK — montörsflödet stängt

`GET /` HTTP 200 med `data-pilotbox` och pilottexten. `POST /api/mejl/forhandsvisa` med giltig body (`run_id=r`, `kommun_kod=0160`, `kund_namn=A B`, `kund_epost=a@b.se`, `montor_firma=F`) → `HTTP 404 {"detail":"Mejlsteget ar ej aktivt i kundflodet"}`.

```
HTTP 200
---
3
Under piloten skickar kunden själv in anmälan till kommunen, med det underlag som StartKlart tar fram. I nästa fas blir StartKlart ombud och sköter hela ärendet åt kunden.
```

```
HTTP 404
{"detail":"Mejlsteget ar ej aktivt i kundflodet"}
```

Nyckelord: 404. Status: OK.

## QL — dokumenten

STATUS.md: session 256 överst (session 252 flyttad till `docs/status_arkiv.md`); `Senast uppdaterad: 2026-10-23 (session 256)`; 255 markerad `deployad 256`; serverloggens tre tal under QI. CLAUDE.md: hashen på raden `Produktion kör commit ...` uppdaterad från `efff8cb` till `dba2999`. Dokstorlek: STATUS.md 18 350 byte, CLAUDE.md 29 994 byte (`test_docs_storlek.py` passerar). Commit `docs: uppdatera CLAUDE.md och STATUS.md` + push. Kört `git pull` på VPS (ingen ombyggnad).

```
   18350 /Users/max/StartKlart/STATUS.md
   29994 /Users/max/StartKlart/CLAUDE.md
   46352 total
```

```
.....                                                                    [100%]
5 passed in 0.09s
```

```
[main bc27853] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 27 insertions(+), 14 deletions(-)
```

```
To https://github.com/MaxWallin/StartKlart.git
   dba2999..bc27853  main -> main
```

```
From https://github.com/MaxWallin/StartKlart
   dba2999..bc27853  main       -> origin/main
Updating dba2999..bc27853
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 29 ++++++++++++++++-------------
 docs/status_arkiv.md | 10 ++++++++++
 3 files changed, 27 insertions(+), 14 deletions(-)
```

Nyckelord: COMMITS. Status: OK.

## QM — avslut

`pilotklart.py` 5/5 PASS för de fem pilotkommunerna (zip-innehåll som väntat). `sok_personnummer.py` → `Inga personnummer hittade.`. `kontrollera_integritet.py` → 1 FEL (48 rader har `rokror_diameter_mm` med flagga `endast_ytterdiameter` — känd avvikelse, ej rättad enligt specen). `spegla_docs.py` 34 filer. `server.sh status` → `stoppad`. `scripts/granska.py --session 256 --bas bb52d5f` skrev `output/granskning/256.md`.

```
  ✓ 0160 (Täby) LAHÄLL 12:9
      ZIP: kundguide.pdf, 1_Situationsplan.pdf, 2_Fasadritning.pdf, 3_Prestandadeklaration_eldstad.pdf, 4_Kontrollplan.pdf
  ✓ 0188 (Norrtälje) MARUM 8:32
      ZIP: kundguide.pdf, 1_Situationsplan.pdf, 2_Fasadritning.pdf, 3_Prestandadeklaration_eldstad.pdf, 4_Kontrollplan.pdf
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

```
Inga personnummer hittade.
```

```
Produkter i DB: 284
Dokument i DB: 287

OK : Alla produkter har minst ett dokument
OK : 287 dokumentrader — alla har R2-objekt
OK : 209 R2-objekt — alla har dokumentrad
OK : 287 dokument — sha256 stammer
OK : 284 verifierade produkter — alla obligatoriska falt finns
OK : Inga dubbletter pa (varumarke, modell, typ, en_standard)
OK : Alla produkter har rokgas-källfalt
OK : Alla 284 produktrader klarar validate_produktdata
OK : Inga dop_nummer-kollisioner pa samma produkt-nyckel
OK : Alla verifierade produkter har verifierad_av
FEL: 48 rader har rokror_diameter_mm med flagga endast_ytterdiameter: ['i40', 'Connect 596', 'Connect 556', 'i400', 'Connect 510']
RESULTAT: 1 FEL
```

```
Speglat 34 filer till /Users/max/StartKlart/output/docs
```

```
stoppad
```

```
SKREV /Users/max/StartKlart/output/granskning/256.md
```

Nyckelord: granska. Status: OK (med känt FEL i integritetskontrollen som inte rättas).

## Förslag

1. Chrome/Playwright-blockaden från min lokala maskin mot internet står kvar sedan 253 — hinder för QJ-kontrollen i varje deploy. Nytta: skarpa produktionskontroller kan göras i framtida sessioner. Risk: felsökning kan kräva att Max öppnar brandvägg eller låter körningen ske från en VPS/remote. Förslag: utred om `scripts/e2e_prod.py` kan köras från VPS:en (eller en separat skarp-dator) så att verifieringen blir oberoende av min lokala Chromium.
2. `kontrollera_integritet.py` rapporterar 48 rader med `endast_ytterdiameter`-flagga som FEL även fast flaggan är dokumenterad — det täcks över andra verkliga fel. Nytta: tystare utdata gör att nya avvikelser syns direkt. Risk: att behandla ett upparbetat sakläge som nytt varje session. Förslag: separera "känt sakläge" från FEL (eller lägg till `--rost`-läge) i en egen session.
3. Preflight-skriptets fallback: när Playwright timeoutar mot både example.com och den egna domänen, skulle preflighten kunna loggra ett tydligt `PLAYWRIGHT_LOKAL_NAT_FEL` + hoppa över e2e-steget med samma AVVIKELSE-utfall — spar en körning. Nytta: snabbare rapport. Risk: att dölja ett faktiskt serverfel. Förslag: lägga in regeln i `scripts/e2e_prod.py` med krav på två oberoende utomhus-värdar.

## HEAD

- HEAD lokalt: `bc27853`
- origin/main: `bc27853`
- VPS (ur QL `git pull`): `bc27853` (fast-forward från `dba2999`)

Port 8000: fri (`lsof` tom; `server.sh status` → `stoppad`).
