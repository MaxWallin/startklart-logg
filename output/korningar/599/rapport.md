# Session 599 - Test 475 stabil / NVI-rad

Spec: output/spec/599_test_475_stabil.md (2503 bytes - OK)

## ARW - Orsak

Status: OK

Spec bytes:
```
    2503 /Users/max/StartKlart/output/spec/599_test_475_stabil.md
```

589-andringen i static/js/eldstad.js (git show ec7fbd0):
```
 startklart/generators/fasadritning.py |   4 +
 startklart/routes/eldstad.py          |   1 +
 startklart/rules/nvi3000.py           |  38 ++++++++
 static/index.html                     |  26 +++---
 static/js/eldstad.js                  |  27 +++++-
 tests/test_fasadvarning_varfor_589.py | 169 ++++++++++++++++++++++++++++++++++
 6 files changed, 252 insertions(+), 13 deletions(-)
```
589 lagger bara till motivering-divar + motivering-falt i `_eldFasadNvi`. Satter aldrig om skorsten-rad-texten eller nollstaller `_eldFasadNvi` nagonstans som inte fanns innan.

5x seriellt pa fallande test (HEAD, KUNDFLODE=1-server startad av mig):
```
=== KORNING 1 ===
1 passed in 26.63s
=== KORNING 2 ===
1 passed in 26.41s
=== KORNING 3 ===
1 passed in 28.01s
=== KORNING 4 ===
1 passed in 27.04s
=== KORNING 5 ===
1 passed in 26.52s
```

3x hela filen seriellt (HEAD, fore rattning):
```
=== KORNING 1 ===
3 passed in 55.60s
=== KORNING 2 ===
3 passed in 56.44s
=== KORNING 3 ===
3 passed in 54.19s
```

Filen -n 4 --dist=loadfile (HEAD, fore rattning):
```
3 passed in 57.73s
```

Fore 589 (git worktree /tmp/stk_before_589 @ ec7fbd0~1 = 7034fee), filen -n 4 --dist=loadfile:
```
3 passed in 60.44s (0:01:00)
```

Lokalt gick allt gront bade med och utan 589. Filen i isolering reproducerar inte svitfelet - svit 598 kor dock -n 4 --dist=loadfile pa HELA kundflodes-filuppsattningen, dar flera playwright-svit korningar delar CPU + server samtidigt.

Kodlasning av `eldFasadStegOppnas` + `eldFasadForhandsvisa` visar en pre-existerande race:
- `eldFasadStegOppnas` ropar `eldTakformSelect('sadeltak', ...)` nar ingen takform ar vald, vilket koer `eldFasadForhandsvisaDebounce()` (300 ms setTimeout).
- Direkt efter kor `_eldFasadNollstallRader()` (satter `_eldFasadNvi = null` och skRad-text "Beraknas...") + synkront `eldFasadForhandsvisa()` (hamtning #1, `_eldFvGen = 1`).
- 300 ms senare fyr debouncen hamtning #2 (`_eldFvGen = 2`).
- Under CPU-tryck gar hamtning #1:s svar in forst i `_fvResp` (test-hooken pushar innan callerns `.then` korts), men callerns `.then(d => {...})` ser `g !== _eldFvGen` och returnerar utan att satta `_eldFasadNvi` eller rakna om skRad-texten.
- `wait_for_function` matchar pa hamtning #1:s nvi_fall i `_fvResp`. `wait_for_timeout(300)` racker inte alltid for hamtning #2:s rundtur.

Racan sitter i den debouncade dubbelhamtningen + `_eldFvGen`-guarden. 589 andrade inte den vagen, bara motivering-visning. Timing-fel - inte regression.

## ARX - Ratta

Status: OK

Testet (`tests/test_skorsten_nock_475.py::test_playwright_nvi_rad_fylls_med_taktackningen_dator`) vantade pa `nvi_fall` i `_fvResp` + fast `wait_for_timeout(300)`. Byt till en vantan direkt pa DOM-radens text med 'taktackningen' (samma slutlig assertion som i dag, bara flyttad till en `wait_for_function` med 15 s timeout). Inga andra testandringar. Inga JS-andringar.

Diff:
```
 tests/test_skorsten_nock_475.py | 8 ++++----
 1 file changed, 4 insertions(+), 4 deletions(-)
```

Efter rattning - 5x seriellt:
```
=== KORNING 1 ===
1 passed in 26.44s
=== KORNING 2 ===
1 passed in 26.14s
=== KORNING 3 ===
1 passed in 26.34s
=== KORNING 4 ===
1 passed in 26.20s
=== KORNING 5 ===
1 passed in 26.42s
```

Efter rattning - 3x hela filen seriellt:
```
=== KORNING 1 ===
3 passed in 54.22s
=== KORNING 2 ===
3 passed in 54.20s
=== KORNING 3 ===
3 passed in 53.80s
```

Efter rattning - filen -n 4 --dist=loadfile:
```
3 passed in 56.02s
```

Angransande tester (`tests/test_fasadvarning_varfor_589.py tests/test_frontend_kontrakt.py`):
```
17 passed, 1 warning in 30.05s
```

Server jag startade stangd:
```
bash scripts/k.sh bash scripts/server.sh stop  -> (tomt)
bash scripts/k.sh lsof -ti:8000 -sTCP:LISTEN  -> exit=1 (ingen lyssnar)
```

Hela sviten kordes inte.

## ARY - Avslut

Status: OK

Commit + push:
```
[main 7ed4ec6] Test 475 stabil / NVI-rad (599)
 1 file changed, 4 insertions(+), 4 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   31c2aa2..7ed4ec6  main -> main
```

Granska:
```
SKREV /Users/max/StartKlart/output/granskning/599.md
```

Worktree bortstadad:
```
(bash scripts/k.sh git worktree remove /tmp/stk_before_589 --force -> tomt)
```

## Forslag

- Den pre-existerande JS-rasen (eldTakformSelect -> debounce + omedelbar eldFasadForhandsvisa i eldFasadStegOppnas) ar harmlos for anvandaren (sista hamtningen vinner alltid), men skapar tva anrop i rad till `/api/eldstad/fasad_forhandsvisning` varje gang steg 4f oppnas utan vald takform. Forslag: lat `eldFasadStegOppnas` cancellera debouncen (`clearTimeout(_eldFvTimer)`) innan den anropar sitt egna `eldFasadForhandsvisa()`, eller satt sadeltak utan att trigga debounce. Minskar serverbelastning och tar bort grunden till detta och liknande testrace.
- `test_playwright_dolt_falt_haller_sig_inom_reglagets_intervall_iphone` har kvar sitt fasta `wait_for_timeout` via `_kor_till_fasadsteget`. Testet bevisar reglagets intervall, inte radtexten, sa det ar inte samma race - men samma monster skulle kunna slappa in en race nar den saknade reglagevarden. Vard att kolla innan nasta svit-storning.

## Slut

HEAD main: 7ed4ec66786b5b6296504f693b211317989abcec
origin/main: 7ed4ec66786b5b6296504f693b211317989abcec
git branch --show-current: main
git status: (ren)
git worktree list: /Users/max/StartKlart  7ed4ec6 [main]
lsof -ti:8000 -sTCP:LISTEN: exit=1 (ingen lyssnar)
VPS: ej kontrollerad.

SAMLAT: OK
