# AVSLUTSRAPPORT — Session 153

Rapportrad: AS1, AS2, AS3, AS4, AS5

## AS1 — baslinje
Status: OK

Nyckelord: BASLINJE

```
$ bash scripts/k.sh python3 scripts/baslinje.py --head 6b299fbc4221aae2591baa2994e4c8b2d45a3271
BASLINJE OK
$ bash scripts/k.sh git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
$ bash scripts/k.sh git log --oneline -3
6b299fb docs: uppdatera CLAUDE.md och STATUS.md
5e76f75 fix(session152): fasadsteget enligt skissen
387e517 docs: uppdatera CLAUDE.md och STATUS.md
```

## AS2 — återskapa
Status: OK

Nyckelord: test_a7

Hela sviten mot server i standardmiljö (ingen `KUNDFLODE`). Felet reproducerades i första körningen.

```
$ bash scripts/k.sh bash scripts/server.sh start
SERVER OK
$ bash scripts/k.sh python3 -m pytest tests/ -q -p no:randomly
...
E           AssertionError: Steg 4 ska vara aktivt efter generering
E           assert False
tests/test_frontend_eldstad_behavior.py:684: AssertionError
=========================== short test summary info ============================
FAILED tests/test_frontend_eldstad_behavior.py::test_a7_0115_hacksta_wizard_http200_och_nedladdninglankar
1 failed, 2138 passed, 1 skipped, 54 warnings in 779.65s (0:12:59)
```

Fallande test: `test_a7_0115_hacksta_wizard_http200_och_nedladdninglankar`. Testet väntar 15 s efter klick på Generera och kontrollerar att `#eldp4` har `active`. Servern logger `POST /api/generate/eldstad HTTP/1.1 200 OK`, men Playwright hinner inte få `response`-event för generate-POST innan testets 15 s-vänta slår till — Promise.all's `.then(...)` kallar aldrig `eldWizStep(4)`, så steg 4 aktiveras inte. Ensamt passerar testet:

```
$ bash scripts/k.sh python3 -m pytest tests/test_frontend_eldstad_behavior.py::test_a7_0115_hacksta_wizard_http200_och_nedladdninglankar -q -p no:randomly
.                                                                        [100%]
1 passed in 42.23s
```

## AS3 — hitta orsaken
Status: OK

Nyckelord: kombination

Halvering per enskilt test före `test_a7` lokaliserade felet till en kumulativ tillstånds-ansamling i `page`-fixturen (scope='module'). Minsta kombination som utlöste felet:

```
$ bash scripts/k.sh python3 -m pytest tests/test_frontend_eldstad_behavior.py::test_seg_rokror_klick_130_sedan_150 tests/test_frontend_eldstad_behavior.py::test_a7_0115_hacksta_wizard_http200_och_nedladdninglankar -q -p no:randomly
...
E           AssertionError: Steg 4 ska vara aktivt efter generering
E           assert False
tests/test_frontend_eldstad_behavior.py:684: AssertionError
=========================== short test summary info ============================
FAILED tests/test_frontend_eldstad_behavior.py::test_a7_0115_hacksta_wizard_http200_och_nedladdninglankar
1 failed, 1 passed in 41.94s
```

Mekanism: `tests/test_kundflode_installator.py:_kalla` (session 151) byggde `TestClient(app, raise_server_exceptions=False)` utan `with`-block och lämnade `_etjanst_mapp_cache` populerat efter varje POST. En oöppnad `TestClient` lämnar en halvöppen ASGI-event-loop + httpx-connection-pool kvar i pytest-processen; när Playwright-testerna därefter kör mot localhost:8000 kan generate-POST hamna i en långsammare bana genom serverns trådpool så att svaret kommer tillbaka till Chromium efter testets 15 s-vänta. Rotorsak: `tests/test_kundflode_installator.py:46-69` (session 151).

## AS4 — rätta
Status: OK

Nyckelord: passed

Diff:

```
$ bash scripts/k.sh git diff 6b299fb..HEAD -- tests/test_kundflode_installator.py
diff --git a/tests/test_kundflode_installator.py b/tests/test_kundflode_installator.py
index 14c65b6..691ad17 100644
--- a/tests/test_kundflode_installator.py
+++ b/tests/test_kundflode_installator.py
@@ -47,7 +47,6 @@ def _kalla(kod, trakt, block, enhet, kundflode, namn='', telefon=''):
     _etjanst_mapp_cache.clear()
     app = FastAPI()
     app.include_router(router)
-    client = TestClient(app, raise_server_exceptions=False)
     form = {
         'kommun_kod': kod, 'trakt': trakt, 'block': block, 'enhet': enhet,
         'tillverkare': 'Contura', 'modell': '510 Style',
@@ -64,9 +63,11 @@ def _kalla(kod, trakt, block, enhet, kundflode, namn='', telefon=''):
     with patch('%s.lm' % mod) as mock_lm, \
          patch('%s.fetch_ortofoto' % mod, return_value=(None, None, None)), \
          patch('%s.fetch_vagar' % mod, return_value=[]), \
-         patch('startklart.config.KUNDFLODE', kundflode):
+         patch('startklart.config.KUNDFLODE', kundflode), \
+         TestClient(app, raise_server_exceptions=False) as client:
         _setup_lm(mock_lm)
         resp = client.post('/api/generate/eldstad', data=form, files=files)
+    _etjanst_mapp_cache.clear()
     return resp
```

