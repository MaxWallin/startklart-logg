# AVSLUTSRAPPORT — Session 175

Rapportrad: DV, DW, DX

## DV — serverns loggar

VPS HEAD short:
```
8df323d
```

POST-rader (urval, kl 12:01 UTC visar 503 Service Unavailable, 11:50/11:52 var session 174 Load failed med 400 Bad Request):
```
web-1  | 2026-10-17T11:53:26.214604157Z INFO:     172.18.0.1:43556 - "POST /api/generate/eldstad HTTP/1.0" 200 OK
web-1  | 2026-10-17T11:53:26.217473869Z INFO:     172.18.0.1:43544 - "POST /api/actions/resolve HTTP/1.0" 200 OK
web-1  | 2026-10-17T12:01:41.638957144Z INFO:     172.18.0.1:54074 - "POST /api/generate/eldstad HTTP/1.0" 503 Service Unavailable
web-1  | 2026-10-17T12:01:41.836033573Z INFO:     172.18.0.1:54084 - "POST /api/actions/resolve HTTP/1.0" 200 OK
```

Felrader (urval; inget PoolTimeout, inget OperationalError, inget Traceback — endast psycopg.pool `discarding closed connection`):
```
web-1  | 2026-10-17T11:49:16.506125966Z WARNING:     psycopg.pool - discarding closed connection: <psycopg.Connection [BAD] at 0x705837fc7e80>
web-1  | 2026-10-17T11:49:16.506362103Z WARNING:     startklart.routes.produkter - DB-fel pa forsta forsok, provar en gang till
web-1  | 2026-10-17T12:01:41.637039348Z WARNING:     psycopg.pool - discarding closed connection: <psycopg.Connection [BAD] at 0x70583f27f6d0>
web-1  | 2026-10-17T12:01:41.638957144Z INFO:     172.18.0.1:54074 - "POST /api/generate/eldstad HTTP/1.0" 503 Service Unavailable
```

Observationer: generate-anropen i serien 11:23 och 11:41 var tre narliggande (overlapp bara i sek 11:23:38 — tre inom 0,01 s som fick 200). Kl 12:01:41 kom ett ensamt generate-anrop utan samtidig trafik → 503. Mattnad i poolen `max_size=5` kan darfor inte vara orsaken. Ingen rad med `pooltimeout` eller `operationalerror` tandes. "Discarding closed connection" betyder att en kall anslutning togs ur poolen och ersattes — om ersattningen (eller konvertering av `OperationalError` till `DatabaseUnavailable` via `_convert_conn_error`) foll, triggades 503.

Status: OK.

## DW — kod och Neon

`startklart/db.py` radreferenser (grep -n):
```
14:_POOL_TIMEOUT = 8.0
15:_POOL_RETRY_WAIT = 1.5
16:READ_TIMEOUT = 3.0
34:    _pool = ConnectionPool(
36:        min_size=0,
37:        max_size=5,
39:        timeout=_POOL_TIMEOUT,
54:def _pool_connection(timeout=None):
58:    t = _POOL_TIMEOUT if timeout is None else timeout
62:        if timeout is not None:
```

`startklart/routes/eldstad.py` radreferenser (grep -n):
```
28:from ..db import query as _db_query, DatabaseUnavailable, READ_TIMEOUT
276:def _db_503():
277:    raise HTTPException(status_code=503,
402:                prod_rows = _db_query(
407:                    timeout=READ_TIMEOUT,
419:                syskon_rows = _db_query(
424:                    timeout=READ_TIMEOUT,
472:                dok_rows = _db_query(
475:                    timeout=READ_TIMEOUT,
```

Hur lange halls en poolanslutning: varje _db_query oppnar en kort anslutning, kor en SELECT, stanger den — ingen anslutning halls over hela generate-anropet. `_pool_connection(timeout=3.0)` ger pool-timeout 3 s och **ingen retry** (`if timeout is not None: raise`). Samtidighet: tre _db_query sekventiellt + ev fasad_forhandsvisning samtidigt pa annan request = max 2-3 anvanda samtidigt. Pool `max_size=5` racker val; mattnad otroligt.

