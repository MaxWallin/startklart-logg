# Avslutsrapport session 488 — robots.txt, CORS, fas B seriell

Spec: `output/spec/488_robots_cors_fasb_seriell.md` (3193 bytes).

## XE — baslinje (BASLINJE)

Status: OK

HEAD lokalt och origin/main:

```
211d60d6fde6881ce78d6018fd96e29bef80fd82
211d60d6fde6881ce78d6018fd96e29bef80fd82
```

CORS satt i `startklart/server.py` med wildcard:

```
startklart/server.py:9:from fastapi.middleware.cors import CORSMiddleware
startklart/server.py:57:    CORSMiddleware,
startklart/server.py:58:    allow_origins=['*'],
```

`/robots.txt` fanns inte som route eller static-fil (grep i tests/, scripts/, server.py — alla traeffar aer om tredjepartsrobots.txt vid skrapning, inte en route i FastAPI-appen).

`scripts/svit.sh` fas B-kommando (rad 79):

```
python3 -m pytest $ARG -q -rs -n 4 --dist=loadfile > "$FAS_LOGG" 2>&1
```

`scripts/svit_kundflode.txt`:

```
tests/test_skorsten_ren_473.py
tests/test_skorsten_nock_475.py
tests/test_samtidighet_476.py
tests/test_skorsten_sida_484.py
```

Inga env `CORS_ORIGINS` i repo.

BASLINJE.

## XF — robots.txt och CORS (robots)

Status: OK

`startklart/server.py`:
- `_CORS_DEFAULT = ['https://startklart.ai', 'https://www.startklart.ai']`
- Env `CORS_ORIGINS` (komma-separerad) overskuggar; wildcard borttaget.
- Ny route `GET /robots.txt` returnerar `PlainTextResponse('User-agent: *\nDisallow: /\n')` (status 200, text/plain; charset=utf-8).
- Pilotsparren slaa r inte till pa `/robots.txt` — gatekeepen laegger bara pa `/api/*`.

Lokal verifiering (curl):

```
$ curl -s -o - -w "\nHTTP=%{http_code}\nCT=%{content_type}\n" http://127.0.0.1:8000/robots.txt
User-agent: *
Disallow: /

HTTP=200
CT=text/plain; charset=utf-8
```

```
$ curl -s -D - -o /dev/null -X OPTIONS -H "Origin: https://startklart.ai" -H "Access-Control-Request-Method: GET" http://127.0.0.1:8000/health | grep -i access-control
access-control-allow-methods: DELETE, GET, HEAD, OPTIONS, PATCH, POST, PUT
access-control-max-age: 600
access-control-allow-origin: https://startklart.ai
```

```
$ curl -s -D - -o /dev/null -X OPTIONS -H "Origin: https://evil.example" -H "Access-Control-Request-Method: GET" http://127.0.0.1:8000/health | grep -i access-control
access-control-allow-methods: DELETE, GET, HEAD, OPTIONS, PATCH, POST, PUT
access-control-max-age: 600
```

Ingen `access-control-allow-origin` for `https://evil.example`; ingen wildcard `*`.

Ny `tests/test_robots_cors_488.py` (5 tester): innehall+content-type, pilotsparren, CORS tillater startklart.ai, CORS blockerar evil.example, ingen wildcard pa GET /health.

Testkorning (XF.4) — nya + test_frontend_kontrakt + test_dockerbild_422 + test_docs_storlek + grep-traeffar (robots/CORS/Access-Control):

```
$ python3 -m pytest tests/test_robots_cors_488.py tests/test_frontend_kontrakt.py tests/test_dockerbild_422.py tests/test_docs_storlek.py -q -rs
26 passed, 1 warning in 3.89s
```

```
$ python3 -m pytest tests/test_rokror_jotulgroup_232.py tests/test_hamta_rokror_nobb.py tests/test_kartlagg_kommuner.py -q -rs
79 passed in 0.56s
```

