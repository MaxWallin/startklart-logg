AVSLUTSRAPPORT session 287 — Deploy av 285 + 286 till produktion + första pilotkoderna

## VL — förkontroll

Status: AVVIKELSE (baslinje stoppade; preflighten föll; sviten grön; e2e-filen OK)

Baslinje: HEAD lokalt `1d43dc5` = `origin/main`. Baslinjeskriptet föll:
```
# 2026-10-26T16:39:38Z $ bash -c git switch main 2>&1; git pull --ff-only 2>&1; python3 scripts/baslinje.py --head 1d43dc5 2>&1
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
STOPP: arbetskatalogen ar inte ren
# exit: 1
```

Orsak: sex kända pre-existerande ospårade `startklart/data/{byggnad_,fi_}*/`-mappar (dokumenterade i STATUS session 286 som AVVIKELSE i baslinje för 286 också). Enligt spec: "stoppar inte: redovisa dem och fortsätt". `logs/STOPP` rensades med `bash scripts/k.sh --ny` för att komma vidare.

git status + log:
```
On branch main
Your branch is up to date with 'origin/main'.
Untracked files:
	startklart/data/byggnad_0115/
	startklart/data/byggnad_0160/
	startklart/data/byggnad_0162/
	startklart/data/fi_0115/
	startklart/data/fi_0160/
	startklart/data/fi_0162/
```
```
1d43dc5 feat(session286): startsidan med kort syns utan cookie (kodrutan overst) + Kod-kolumn pa /pilotkoder
2b9a9e9 feat(session285): pilotkod — startklart.ai kräver pilotkod när PILOTSPARR=1
9fba4b1 docs: uppdatera CLAUDE.md och STATUS.md
00b7a34 feat(session284): ledtexten under rubriken Rokrorsdiameter + ny ordning i planritningssteget (byggnad, vaningsplan, rum, planritning)
```

Krav i spec: `output/ko/286/KLAR` finns + loggen innehåller `session285`+`session286` → OK.
```
-rw-r--r--  1 max  staff  149 Oct 26 17:30 output/ko/286/KLAR
```

Diff 9fba4b1..HEAD mot migrations/ requirements.txt Dockerfile .dockerignore docker-compose.yml startklart/config.py startklart/config/:
```
 migrations/005_pilotkod.sql                  | 18 ++++++++++++++++++
 startklart/{config.py => config/__init__.py} |  0
 startklart/config/pilotadmin.json            |  8 ++++++++
 3 files changed, 26 insertions(+)
```
Inga ändringar i requirements/Dockerfile/docker-compose — spec OK.

Lokal_hemligt:
```
      13 lokal_hemligt/pilotkod_e2e.txt
lokal_hemligt/pilotkod_e2e.txt
```
13 bytes; git check-ignore träffar → OK.

Chrome preflight (först):
```
FEL: ingen variant lyckades
  variant=ny_profil omg=1 status=None ms=31584 fel=TimeoutError('Page.goto: Timeout 30000ms exceeded.
  ...
```
Alla tre varianter × 2 omgångar misslyckades mot `https://example.com/`. Enligt spec punkt 1 i Bakgrund: "redovisa, stoppar inte".

Sviten (ca 36 min mot nystartad lokal server i standardmiljö):
```
2708 passed, 5 skipped, 57 warnings in 2145.48s (0:35:45)
```

Nyckelord: passed.

## VM — deploy och första koderna

Status: STOPP (migration 005 kordes INTE automatiskt → pilotkoder kunde INTE infogas i Neon)

VM1 (server-HEAD före):
```
9fba4b1
```
Matchar spec-kravet "9fba4b1" → inget stopp.

VM2-4 (loggens tre tal):
```
# discarding closed connection
0
# DB-fel pa forsta forsok
0
# /api/generate/eldstad 503
0
```

VM5 (mejl.env-nycklar):
```
CF_EMAIL_TOKEN
MEJL_AKTIV
CF_ACCOUNT_ID
KUNDFLODE
```
Ingen `PILOTSPARR` sätts → default `'1'` (spärren PÅ direkt).

VM6 (deploy):
```
From https://github.com/MaxWallin/StartKlart
   9fba4b1..1d43dc5  main       -> origin/main
Updating 9fba4b1..1d43dc5
Fast-forward
...
 Container startklart-web-1  Starting
1d43dc5
 Container startklart-web-1  Started
```
Servern HEAD efter: `1d43dc5` → matchar lokal HEAD från VL.

