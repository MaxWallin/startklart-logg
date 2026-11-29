# CLAUDE.md — StartKlart

> **Syfte:** Arbetsregler som Claude Code läser varje session. Teknisk referens står i `docs/ref/`. För aktuellt projektläge, se STATUS.md.

## Översikt

AutoBygganmälan automatiserar bygganmälan/anmälan till svenska kommuner. Hämtar data från Lantmäteriet, genererar handlingspaket, agerar som ombud vid inlämning via fullmakt (BankID).

Pilot: StartKlart genererar handlingar, kundguide och zip. Fastighetsägaren lämnar in själv med eget BankID. StartKlart är inte ombud (OMBUDSMODELL=ingen). Efter piloten, när bolaget är bildat: StartKlart blir ombud via fullmakt (OMBUDSMODELL=startklart).

- **Backend:** Python 3.9+, FastAPI, uvicorn
- **Frontend:** Standalone HTML/JS, servad via FastAPI StaticFiles
- **Språk:** Svenska i UI/handlingar, engelska i kod

## Regler i produkten som inte får brytas

- Mejlets bilagor är exakt zip-filens medlemmar. Inget handlingspaket i eldstadsflödet.
- Mejlets och guidens fält, filer och länk till e-tjänsten kommer ur samma funktioner (`startklart/mejl/upload.py`). Saknade handlingar kommer ur `saknade_handlingar` och står lika på resultatsidan, i mejlet och i guiden. Tester ska falla om de går isär.
- Filnamn efter innehåll: `1_Situationsplan.pdf`, `2_Planritning.pdf`, `3_Prestandadeklaration_eldstad.pdf`, `4_Kontrollplan.pdf`.
- Kunden får alltid PDF. Uppladdade filer kontrolleras innan något skrivs till disk.
- Nyaste utgåvan av prestandadeklarationen väljs (EN 16510 före EN 13229 och EN 13240).
- Kundens namn och e-post lagras inte. Loggen har bara maskerad adress. Personnummer och värden ur förifyllda personfält lagras aldrig.
- `startklart/generators/kundguide_layout.py` ändras inte av Claude Code. Ändringar i layouten görs och testas i chatten och kopieras in med cp.
- Endast produkter med status `verifierad` används i handlingar. Skörd skriver aldrig till databasen. Konfidens höjs aldrig för att korta granskningskön.
- Filter och matchning i produktregistret använder `varumarke`, aldrig `tillverkare`. Matcha på (varumarke, modell, typ).
- `fieldDefId` och `pbl_id` gäller en kommun och återanvänds aldrig i en annan.
- Tester som bevisar en rättning bygger inte på påhittade dictar. Värdet kommer samma väg som i produkten.

## Kodkonventioner

**Claude Code får ALDRIG köra `--apply` eller något annat skrivande kommando mot produktions-DB/R2 om inte Max uttryckligen skrivit exakt det kommandot i aktuell prompt.** Gäller även efter sessionsåterupptagning eller sammanfattning — ett mål i en sammanfattning är inte ett godkännande. Skrivande skript kräver `--apply --bekrafta N` (N = antal planerade skrivningar). **Även buggfix + ny deploy kräver Maxs godkännande. Hittas en bugg under deploy/röktest: rapportera och föreslå — kör inte.**

- Ren ASCII i kod (inga å/ä/ö i strängar — använd unicode-escapes \u00e5 \u00e4 \u00f6)
- HTML-filen är UTF-8: visningstext (labels, rubriker, knappar, option-texter) ska ha korrekta å/ä/ö direkt
- Enkla citattecken (single quotes)
- Inga kommentarer i try/except-block
- Starta server: `python3 -m uvicorn startklart.server:app --reload`
- Stoppa server: `lsof -ti:8000 | xargs kill -9`

## Dokumentregler

- CLAUDE.md innehåller arbetsregler och det som gäller varje session. Högst 30 000 bytes (`tests/test_docs_storlek.py`).
- Teknisk referens står i `docs/ref/`. Ny eller ändrad modul beskrivs i den fil som hör till området, inte i CLAUDE.md.
- Läs de filer i `docs/ref/` som specifikationen anger, och den som rör koden du ska ändra, innan du ändrar.
- STATUS.md innehåller de tre senaste sessionerna, Nästa och Kända rester. Högst 20 000 bytes. När en ny session läggs till flyttas den äldsta till `docs/status_arkiv.md`, överst.
- Docs-commiten heter 'docs: uppdatera CLAUDE.md och STATUS.md' och omfattar även ändringar under `docs/`.