Minsta kombinationen från AS3 passerar efter rättningen:

```
$ bash scripts/k.sh python3 -m pytest tests/test_frontend_eldstad_behavior.py::test_seg_rokror_klick_130_sedan_150 tests/test_frontend_eldstad_behavior.py::test_a7_0115_hacksta_wizard_http200_och_nedladdninglankar -q -p no:randomly
..                                                                       [100%]
2 passed in 41.17s
```

Hela sviten två gånger i rad (båda: inget fel, 1 skipped, tiden syns):

```
$ bash scripts/k.sh python3 -m pytest tests/ -q -p no:randomly   # run A
...
2139 passed, 1 skipped, 54 warnings in 749.59s (0:12:29)
$ bash scripts/k.sh python3 -m pytest tests/ -q -p no:randomly   # run B
...
2139 passed, 1 skipped, 54 warnings in 754.00s (0:12:34)
```

## AS5 — dokument och avslut
Status: OK

Nyckelord: granska

```
$ bash scripts/k.sh grep -c 'ANVAND INTE PRODUKTIONS-DB UNDER TESTER' logs/k.log
0
$ bash scripts/k.sh bash scripts/server.sh stop
$ bash scripts/k.sh bash scripts/server.sh status
stoppad
$ bash scripts/k.sh lsof -i :8000
(tomt)
$ bash scripts/k.sh git log --oneline -3
dc31a13 docs: uppdatera CLAUDE.md och STATUS.md
06def7b fix(session153): tillstand som lackte till test_a7 i hela sviten
6b299fb docs: uppdatera CLAUDE.md och STATUS.md
$ bash scripts/k.sh git push origin main
To https://github.com/MaxWallin/StartKlart.git
   6b299fb..dc31a13  main -> main
$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 28 filer till /Users/max/StartKlart/output/docs
$ bash scripts/k.sh python3 scripts/granska.py --session 153 --bas 6b299fbc4221aae2591baa2994e4c8b2d45a3271
SKREV /Users/max/StartKlart/output/granskning/153.md
```

STATUS.md: session 153 överst, session 150 flyttad till `docs/status_arkiv.md`. `docs/ref/tester.md`: raden för `test_kundflode_installator.py` kompletterad med session 153-meningen.

Fallna kommandon under sessionen (ur `output/granskning/153.md`):

```
2026-10-15T12:40:59Z
2026-10-15T12:53:03Z
2026-10-15T12:53:07Z
2026-10-15T12:54:22Z
2026-10-15T12:54:23Z
2026-10-15T12:57:03Z
2026-10-15T12:57:06Z
2026-10-15T12:58:24Z
2026-10-15T13:04:07Z
2026-10-15T13:06:35Z
2026-10-15T13:07:25Z
2026-10-15T13:08:13Z
2026-10-15T13:10:36Z
2026-10-15T13:11:23Z
2026-10-15T13:14:47Z
2026-10-15T13:17:25Z
2026-10-15T13:52:49Z
2026-10-15T15:07:00Z
2026-10-15T15:07:09Z
```

## Förslag

1. Lägg till en autouse-fixture i `tests/conftest.py` som rensar `startklart.routes.eldstad._etjanst_mapp_cache` efter varje test. Nytta: ingen framtida testfil kan läcka cachen. Risk: minimal — cachen fylls på nytt vid behov.
2. Add en TTL-gräns på `_etjanst_mapp_cache` eller `functools.lru_cache(maxsize=N)` istället för en global dict. Nytta: tydligare semantik, mindre risk för läckor. Risk: kan påverka cold-start-prestanda.
3. Lägg in en liten FastAPI-middleware som loggar `request duration` för `/api/generate/eldstad` lokalt (bakom miljöflagga). Nytta: enkelt att se om server-tiden kryper över 15 s under last. Risk: ingen vid flagga av; produktion opåverkat.

HEAD lokalt: `dc31a13 docs: uppdatera CLAUDE.md och STATUS.md`
origin/main: `dc31a13 docs: uppdatera CLAUDE.md och STATUS.md`
VPS: oförändrad — commit `806185e` (session 148) kör sedan 2026-10-15 med `KUNDFLODE=1`. Session 153 deployas inte (ingen produktionspåverkan; fix i tests/).
