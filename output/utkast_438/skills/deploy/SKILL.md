---
name: deploy
description: Ladda när sessionen rör hosting (VPS Hetzner), docker-compose, nginx, cert, admin-routes, Neon/R2, migrate, diagnostik mot produktion, nödbroms kundflödet, eller deploy via kön (DEPLOY_GODKAND). Innehåller hela "## Hosting"-avsnittet ordagrant ur tidigare CLAUDE.md.
---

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
- **Produktion kör commit `12d20b3` sedan 2026-11-06 (session 428)** med `KUNDFLODE=1` i `/opt/startklart-secrets/mejl.env`. Ingen migration.
- Specmall: `docs/ref/ko.md`.
- **Nödbroms kundflödet** (`KUNDFLODE=0` utan rebuild): `ssh root@89.167.47.25 "sed -i 's/^KUNDFLODE=1/KUNDFLODE=0/' /opt/startklart-secrets/mejl.env && cd /opt/startklart && docker compose up -d"`.
- **Deploy via kön:** prompt med `_FORBJUDET`-ord kräver `output/ko/<NNN>/DEPLOY_GODKAND`. Filen skrivs bara av chatten efter Max `Godkänns`, aldrig av nattchatten; hooken blockerar Write/Edit/Bash på filnamnet. Format: `docs/ref/ko.md`.