## Referensfiler

| Fil | Innehåll |
|-----|----------|
| `docs/ref/eldstad_mejl.md` | Eldstadsflödet, mejlleveransen och handlingarna |
| `docs/ref/kommuner_byggr.md` | Kommunkrav, ByggR-e-tjänsterna, åtgärdstyper och regelverk |
| `docs/ref/produktregister_dop.md` | Produktregistret, prestandadeklarationer (DoP) och produktdata |
| `docs/ref/lantmateriet.md` | Lantmäteriets API:er, GeoPackage, ortofoto och koordinatsystem |
| `docs/ref/frontend.md` | Designsystem och canvas-ritningar i webbgränssnittet |
| `docs/ref/tester.md` | Testfilerna och vad var och en täcker |
| `docs/ref/mappstruktur.md` | Mappar och filer i repot |

## Avslutsrapport

Varje session avslutas med en avslutsrapport. Den ska följa promptens rapportrad punkt för punkt, i samma ordning och med samma beteckningar (t.ex. A1, B2, C7).
- Rå utdata: kommandon, grep, SELECT, pytest-slutrad och HTTP-status återges ordagrant. Sammanfatta aldrig i stället för rå utdata.
- **Kodblock per beteckning:** Varje betecknings-sektion måste innehålla minst ett kodblock (``` ```) med rå utdata. Undantag: sektioner som innehåller "EJ KÖRD" eller "STOPP" — där räcker orsaken. Stop-hooken kontrollerar detta automatiskt och blockerar vid fel (exit 2).
- Varje punkt har exakt en status: OK, STOPP (orsak), EJ KÖRD (orsak) eller AVVIKELSE (förväntat vs faktiskt). Ingen punkt får utelämnas.
- Förväntade värden i prompten jämförs uttryckligen: "Förväntat X, fick Y".
- Testsiffror: pytest-slutraden och Playwright-slutraden redovisas separat.
- HEAD lokalt / origin / VPS redovisas alltid sist.
- Egna bedömningar (t.ex. "deploy kan vänta") är förslag och placeras under "Förslag", aldrig som beslut.
- Om en rapport blir ofullständig på grund av kontextgräns: skriv det uttryckligen och lista de punkter som saknas.
- **Loggkrav (aktiveras med `Loggkrav: ja` i prompten):** Alla råa körningsutdata i kodblock ska ha körts via `bash scripts/k.sh <kommando>` i sessionen. Hooken kontrollerar att ≥ 80 % av raderna i varje kodblock finns i `logs/k.log`.
- **Utloggningskrav (aktiveras med `Utloggningskrav: ja` i prompten):** Rapport måste innehålla ordet `Utloggad` och ett kodblock med reload-URL. Används när sessionen innefattat BankID-inloggning i ByggR.

## Sessionens slut

- Fråga aldrig om deploy. Deploy sker bara när prompten säger det ordagrant.
- Commit och push görs utan fråga, i den ordning specifikationen anger.
- Avslutsrapporten är sista meddelandet. Inga frågor. Idéer om nästa steg står under 'Förslag' i rapporten.
- Före rapporten stoppas lokal server och bakgrundsprocesser. Rapporten visar att port 8000 är fri.
- Inget arbete utöver specifikationen. Upptäckta fel redovisas, de rättas inte.
- Sist körs `python3 scripts/spegla_docs.py`.

## Proaktiva förbättringar

Claude föreslår självmant förbättringar av verktyg, arbetsflöde och skydd — Max ska inte behöva be om dem (plugins/MCP-servrar, hooks, tester, övervakning, säkerhetsspärrar, automatisering).
- När: en regel har brutits eller riskerar att brytas (→ teknisk spärr, t.ex. hook); ett manuellt steg upprepas ≥2 gånger (→ skript); ett fel upptäcks sent (→ test/övervakning); en punkt i "Nästa" saknar verktyg (→ föreslå verktyget).
- Hur: sist i svaret, max 3 punkter, prioriterade, en rad var med nytta + risk.
- Förslag är förslag — implementera inte utan Maxs godkännande. Regeln om `--apply` gäller oförändrat.
- Upprepa inte förslag som Max har avböjt.

## Playwright

**Playwright MCP** (`@playwright/mcp`) kör i Claude Code-sessionens tillåtna origins-lista.