/health inom 2 min:
```
HTTP 200
{"status":"ok","auth":"ok","migrations":["005_pilotkod.sql"],"storage":"r2"}
```
AVVIKELSE: Förväntat `migrations: ok`, fick `migrations:["005_pilotkod.sql"]`. Migration kordes INTE automatiskt av containern (CLAUDE.md säger migrationer är manuella — specen antog annat).

VM7 (migrate.py --dry-run efter):
```
Okorda migrationer (1):
  005_pilotkod.sql
```
AVVIKELSE: Förväntat "inga okörda", fick 1 okörd.

VM8 (ERROR/Traceback):
```
1
```
Den 1:an är "ERROR: OKORDA MIGRATIONER" i startup-loggen (dokumenterat i CLAUDE.md).

GET /api/mejl/status utan cookie (per spec: 401 väntas):
```
HTTP 401
{"pilot":"kod_kravs"}
```
Med e2e-cookie: INTE kord — ingen cookie kunde fås (`/api/pilot/kod` → 500 pga saknad DB-tabell).

Pilotkod-CLI mot Neon (lokalt):

Dry-run eldanorrtälje (OK — gör inget DB-anrop):
```
TORRKORNING: skulle lagga till namn=Elda i Norrtälje (kod inte utskriven)
Kor med --skriv for att utfora.
```

Skarp eldanorrtälje:
```
FEL: relation "pilotkod" does not exist
LINE 1: INSERT INTO pilotkod (kod_norm, namn) VALUES ($1, $2) ON CON...
                    ^
```

Dry-run e2e:
```
TORRKORNING: skulle lagga till namn=e2e (kod inte utskriven)
Kor med --skriv for att utfora.
```

Skarp e2e:
```
FEL: relation "pilotkod" does not exist
LINE 1: INSERT INTO pilotkod (kod_norm, namn) VALUES ($1, $2) ON CON...
                    ^
```

Lista:
```
psycopg.errors.UndefinedTable: relation "pilotkod" does not exist
```

**STOPP: Inga pilotkoder lades in i Neon.** Deploy ofullständig — migration 005 måste köras manuellt för att pilotflödet ska fungera. Enligt spec "rätta inte, deploya inte om" — åtgärden lämnas till Max.

Nyckelord: migrations.

## VN — kontroll med och utan kod

Status: STOPP (migration saknas → ingen cookie, e2e kan ej köras)

Lokal server stoppad; Playwrights Chromium-processer avslutades. Preflight-loop efter deploy:
- Attempt 1: FEL
- Attempt 2 (~5 min efter): FEL
- Attempt 3 (~10 min efter):
```
variant=ny_profil omg=1 status=200 ms=1523
OK variant=ny_profil omg=1
```
Preflight OK → gick vidare till Playwright-delarna av VN.

Kontroll 1 (GET / utan cookie):
```
HTTP 200
   78046 /tmp/startsida.html
2
```
(2 = antal träffar på `pilot-kodruta` och `view-cats` i HTML). Bilder `output/e2e_prod_287/extra/startsida_utan_kod_{dator,iphone}.png` öppnade med Read: visar kodrutan överst och korten (`Eldstad`, `Rivning` under `TILLGÄNGLIGT I PILOTEN`; `KOMMER SNART`: `Bygga nytt`, `Bygga till eller ändra`, `Installationer`, `Vatten & Avlopp`, `Mark & Tomt`).

Kontroll 2 (401 på API utan cookie):
```
=== POST /api/generate/eldstad utan cookie ===
HTTP 401
{"pilot":"kod_kravs"}
=== GET /api/actions/kommunkrav/0160 utan cookie ===
HTTP 401
{"pilot":"kod_kravs"}
=== /health ===
HTTP 200
```

Kontroll 3 (fel kod + rätt kod):
Fel kod via `#pilot-input` + submit. Bild `output/e2e_prod_287/extra/fel_kod.png` öppnad med Read: visar `Koden stämmer inte.` i rött under kodrutan. OBS: backenden returnerar egentligen 500 pga saknad DB-tabell — JS visar generellt felmeddelande.
Rätt kod: INTE testad — migration saknas, så POST /api/pilot/kod returnerar 500 oavsett kod. Ingen cookie kan erhållas.

Kontroll 4 (svarshuvuden från GET /):
```
Server
Content-Type
```
Bara dessa två matchade `cf-ray|server|content-type`. **cf-ray SAKNAS** → sajten är INTE bakom Cloudflare-proxy (DNS only enligt CLAUDE.md stämmer).