robots.

## XG — fas B seriellt, avslut (granska)

Status: OK

`scripts/svit.sh`:
- `kor_fas` tar tredje arg `XDIST` (`ja`/`nej`). Nej -> `-p no:xdist`, ja -> `-n 4 --dist=loadfile` som forr.
- `dela_fas_b` delar fas B-listan i `FAS_B_RESTEN` och `FAS_B_SAMTID` (bara `tests/test_samtidighet_476.py`). Kors sedan som fas B1 (xdist) och B2 (seriell). Summeras till `FAS B RESULTAT` innan `SVIT RESULTAT`.
- Fix i fas A: nar `SVIT_FILER` ar satt filtreras KF-filer bort ur positionella args (pytest `--ignore` filtrerar inte explicit namngivna filer). Om inga positionella args finns hoppas fas A over. Utan `SVIT_FILER` kor fas A fortfarande `tests/` med `--ignore=<kf>`.

Prov 1 (`488_prov1`): fas A korde KF-filerna oavsett (pre-fix) och gav 7 failed, 11 passed. Efter fas A-fixen kordes prov 2 och 3.

Prov 2 (`488_prov2`) slutraden:

```
=== FAS B1 START ===
16 passed in 59.87s
FAS B1 RESULTAT: passed=16 failed=0 errors=0 skipped=0
=== FAS B2 START ===
2 passed in 9.21s
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=18 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=18 failed=0 errors=0 skipped=0
```

Prov 3 (`488_prov3`) slutraden:

```
=== FAS B1 START ===
16 passed in 61.49s (0:01:01)
FAS B1 RESULTAT: passed=16 failed=0 errors=0 skipped=0
=== FAS B2 START ===
2 passed in 9.42s
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=18 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=18 failed=0 errors=0 skipped=0
```

Krav: 0 failed, 0 errors bada gangerna — uppfyllt (prov 2 och prov 3 kordes i rad efter fas A-fixen).

Commit + push:

```
[main 47e5b2d] 488: skydd + verktyg: robots.txt, CORS bara startklart.ai, fas B seriell
 5 files changed, 157 insertions(+), 18 deletions(-)
 create mode 100644 tests/test_robots_cors_488.py
To https://github.com/MaxWallin/StartKlart.git
   211d60d..47e5b2d  main -> main
```

STATUS.md i samma commit, 15 546 byte (< 20 000). CLAUDE.md oforandrad. spegla_docs.py kord: 37 filer till `output/docs`. Server stoppad.

`granska.py --session 488 --bas 211d60d6fde6881ce78d6018fd96e29bef80fd82` -> `/Users/max/StartKlart/output/granskning/488.md`. granska.

## HEAD lokalt och origin/main

```
HEAD lokalt : 47e5b2d661bef0773b5e14cbba56c13a99d7b320
origin/main : 47e5b2d661bef0773b5e14cbba56c13a99d7b320
```

VPS: ej kontrollerad (ingen deploy).

## Foerslag

- `scripts/svit.sh` fas A hoppas nu over nar `SVIT_FILER` bara innehaller KF-filer. Tidigare (pre-fix) kordes samma KF-filer en gang till under fas A utan `KUNDFLODE=1`, vilket gav Playwright-timeouts. Prov 1 i den har sessionen demonstrerade bagen (7 failed i fas A); fixen bor hollas kvar.
- `_CORS_DEFAULT` ar hardkodade produktionsdomaener. Lokala e2e-skripten korde mot `http://127.0.0.1:8000` same-origin och behoevde ingen CORS; om nagot framtida skript eller playwright-test fran en annan host behoever CORS, saett env `CORS_ORIGINS` lokalt (komma-separerad). Inte roend produktionsstandard.
- 476 seriellt tar ~9 s; totalen for fas B ~70 s. Att koera 476 utan xdist kostar ~9 s men undviker kollisionen med 475 (482 Foerslag 1). Hallbar avvagning.