**Starta session med Playwright:**
```
cd ~/startklart && pkill -f '@playwright/mcp'; pkill -f '.playwright/profil'; python3 scripts/bygg_playwright_config.py && { claude mcp remove playwright 2>/dev/null; claude mcp add playwright -- npx @playwright/mcp@latest --config config/playwright_mcp.json && claude --dangerously-skip-permissions; }
```
Lägg till --local efter bygg_playwright_config.py för localhost:8000.

**Hanterar origins:**
- Basfil: `config/playwright_origins_bas.txt` — en origin per rad, `#`-kommentarer tillåtna. Ny origin läggs till här (med källa och Maxs OK) — aldrig direkt i `config/playwright_mcp.json`.
- Kommunregister: `config/kommun_register.csv` — verifierade raders domäner inkluderas automatiskt.
- `scripts/bygg_playwright_config.py` läser bas + CSV och skriver `config/playwright_mcp.json`; kör alltid innan ny session.
- Aldrig wildcard-subdomäner i origins-listan.
- **`allowedOrigins` påverkar INTE redirects** (dokumenterat i @playwright/mcp README: *"does not affect redirects"*). Listan styr vilka origins browsern kan hämta resurser från — inte vilka URL:er den kan navigera till via redirect. Konsekvens för BankID: browsern följer redirect till grandid.com oavsett om domänen finns i listan, men utan den kan browsern inte ladda JS/CSS därifrån → sidan renderas ej.

**Python playwright** (`playwright.sync_api.sync_playwright`) används i produktionskod (`startklart/dop/browser.py`). Kräver Google Chrome installerat; starta med `channel='chrome'` på macOS 13 Ventura (Chromium stöds ej av Playwright på mac13). `playwright install chromium` misslyckas på mac13 — använd systembrowsern. Minimum 2 sekunder delay mellan sidanrop.

**Regler för webbskrapning:**
- Kontrollera `robots.txt` per domän; avbryt genast om path är `Disallow`
- Tillåt aldrig navigation till en origin utanför `_TILLVERKARE_PARAMS[tillverkare]['allowed_origins']`
- Fyll aldrig i personuppgifter, klicka aldrig på Skicka/Signera/Bekräfta/Spara utkast/Ladda upp
- **Fastighets- eller adresssökning i kommunala e-tjänster får endast göras med en rad i `config/testfastigheter.csv` för aktuell kommun. Saknas rad: fråga Max. Ny rad läggs till först efter Maxs OK.**
- **Värden i disabled/förifyllda personfält (personnummer, namn) lagras aldrig i selektor-filer, rapporter eller loggar. Spara bara fieldDefId, typ och disabled.**
- Kontrollera att nerladdad fil börjar med `%PDF` innan parsning
- Täck aldrig browser-backend-kod med nätverkstest — mocka `sync_playwright` i tester

## Hooks