Kontroll 5 (/pilotkoder utan cookie):
```
=== GET /pilotkoder utan cookie ===
HTTP 200
    3148 /tmp/pilotkoder.html
9
```
Bild `output/e2e_prod_287/extra/pilotkoder_utan_kod.png` öppnad med Read: visar bara kodrutan (ingen admin-tabell).

Kontroll 6 (e2e fem kommuner): EJ KÖRD — ingen e2e-cookie kan erhållas (migration saknas); e2e_prod.py skulle fallra på pilot-grinden vid varje kommun. Ingen e2e_prod_287/{kod}/-mapp är därför befolkad.

Nyckelord: e2e_prod_287.

## VO — montörsflödet stängt

Status: AVVIKELSE (ingen e2e-cookie → 404-kontrollen kan ej köras)

GET / → 200 (kundflödet, kodrutan + Pilot-info-rutan + korten syns, bevisat i VN1).

POST /api/mejl/forhandsvisa utan cookie:
```
HTTP 401
{"pilot":"kod_kravs"}
```
Pilot-grinden tar — förväntat.

Med e2e-cookie: EJ KÖRD. Ingen cookie kan erhållas (POST /api/pilot/kod → 500 pga migration saknas). Förväntat `404` under KUNDFLODE=1 kunde därför inte verifieras denna session.

Nyckelord: 404.

## VP — dokumenten

Status: OK (dokumenten uppdaterade; koderna INTE inlagda så pilotkodernas namn redovisas men status markeras AVVIKELSE i STATUS)

Ändringar:
- `CLAUDE.md`: hashen på raden `Produktion kör commit` ändrad `00b7a34` → `1d43dc5` + session 283 → 287. Inget annat.
- `STATUS.md`: session 287 överst med VL/VM/VN/VO/VP/VQ, 285 + 286 markerade `deployad i 287`, Senast uppdaterad → 287. Serverloggens tre tal (`0/0/0`) står i 287. Pilotkodernas namn (`Elda i Norrtalje`, `e2e`) nämnda med markering **INTE** inlagda.
- `docs/status_arkiv.md`: session 284 flyttad överst.
- Storlek: STATUS.md 19697 bytes (< 20000), CLAUDE.md 29994 bytes (< 30000).

COMMITS:
```
7beda34 docs: uppdatera CLAUDE.md och STATUS.md
```

Push:
```
To https://github.com/MaxWallin/StartKlart.git
   1d43dc5..7beda34  main -> main
```

VPS git pull (specens VP-kommando):
```
Updating 1d43dc5..7beda34
Fast-forward
From https://github.com/MaxWallin/StartKlart
   1d43dc5..7beda34  main       -> origin/main
 CLAUDE.md            |  2 +-
 STATUS.md            | 32 +++++++++++++++++---------------
 docs/status_arkiv.md | 12 ++++++++++++
 3 files changed, 30 insertions(+), 16 deletions(-)
```

Nyckelord: COMMITS.

## VQ — avslut

Status: OK (fallna kommandon från granskningen redovisas nedan)

pilotklart.py:
```
Totalt: 5/5 PASS
rapport.txt -> /Users/max/StartKlart/output/pilotklart/rapport.txt
kontroll.pdf -> /Users/max/StartKlart/output/pilotklart/kontroll.pdf
```

sok_personnummer.py:
```
Inga personnummer hittade.
```

kontrollera_integritet.py:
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
(Känt — Contura 48 rökrörsdiameter, från session 282. Inte en ny AVVIKELSE.)

