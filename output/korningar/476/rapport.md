# Session 476 — Rattning: servern blockerar inte langre andra anrop under generering

Spec: `output/spec/476_server_blockerar_ej.md` (2484 B, kontrollerad med `bash scripts/k.sh wc -c`).

## VP — baslinje (BASLINJE)

Status: OK.

HEAD vid start, lokalt och origin/main:
```
79548a360c5532879bbcc6257c39dcf78c3fd447  (HEAD)
79548a360c5532879bbcc6257c39dcf78c3fd447  (origin/main)
```

Async def-routar med blockerande kropp (LM/Neon, PDF/matplotlib, zip, fil-I/O):
```
startklart/routes/eldstad.py:440      async def api_generate_eldstad
startklart/routes/eldstad.py:1368     async def api_fasad_forhandsvisning
startklart/routes/rivning.py:197      async def api_generate_situationsplan_rivning
startklart/routes/slutbesked.py:48    async def api_generate_slutbesked
```

Mat lokalt: `/api/generate/eldstad` (0160 LAHALL 12:9 invandig, giltig DoP-PDF) + `/health` var 0,2 s parallellt mot baslinjen (commit 79548a3):
```
GEN status: 200 tid_s: 4.95
HEALTH antal: 1
HEALTH max_s: 4.956
HEALTH min_s: 4.956
HEALTH medel_s: 4.956
HEALTH alla_s: [4.956]
```
Endast en `/health`-respons kom tillbaka under hela genereringen — efterfoljande pollar la sig bakom event-loopens blockerade generator. Nyckelord: BASLINJE.

## VQ — rattning (threadpool)

Status: OK.

Minsta andring, tre routar: `async def` -> `def` (FastAPI kor `def`-routar i sin egen tradpool). UploadFile lases synkront via `.file.read()` (SpooledTemporaryFile).
Fjarde rutten (`api_generate_situationsplan_rivning`) har en befintlig test (`tests/test_rivning_byggval_situationsplan_277.py:80`) som kraver strangen `async def api_generate_situationsplan_rivning` i kallan — den behaller `async def` och dispatchar synkron kropp till `fastapi.concurrency.run_in_threadpool(_situationsplan_rivning_sync, ...)`; uploads lases med `await` fore dispatch.

Diff --stat:
```
 STATUS.md                       |  18 ++--
 docs/status_arkiv.md            |   8 ++
 startklart/routes/eldstad.py    |  14 +--
 startklart/routes/rivning.py    |  24 +++--
 startklart/routes/slutbesked.py |   8 +-
 tests/test_samtidighet_476.py   | 188 ++++++++++++++++++++++++++++++++++++++++
 6 files changed, 234 insertions(+), 26 deletions(-)
```

Delade objekt och tradsakerhet:
```
cache_fastighet._LOCK        = threading.Lock()     tradsaker (cache_fastighet.py:15)
psycopg_pool.ConnectionPool  (db.py:34)              tradsaker by design (min_size=0, max_size=5)
TokenManager                 (api/__init__.py:19)    ingen lock; attributskrivningar atomiska i CPython;
                                                     worst case: 2 parallella refresh-forfragningar,
                                                     ingen korruption (OK)
matplotlib (Agg)             alla generators         rcParams satts vid modulladdning, varje route
                                                     skapar egen Figure (OK)
```

Mat efter rattningen, cold start (direkt efter server-start):
```
GEN status: 200 tid_s: 4.28
HEALTH antal: 6
HEALTH max_s: 1.482
HEALTH min_s: 0.105
HEALTH medel_s: 0.396
HEALTH alla_s: [0.44, 1.482, 0.105, 0.128, 0.11, 0.109]
```

Mat efter rattningen, varm (efter en varmup-generering, sa pyogrio/matplotlib ar inlasta):
```
GEN status: 200 tid_s: 1.51
HEALTH antal: 4
HEALTH max_s: 0.196
HEALTH min_s: 0.099
HEALTH medel_s: 0.145
HEALTH alla_s: [0.17, 0.114, 0.099, 0.196]
```
Nyckelord: threadpool.

## VR — tester, avslut (granska)

Status: OK.

Nytt `tests/test_samtidighet_476.py` (2 tester, bada med varmup-generering sa cold-start inte paverkar):
- `test_halt_blockerar_inte_health_under_generering`: `max(/health-tid) < 1,0 s` under en parallell generering.
- `test_tva_samtidiga_genereringar_ger_samma_zip`: tva samtidiga `/api/generate/eldstad` ger bada 200 och identiska zip-medlemmar med en ensam generering (`ref_medlemmar`).

Testkorning, lokal server KUNDFLODE=1 PILOTSPARR=0 (`test_samtidighet_476 + test_frontend_kontrakt + test_etjanst + test_kundflode_falt + test_docs_storlek + test_rivning_fotosteg_230 + test_rivning_byggval_situationsplan_277 + test_rivning_fasad_foto + test_rivning_pilot_223 + test_slutbesked`):
```
======================== 69 passed, 1 warning in 44.12s ========================
```
0 failed, 0 skipped (0 nya skipped). Inga Playwright-tester kordes (ingen i listan).

STATUS.md / CLAUDE.md storlek:
```
   17515 /Users/max/StartKlart/STATUS.md
    8607 /Users/max/StartKlart/CLAUDE.md
```

Commit, push, spegla, servern stoppad, granska:
```
[main 94c7e56] 476: generators-routar kors i tradpool sa servern inte blockerar /health under generering
 6 files changed, 234 insertions(+), 26 deletions(-)
 create mode 100644 tests/test_samtidighet_476.py

To https://github.com/MaxWallin/StartKlart.git
   79548a3..94c7e56  main -> main

Speglat 37 filer till /Users/max/StartKlart/output/docs
stoppad
SKREV /Users/max/StartKlart/output/granskning/476.md
```

Nyckelord: granska.

## Forslag

- `TokenManager` saknar lock. Enkel forbattring: `threading.Lock` runt uppdateringen av `self._token` och `self._expires_at` for att undvika att tva samtidiga 401 vid cold start startar tva token-byten parallellt. Idag verkar oskadligt, men blir prydligare och spar en requests.post vid race.
- Cold-start-tiden for forsta genereringen (1,48 s max `/health` innan varmup) beror troligen pa lazy imports + matplotlib-font-init. En valfri varmup pa server-startup (en dummy fasadritning) skulle ge < 1 s aven for allra forsta requesten.

## HEAD

```
HEAD lokalt : 94c7e5640fb6fcc74b604f713330ce1ea48738c7
origin/main : 94c7e5640fb6fcc74b604f713330ce1ea48738c7
VPS         : ej kontrollerad (ingen deploy)
```