**Stop-hook** (`scripts/hooks/kontrollera_rapport.py`): körs automatiskt när Claude Code avslutar en session. Läser JSON-payload från stdin (`{"transcript_path": "...", "stop_hook_active": false}` — Claude Codes faktiska kontrakt), öppnar JSONL-transkriptfilen, kontrollerar att sista assistant-turens text innehåller alla beteckningar från användarens rapportrad — men bara om texten innehåller ordet `avslutsrapport` (skiftlägesokänsligt). Avslutar med exit 2 (blockera) om något saknas. **Ny fr.o.m. session 80b:** kontrollerar även att varje betecknings-sektion innehåller ett kodblock (```) — undantag: sektioner med "EJ KÖRD" eller "STOPP". Vanliga svar utan "AVSLUTSRAPPORT"-rubrik passerar alltid (exit 0). **OBS: hooken laddas vid sessionsstart — ändringar träder i kraft först vid nästa session.**

**Loggkrav (F2, fr.o.m. session 84):** Om prompten innehåller raden `Loggkrav: ja` kontrollerar hooken att ≥ 80 % av raderna i varje kodblock i rapporten finns i `logs/k.log`. Syftet är att blockera fabricerat utdata — all rå körningsutdata ska ha loggats via `scripts/k.sh`. Env `STARTKLART_KLOG_PATH` åsidosätter loggfilssökvägen (används i tester).

**Utloggningskrav (F3, fr.o.m. session 84):** Om prompten innehåller raden `Utloggningskrav: ja` kontrollerar hooken att rapporten innehåller ordet `Utloggad` samt ett kodblock med reload-URL inom 500 tecken därefter. Syftet är att säkerställa att ByggR-sessionen (BankID) stängs ordentligt.

**Nyckelordskrav (G9, fr.o.m. session 84b):** Om prompten innehåller raden `Nyckelordskrav: ja` kontrollerar hooken två saker: (1) varje beteckning måste ha en egen rubrikrad i rapporten (en rad som börjar med beteckningen, t.ex. `## G1` eller `G1 —`); (2) om prompten har rader på formen `G1: pytest, test` (beteckning + kolon + nyckelord) måste minst ett av nyckelorden förekomma i den beteckningens sektion. Syftet är att säkerställa att varje punkt i rapporten verkligen behandlar rätt uppgift.

**Laddning:** Hooks laddas vid sessionsstart från `.claude/settings.json` — ändringar i filen kräver ny session för att träda i kraft.

**Tillfällig avstängning:** Ta bort hook-posten ur `"Stop"`-arrayen i `.claude/settings.json` och starta om sessionen. Det finns inget `"enabled": false`-fält — borttagning är enda sättet. Återställ posten och starta ny session för att aktivera igen.

**Konfiguration** (`.claude/settings.json`):
```json
{"hooks": {"Stop": [{"hooks": [{"type": "command", "command": "python3 scripts/hooks/kontrollera_rapport.py"}]}]}}
```

Ny obligatorisk nyckelord: lägg till i `_OBLIGATORISKA`-listan i hookskriptet. Tester: `tests/test_hook_rapport.py` (41 tester inkl. F4 loggkrav/utloggningskrav + G9 nyckelordskrav).

**Körloggare** (`scripts/k.sh`): bash-wrapper som loggar alla kommandon och deras utdata till `logs/k.log`. Används för att verifiera att kodblock i avslutsrapporten kommer från körda kommandon — inte fabricerat. `--ny` rensar loggen. `logs/` är ignorerad av git (via `*.log`). Användning: `bash scripts/k.sh [--ny] <kommando>` eller `bash scripts/k.sh --ny python3 -m pytest tests/ -q`.

**Pre-commit hook** (`scripts/hooks/pre_commit_personnummer.py`): blockerar commits med Luhn-giltiga personnummer i staged filer. Anropar `hitta_personnummer` från `scripts/sok_personnummer.py` — ingen egen regex. Whitelist: Skatteverkets testnummer (191212-1212, 194909-XXXX) + dokumenterade fiktiva nummer (198001010000). Personnumret loggas **aldrig** i klartext — stderr visar `fil:rad: ********-****`. Exit 0 = OK, exit 1 = träff (commit blockeras).

**Git hooks-sökväg:** `core.hooksPath = .githooks` (projektnivå, satt via `git config core.hooksPath .githooks`). `.githooks/pre-commit` anropar `pre_commit_personnummer.py`. Tester: `tests/test_pre_commit_personnummer.py` (6 tester).

**Personnummer-scanner** (`scripts/sok_personnummer.py`): skannar textfiler efter Luhn-giltiga personnummer. Exporterar `hitta_personnummer(text) -> list[(start,end)]`, `skanna_alla_filer()`, `skanna_git_sparade_filer()`, `_TEXT_SUFFIX`. Utesluter `.git/`, `output/`, `data/`, `node_modules/`, `.venv/`, `venv/`, `.playwright/`. Test: `tests/test_inga_personnummer.py` (1 test, kör mot alla git-sparade filer varje pytest-körning).

## Hemligheter

Alla API-nycklar i `.env` (lokal fil, ej i git). Laddas via `python-dotenv` i `startklart/config.py`. Se `.env.example` för vilka variabler som krävs. Variabler för Neon och R2 är valfria — appen startar utan dem, men `get_pool()` kastar `DatabaseUnavailable` och storage-backends faller tillbaka på lokal disk.

## Hosting

- **VPS:** Hetzner CX22, Helsinki, IP `89.167.47.25`, Ubuntu 24.04, Docker
- **Domän:** `startklart.ai` via Cloudflare ($80/år)
- **HTTPS:** Let's Encrypt certbot, auto-renewal; cert i `/etc/letsencrypt/live/startklart.ai/`
- **Nginx:** reverse proxy port 80/443 → `127.0.0.1:10000` (Docker container)
- **docker-compose.yml:** container bunden till `127.0.0.1:10000:10000` (ej publik port)
- **Credentials:** `LM_CLIENT_ID` och `LM_CLIENT_SECRET` i `/opt/startklart/docker-compose.yml` (ej i git)
- **E-post:** Cloudflare Email Routing `max@startklart.ai` → Hotmail
- **DNS:** A-records `@` och `www` → `89.167.47.25` (DNS only, ej Cloudflare proxy)
- **Deploy:**
  ```
  ssh root@89.167.47.25
  cd /opt/startklart
  git pull
  docker compose up -d --build
  docker compose exec <tjanst> python3 scripts/migrate.py
  ```
  Tjanstnamnet: kör `docker compose ps` på VPS:en för att se det. Migration **måste** köras manuellt efter deploy — appen kör dem aldrig automatiskt. Om migrationer saknas syns `ERROR: OKORDA MIGRATIONER` i startup-loggen och `GET /health` returnerar `"migrations": ["fil.sql"]`.
- **Säkerhet admin-routes:** `ADMIN_TOKEN` ska **inte** sättas i produktions-docker-compose.yml. `/admin`-routern registreras bara om ADMIN_TOKEN *och* inbox-mappen (`inbox/dop/`) existerar *och* `STORAGE_BACKEND=r2` — alla tre saknas på VPS:en. Om `ADMIN_TOKEN` är satt men `STORAGE_BACKEND != r2` loggas ett ERROR och `/admin`-routes registreras **inte** (godkännanden kräver R2 för atomisk DB+storage-transaktion). `ADMIN_ALLOW_LOCAL_BACKEND=1` kringgår r2-kravet — används **enbart i tester** (`tests/conftest.py` sätter det automatiskt). Granskning sker lokalt via `localhost:8000/admin_dop.html` där `inbox/` finns.
- **Starta server för granskning** (storage=r2, slumpat token):
  ```
  STORAGE_BACKEND=r2 ADMIN_TOKEN=$(openssl rand -hex 16) python3 -m uvicorn startklart.server:app --reload
  ```
  `STORAGE_BACKEND` sätts på kommandoraden — inte via `.env` — eftersom `load_dotenv()` (config.py rad 4) saknar `override=True` och inte kan åsidosätta ett shell-exporterat värde.
- **Diagnostik får aldrig skriva till produktions-DB eller R2.** Använd enbart läsanrop (SELECT, `storage.exists`) vid felsökning i produktion. Skriv aldrig diagnos-INSERT eller diagnos-PUT.
- **Loggfil vid granskning:** omdirigera stderr för att fånga traceback: `STORAGE_BACKEND=r2 ADMIN_TOKEN=... python3 -m uvicorn startklart.server:app --reload > /tmp/startklart.log 2>&1`
- **Felhantering i admin-routes:** `psycopg.OperationalError`, `psycopg_pool.PoolTimeout` och `DatabaseUnavailable` → 503; `psycopg.IntegrityError` → 409; `storage.put`-fel → 503. Använd hjälparna `_safe_db_query`, `_safe_db_execute`, `_safe_storage_put` i `admin.py` — lägg aldrig till råa try/except direkt i route-logiken.
- **Atomicitet vid godkännande:** INSERT produkt + INSERT dokument + `storage.put` körs i en enda psycopg-transaktion via `db.transaction()`. Om `storage.put` misslyckas rullas **båda** DB-insertarna tillbaka — varken produkt- eller dokumentrad blir kvar. Försök igen med samma sha256 ger 200 (inte 409). 409 gäller enbart nyckelkollision mellan **olika** dokument.
- **Produktion kör commit `136265a` sedan 2026-10-07 (session 99).** Testutskick till `info@startklart.ai` verifierat för Norrtälje (MARUM 8:32): `/health` 200 (`storage: r2`, `migrations: ok`), `/api/mejl/skicka` → `kopia_status=skickad`, mejl_utskick-rad = `skickad`, 5 bilagor (kundguide + 4 numrerade handlingar, utan handlingspaket.pdf), 1 223 434 bytes. Resultatsidan visar `4 handlingar klara`, Observera med `Fasadritning saknas — minst 2 fasadritningar (skala 1:100) som visar skorstenens placering och utformning` följt av `Valfritt: Prestandadeklaration skorsten saknas`, undertexten `Contura i8 · EN 16510 · 2025-10-15` under prestandadeklaration eldstad.