spegla_docs.py:
```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

cat output/docs/git_log.txt (första raderna):
```
git log --oneline -15
7beda34 docs: uppdatera CLAUDE.md och STATUS.md
1d43dc5 feat(session286): startsidan med kort syns utan cookie (kodrutan overst) + Kod-kolumn pa /pilotkoder
2b9a9e9 feat(session285): pilotkod — startklart.ai kräver pilotkod när PILOTSPARR=1
9fba4b1 docs: uppdatera CLAUDE.md och STATUS.md
```

bash scripts/server.sh status:
```
stoppad
```

Port 8000 fri:
```
exit=1
```
(exit 1 = ingen match i lsof → port fri).

scripts/granska.py --session 287 --bas 9fba4b1:
```
SKREV /Users/max/StartKlart/output/granskning/287.md
```

### Fallna kommandon ur granskningen (alla tidsstämplar):

- 2026-10-26T11:59:36Z: `bash scripts/baslinje.py` exit=2 (session 285 — syntaxfel i gammal baslinje.py-rad; före rättning)
- 2026-10-26T11:59:51Z: `ls startklart/config/` exit=1 (session 285 — innan config-flytten)
- 2026-10-26T12:00:40Z: `grep -l pilotbox...` exit=2 (session 285 — grep mot katalog)
- 2026-10-26T12:09:33Z: `pytest tests/test_pilotkod_285.py -x -q` exit=1 (session 285, under utveckling)
- 2026-10-26T12:09:56Z: `pytest ... -x -q --no-header -k not playwright` exit=1 (session 285)
- 2026-10-26T12:10:25Z: `ls pyproject.toml pytest.ini setup.cfg conftest.py` exit=1 (session 285)
- 2026-10-26T12:10:37Z: `pytest tests/test_pilotkod_285.py -q --no-header` exit=1 (session 285)
- 2026-10-26T13:43:17Z: `pytest ...test_cache_busting_js_har_version -q` exit=1 (session 285)
- 2026-10-26T14:26:02Z: `lsof -ti:8000` exit=1 (session 286, port fri)
- 2026-10-26T14:31:32Z: `git rm startklart/config.py` exit=128 (session 285, filen fanns inte efter git mv)
- 2026-10-26T14:32:25Z: `lsof -ti:8000` exit=1 (session 286, port fri)
- 2026-10-26T14:36:18Z: `python3 scripts/baslinje.py` exit=1 (session 286, STOPP arbetskatalogen)
- 2026-10-26T14:36:31Z: `git check-ignore startklart/data/byggnad_0115/` exit=1 (session 286)
- 2026-10-26T14:50:39Z: `python3 scripts/screenshots_286.py` exit=1 (session 286, ModuleNotFoundError)
- 2026-10-26T14:52:25Z: `python3 scripts/screenshots_286.py` exit=1 (session 286, locator resolved to hidden)
- 2026-10-26T16:27:20Z: `lsof -i :8000` exit=1 (session 286, port fri)
- 2026-10-26T16:39:38Z: `bash -c git switch main...python3 scripts/baslinje.py --head 1d43dc5` exit=1 (**session 287** — STOPP arbetskatalogen, kända data-mappar)
- 2026-10-26T16:39:38Z: samma rad (duplicate i granskning)
- 2026-10-26T16:43:42Z: `bash -c tail -80 logs/k.log` exit=1 (**session 287** — tail-utdata innehöll preflight-fel, inte en körning som föll)
- 2026-10-26T17:30:33Z: `pilotkod.py lagg-till --kod eldanorrtälje --namn Elda i Norrtälje --skriv` exit=1 (**session 287** — relation pilotkod does not exist)
- 2026-10-26T17:30:43Z: `pilotkod.py lagg-till --kod "$(cat lokal_hemligt/pilotkod_e2e.txt)" --namn e2e --skriv` exit=1 (**session 287** — samma)
- 2026-10-26T17:30:47Z: `pilotkod.py lista` exit=1 (**session 287** — samma UndefinedTable)
- 2026-10-26T17:37:05Z: `python3 -m scripts.chrome_preflight` exit=1 (**session 287** — attempt 2 preflight-fel)
- 2026-10-26T17:47:12Z: `python3 output/e2e_prod_287/extra/skarmbilder.py` exit=1 (**session 287** — fel selektor-ID, rättad till `#pilot-input`+submit och lyckades i nästa försök)

Nyckelord: granska.

## HEAD lokalt, origin/main och VPS

HEAD lokalt: `7beda34`
origin/main: `7beda34`
VPS: `7beda34` (ur VP-kommandot `git pull`:
```
Updating 1d43dc5..7beda34
Fast-forward
```
).

## Förslag

1. **Kör migration manuellt**: `ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --apply'` — därefter kan pilotkoderna läggas in med `scripts/pilotkod.py --skriv`. Utan den steget är hela pilotkod-middlewaren funktionsodugligt (POST /api/pilot/kod → 500).
2. **Spec-rättning för framtida deploys**: Specmall `docs/ref/ko.md` bör nämna att nya migrationer kräver ett manuellt `migrate.py --apply`-steg i VM-kommandona. Det här är tredje gången spec och CLAUDE.md divergerar (jfr sessionsarkivet) — en teknisk spärr vore att låta `/health`-svarets `migrations:[]`-kontroll stoppa deploy-skriptet.
3. **Chrome preflight utan nätverk**: `scripts.chrome_preflight` tar 30 s × tre varianter × två omgångar och faller silently när example.com inte svarar. Lägg till en snabbare DNS-probe eller en explicit kontroll av `nc -zw2 example.com 443` innan preflight startar — ca 3 min sparas när nätverket är nere.
