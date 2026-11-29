# Avslutsrapport session 477

Spec: `output/spec/477_tokenmanager_las.md` (2390 bytes).

## VS — baslinje

Status: OK. Nyckelord: BASLINJE.

HEAD lokalt och origin/main samma, bada `94c7e5640fb6fcc74b604f713330ce1ea48738c7` (alla 40 tecken).

```
$ bash scripts/k.sh git rev-parse HEAD
94c7e5640fb6fcc74b604f713330ce1ea48738c7
$ bash scripts/k.sh git rev-parse origin/main
94c7e5640fb6fcc74b604f713330ce1ea48738c7
```

`TokenManager` (startklart/api/__init__.py:19-50):
- `__init__` (20-23): `_token=None`, `_expires_at=0`, `_scope=_berakna_scope()`.
- `get_token(_orsak='cache')` (25-42): lase `_token`/`_expires_at`, vid utgang `requests.post(TOKEN_URL, ...)` + skriver `_token`/`_expires_at`.
- `invalidate(_orsak='manuell')` (44-47): skriver `_token=None`, `_expires_at=0`.
- `auth_header()` (49-50): returnerar `{'Authorization': 'Bearer ' + self.get_token()}`.

`_pre_validate_token` i `startklart/api/lantmateriet.py:305-321`, anropas fran `read_ortofoto_mosaic:334`.

401-vagar som anropar `invalidate` + retry:

```
$ bash scripts/k.sh grep -n 'invalidate\|_pre_validate_token' startklart/api/lantmateriet.py
15:from . import token_manager, SSL_VERIFY
56:        h = token_manager.auth_header()
60:            token_manager.invalidate(_orsak='http_401')
66:        h = token_manager.auth_header()
76:            token_manager.invalidate()
287:        headers = token_manager.auth_header()
299:                token_manager.invalidate(_orsak='gdal_401')
307:            headers = token_manager.auth_header()
319:                token_manager.invalidate(_orsak='gdal_401')
336:            headers = token_manager.auth_header()
366:                            token_manager.invalidate(_orsak='gdal_401')
```

Fem 401-vagar: `_get` (56-62, orsak `http_401`), `_get_bytes` (65-82), `read_ortofoto` (287-300, orsak `gdal_401`), `_pre_validate_token` (307-319, orsak `gdal_401`), `read_ortofoto_mosaic` (336-366, orsak `gdal_401`).

Delade objekt mellan generator-tradar (sok med `global _` + lazy-init):

```
$ bash scripts/k.sh grep -rn 'global _' startklart/ | head
startklart/generators/fasadritning.py:36:    global _FONT_LADDAD
startklart/rules/nvi3000.py:13:    global _CACHE
startklart/storage.py:45:    global _r2_client
startklart/cache_fastighet.py:21:    global _KLOCKA
startklart/db.py:24:    global _pool
```

Tolkning:
- `token_manager` (api/__init__.py:53) — mal for VT (tva parallella 401 ogiltigforklarar varandra).
- `_pool` (db.py:12) — lazy-init race vid startup; `ConnectionPool` sjalv ar tradsaker.
- `_r2_client` (storage.py:11) — lazy-init race vid startup.
- `_CACHE` i `cache_fastighet.py` — redan skyddad av `_LOCK = threading.Lock()`.
- `_CACHE` i `rules/nvi3000.py` — idempotent regel-las, benign race.
- `_FONT_LADDAD` i `fasadritning.py:36` — idempotent fontladdning, benign.
- `_KLOCKA` i `cache_fastighet.py` — testhjalpare, inte heta vagen.
- `os.environ['GDAL_HTTP_UNSAFESSL']`/`GDAL_HTTP_HEADERS` (lantmateriet.py:286-289,335-338) — bada tradar skriver `YES`/samma giltiga `Authorization: Bearer <token>`-strang fran `TokenManager`; benign.

## VT — rattning

Status: OK. Nyckelord: Lock.

(1) `startklart/api/__init__.py`:
- `import threading` tillagd.
- `__init__` far `self._lock = threading.Lock()` och `self._tls = threading.local()` (per-instans TLS, undviker lackage mellan tester och mellan olika TokenManager-instanser).
- `get_token` sveper hela kroppen i `with self._lock:`; efter att cachad eller nymintad token ar klar satter `self._tls.last_token = self._token`.
- `invalidate` sveper i `with self._lock:` och lase `senast = getattr(self._tls, 'last_token', None)`. Om `senast is not None and self._token != senast` -> logga `[token] invalidate hoppad orsak=<x>` och return utan rensning. Annars rensar som forr. Signaturen `invalidate(_orsak='manuell')` oforandrad -> inga anropssatter i `lantmateriet.py` behover andras. Monkeypatchen i `tests/test_token_och_401.py` (lambda `_orsak`) fortsatter fungera.

(2) `startklart/db.py`:
- `import threading` tillagd. `_pool_lock = threading.Lock()` pa modulniva.
- `get_pool` double-checked: `if _pool is not None: return _pool` fore lasen; `with _pool_lock:` + ny kontroll innan `ConnectionPool(...)` skapas.

(3) `startklart/storage.py`:
- `import threading` tillagd. `_r2_lock = threading.Lock()` pa modulniva.
- `_r2` double-checked innan `boto3.client(...)`.

Inga andra beteenden andrade. Payload och e-tjanstfalt oforandrade. Inga anrop mot Lantmateriet i produktion.

Diff --stat:

```
 STATUS.md                             |  18 ++---
 docs/status_arkiv.md                  |   8 ++
 startklart/api/__init__.py            |  52 ++++++++-----
 startklart/db.py                      |  53 +++++++------
 startklart/storage.py                 |  10 ++-
 tests/test_tokenmanager_tradar_477.py | 142 ++++++++++++++++++++++++++++++++++
 6 files changed, 229 insertions(+), 54 deletions(-)
```

## VU — tester, avslut

Status: OK. Nyckelord: granska.

Nytt `tests/test_tokenmanager_tradar_477.py` (4 tester):
- `test_atta_tradar_tom_cache_ger_ett_anrop`: `threading.Barrier(8)`, 8 tradar startar `tm.get_token()` samtidigt fran tom cache. Mockad `requests.post` raknar anrop. Krav: exakt 1 anrop, alla 8 ser samma token.
- `test_atta_tradar_401_samtidigt_ger_en_fornyelse`: seed `tm._token='t_gammal'` via initial `tm.get_token()`, sedan 8 tradar `auth_header` (fyller `self._tls.last_token = 't_gammal'` per trad), barrier, `tm.invalidate(_orsak='test_401')`, `tm.get_token()`. Krav: `anrop['n'] - 1 == 1` (exakt 1 fornyelse), `tm._token == 't_ny'`, alla ser `t_ny`.
- `test_invalidate_rensar_nar_ingen_tls_finns`: direkt `tm._token='aktiv'`, i en ny trad `tm.invalidate()`. TLS tom -> rensar som forr (bakatkompatibelt).
- `test_invalidate_hoppar_over_nar_tls_stal`: `_tls.last_token='t1'` men `tm._token='t2'`. `tm.invalidate()` hoppar over.

Testkorning lokal server KUNDFLODE=1 av `test_tokenmanager_tradar_477 + test_samtidighet_476 + test_token_och_401 + test_token_scope + test_lm_resilience + test_docs_storlek` (xdist loadfile som svit.sh):

```
$ bash scripts/k.sh bash scripts/server.sh start KUNDFLODE=1
SERVER OK
$ bash scripts/k.sh bash scripts/server.sh status
igang 5371
$ bash scripts/k.sh curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:8000/health
200
$ bash scripts/k.sh python3 -m pytest tests/test_tokenmanager_tradar_477.py tests/test_samtidighet_476.py tests/test_token_och_401.py tests/test_token_scope.py tests/test_lm_resilience.py tests/test_docs_storlek.py -q -rs -n 4 --dist=loadfile
............................                                             [100%]
28 passed in 15.13s
```

pytest-slutrad: `28 passed in 15.13s`. 0 failed, 0 skipped, inga nya skipped. Playwright: EJ KORD (inget Playwright-test i omfattningen).

Commit+push:

```
$ bash scripts/k.sh git commit -m '477: tradsaker TokenManager ...'
[main 3d8de89] 477: tradsaker TokenManager med lock + TLS-token, lazy-init las i db/storage
 6 files changed, 229 insertions(+), 54 deletions(-)
 create mode 100644 tests/test_tokenmanager_tradar_477.py
$ bash scripts/k.sh git push origin main
   94c7e56..3d8de89  main -> main
```

Spegla docs:

```
$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

Server stoppad:

```
$ bash scripts/k.sh bash scripts/server.sh status
stoppad
```

granska.py:

```
$ bash scripts/k.sh python3 scripts/granska.py --session 477 --bas 94c7e5640fb6fcc74b604f713330ce1ea48738c7
SKREV /Users/max/StartKlart/output/granskning/477.md
```

Fallna kommandon i granskningen: 6 st pytest-korningar innan jag bytte till `-n 4 --dist=loadfile`. Alla pekar pa samma pre-existerande testinteraktion: `test_token_scope.py::test_begaran_innehaller_scope` kor `importlib.reload(api_mod)`, vilket skapar en ny `token_manager`-singleton i `startklart.api` medan `startklart.api.lantmateriet` behaller den gamla; i efterfoljande `test_lm_resilience.py::test_get_bytes_401_invalidates_and_retries` patchas sedan `invalidate` pa den nya instansen men `_get_bytes` anropar den gamla -> `Called 0 times`. Verifierat att failen ar pre-existerande genom `git stash` + omkorning. Inte orsakad av 477.

STATUS.md: 16192 bytes (under 20000). Session 473 flyttad till `docs/status_arkiv.md` overst. 'Senast uppdaterad: 2026-11-10 (session 477)' uppdaterad.

## Forslag

- Testinteraktionen mellan `test_token_scope.py::test_begaran_innehaller_scope` och `test_lm_resilience.py::test_get_bytes_401_invalidates_and_retries` ar en reell testmiljo-bugg (reload bryter `lantmateriet.token_manager`-bindningen). svit.sh:s `-n 4 --dist=loadfile` dolja den eftersom filerna hamnar i olika workers. Pa en lokal sekventiell korning (`pytest tests/`) skulle den dyka upp. Forslag till nasta session: ta bort `importlib.reload(api_mod)` i `test_begaran_innehaller_scope` eller ersatt med direkt `TokenManager()`-konstruktion sa testerna blir ordningsoberoende.
- `_pre_validate_token` (lantmateriet.py:305-321) skickar en liten `Range: bytes=0-15`-GET varje gang `read_ortofoto_mosaic` har `http`-tiles. Nu nar `TokenManager` ar tradsaker kan man eventuellt ta bort forvalideringen for samtidiga genereringar som delar cachad token (skulle spara en HTTP/trad). Kraver matningar — inte denna session.

## HEAD

HEAD lokalt: `3d8de89d5016944cfe9781bc502c446a47025ae8`
origin/main: `3d8de89d5016944cfe9781bc502c446a47025ae8`
(VPS ej kontrollerad — ingen deploy.)