Neon kall anslut + 3x SELECT 1 fran Mac:
```
ANSLUT_MS=939.1
SELECT1_1_MS=65.0
SELECT1_2_MS=26.6
SELECT1_3_MS=26.0
```

Kall anslutning tog 939 ms (Neon stod pausad); varma 26-65 ms. Fyra Neon-pausar + 3 s timeout for en nyoppning fran poolen ar inte uppenbart problematisk, men i kombination med att en pool-anslutning precis slangdes som kall kan nyoppningens tid plus eventuell andra fel ha overskridit 3 s.

`scripts/e2e_prod.py` kommandot fol i Playwrights overgang steg 1→2 (`#eldp2` syntes aldrig inom 60 s, 123 x hidden) — testet natte aldrig generate och ger inget bevis om DB-tillstandet. Tidsstampel: 2026-10-17T12:09:45Z.

Status: OK (reservation: e2e_prod avgjorde inte generate-steget).

## DX — slutsats och avslut

Orsak (med belagg ur DV/DW): sannolikt att en kall/killad anslutning togs ur poolen (`WARNING psycopg.pool - discarding closed connection` kl 12:01:41.637), varefter eldstads-routern — som kor `_db_query(..., timeout=READ_TIMEOUT=3.0)` **utan retry** — triggade `DatabaseUnavailable` och `_db_503()` returnerade `503 "Databasen svarar inte"`. Samma monster kl 11:49:16 traffade produkter-routern, som dock har retry ("DB-fel pa forsta forsok, provar en gang till") och lyckades. Kopplingen till session 174 (`Load failed` iPhone Safari): 174:s produkter-anrop retriades och lyckades, men bakslaget ser likadant ut — Neon slanger idle-anslutningar sa att nasta anvandning av en pool-cached conn ger `OperationalError`/`InterfaceError`. Alternativ hypotes (natverksavbrott mellan iPhone och server) stods inte av serverloggen den 12:01 (503 kom pa en lugn minut).

Fallna kommandon (fran granska 175.md): 2026-10-17T12:09:45Z (e2e_prod.py Playwright-timeout, redovisat under DW), 2026-10-17T12:11:16Z (`lsof -i :8000` returnerade exit 1 — port fri, inget att skriva ut, forvantat).

STATUS.md kort rad om 175 overst committad (3c27719), session 171 → `docs/status_arkiv.md`. docs-commit + push klara. `scripts/spegla_docs.py` kord. `python3 scripts/granska.py --session 175 --bas 0b68a25` kord (SKREV output/granskning/175.md). Lokal server stoppad; port 8000 fri. Status: OK.

## HEAD lokalt, origin/main och VPS

HEAD lokalt:
```
3c27719fdd732645b87d570520b0265a263b510f
```
origin/main:
```
3c27719fdd732645b87d570520b0265a263b510f
```
VPS (short):
```
8df323d
```

## Forslag
1. Lat /api/generate/eldstad retra pa `DatabaseUnavailable` en gang med nyoppnad anslutning (motsvarande produkter-routerns monster), eller hoj `timeout` for READ_TIMEOUT fran 3 s till 8 s. Nytta: eliminerar 503 nar en killad conn tas ur poolen. Risk: 8 s innan 503 blir langre vantan vid akut Neon-haveri.
2. Satt `max_lifetime` och `max_idle` pa `ConnectionPool` (t.ex. 300 s respektive 60 s) sa att pausade Neon-anslutningar inte lamnas i poolen. Nytta: `discarding closed connection` upphor. Risk: fler anslutningar oppnas, men min_size=0 → ingen baseline-last.
3. TCP keepalive i psycopg kwargs (`'keepalives': 1, 'keepalives_idle': 30, 'keepalives_interval': 10, 'keepalives_count': 3`). Nytta: killade anslutningar upptacks tidigt. Risk: liten.
