# AVSLUTSRAPPORT session 280

Mätning av hur länge Chrome via Playwright saknar internet efter hela testsviten. Ingen deploy, ingen produktkod ändrad.

## UH — baslinje

Nyckelord: BASLINJE.

HEAD lokalt = origin/main = cc04568, output/ko/279/KLAR finns.

```
cc04568f6673ca482848ee66796c5abf59c11ffe
cc04568f6673ca482848ee66796c5abf59c11ffe
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
```

```
BASLINJE anvander HEAD cc04568f6673ca482848ee66796c5abf59c11ffe
BASLINJE OK
```

Preflight FORE (forsta forsoket 2026-10-25T18:06:17Z) foll — alla 6 varianter timade ut (ca 31 s/variant), 'FEL: ingen variant lyckades'. Enligt spec: vanta 5 min och prova igen. Efter 5 min sleep (18:10:48Z -> 18:15:48Z) gick preflighten pa variant no_proxy:

```
variant=ny_profil omg=1 status=None ms=31496 fel=TimeoutError('Page.goto: Timeout 30000ms exceeded.\nCall log:\n  - navigating to "https://example.com/", waiting until "domcontentloaded"\n')
variant=no_proxy omg=1 status=200 ms=14107
OK variant=no_proxy omg=1
```

Ogonblicksbild FORE (2026-10-25T18:17:00Z, efter preflight OK):

```
=== FORE_CHROME_COUNT ===
       1
=== FORE_CHROME_PIDS ===
 1061 /Applications/Claude.app/Contents/Frameworks/Electron Framework.framework/Helpers/chrome_crashpad_handler
=== FORE_TCP ===
   8 ESTABLISHED
   4 LISTEN
   2 TIME_WAIT
   1 SYN_SENT
=== FORE_LISTEN ===
rapportd *:49165
```

curl https://example.com/ -> status=200 time=0.083537.

Enda Chrome-processen är Max egen Claude.app (`chrome_crashpad_handler`, pid 1061), inga Playwright-webbläsare. Inga egna LISTEN-portar.

Status: OK (baslinjen ar prövad; forsta preflight foll som 279 varnade for, aterhamtning efter 5 min via vantelokan i specen).

## UI — sviten och aterhamtningen

Nyckelord: aterhamtning.

Server startad; hela sviten mot standardmiljö:

```
SERVER OK
```

```
2653 passed, 5 skipped, 57 warnings in 1842.12s (0:30:42)
```

Server stoppad direkt efter sviten. Suitslut 2026-10-25T18:48:03Z. Ögonblicksbild EFTER:

```
2026-10-25T18:51:18Z
=== EFTER_CHROME_COUNT ===
       1
=== EFTER_CHROME_PIDS ===
 1061 /Applications/Claude.app/Contents/Frameworks/Electron Framework.framework/Helpers/chrome_crashpad_handler
=== EFTER_TCP ===
  10 ESTABLISHED
   4 LISTEN
   1 SYN_SENT
   1 CLOSE_WAIT
=== EFTER_LISTEN ===
rapportd *:49165
=== CURL ===
status=200 time=0.085780
```

Preflight var 5:e min (sleep 300 i forgrunden mellan). Alla tre forsta forsoken foll fullstandigt (6/6 varianter TimeoutError i varje):

```
2026-10-25T18:51:31Z
=== FORSOK_1 ===
variant=ny_profil omg=1 status=None ms=31593 fel=TimeoutError('Page.goto: Timeout 30000ms exceeded.\nCall log:\n  - navigating to "https://example.com/", waiting until "domcontentloaded"\n')
variant=no_proxy omg=1 status=None ms=31202 fel=TimeoutError('Page.goto: Timeout 30000ms exceeded.\nCall log:\n  - navigating to "https://example.com/", waiting until "domcontentloaded"\n')
variant=default omg=1 status=None ms=31231 fel=TimeoutError('Page.goto: Timeout 30000ms exceeded.\nCall log:\n  - navigating to "https://example.com/", waiting until "domcontentloaded"\n')
variant=ny_profil omg=2 status=None ms=31498 fel=TimeoutError('Page.goto: Timeout 30000ms exceeded...')
variant=no_proxy omg=2 status=None ms=31223 fel=TimeoutError('Page.goto: Timeout 30000ms exceeded...')
variant=default omg=2 status=None ms=31358 fel=TimeoutError('Page.goto: Timeout 30000ms exceeded...')
FEL: ingen variant lyckades
```

```
2026-10-25T19:00:43Z
=== FORSOK_2 ===
       1
   9 ESTABLISHED
   4 LISTEN
   1 SYN_SENT
   1 CLOSE_WAIT
(alla 6 varianter TimeoutError, FEL: ingen variant lyckades)
```

```
2026-10-25T19:09:54Z
=== FORSOK_3 ===
       1
   9 ESTABLISHED
   4 LISTEN
   2 CLOSE_WAIT
   1 SYN_SENT
(alla 6 varianter TimeoutError, FEL: ingen variant lyckades)
```

Forsok 4 (31 min efter sviteslut) gick direkt pa forsta varianten:

```
2026-10-25T19:19:04Z
=== FORSOK_4 ===
       1
  10 ESTABLISHED
   6 TIME_WAIT
   4 LISTEN
   1 SYN_SENT
variant=ny_profil omg=1 status=200 ms=1663
OK variant=ny_profil omg=1
```

Minuter till OK: ~31 min (18:48:03Z -> 19:19:04Z).

Overskott / orsak: Inga kvarvarande Playwright-Chrome-processer vid något av forsoken (den enda Chrome-pid'en i hela matningen ar Max egen Claude.app:s `chrome_crashpad_handler` pid 1061, inte Playwright). Inga tusentals TIME_WAIT eller CLOSE_WAIT. Inga egna LISTEN-portar. Curl svarar 200 pa <0,1 s HELA tiden medan preflighten timar ut. Alltsa inget "tydligt overskott" att stada — ingen atgard provad (specen kraver tydligt overskott).

Status: OK (uppmatt tid: ~31 min; atgard inte provad eftersom inget overskott syns).

## UJ — avslut

Nyckelord: granska.

`docs/ref/chrome_nat_mac.md` uppdaterad med rubriken `## Session 280: aterhamtning efter sviten` (minuter till OK = ~31 min, ogonblicksbilderna i tabell, rekommendation: preflight fore sviten eller vanta minst 35 min efter sviten). Nytt test tests/test_chrome_aterhamtning_280.py:

```
.........                                                                [100%]
9 passed in 0.18s
```

```
................                                                         [100%]
16 passed in 0.21s
```

STATUS.md session 280 overst, 277 flyttad till docs/status_arkiv.md overst, test_docs_storlek gron (ingar i de 9 + 16 ovan).

Commit med STATUS.md i samma commit:

```
[main c223c67] docs(session280): aterhamtning efter sviten ~31 min + test
 4 files changed, 92 insertions(+), 13 deletions(-)
 create mode 100644 tests/test_chrome_aterhamtning_280.py
```

Push origin/main:

```
To https://github.com/MaxWallin/StartKlart.git
   cc04568..c223c67  main -> main
```

Gallring:

```
Antal: 4
Raderade: 4
```

spegla_docs:

```
Speglat 35 filer till /Users/max/StartKlart/output/docs
```

Server stoppad, port 8000 fri:

```
stoppad
port 8000 fri
```

granska.py --session 280 --bas cc04568:

```
SKREV /Users/max/StartKlart/output/granskning/280.md
```

Fallna kommandon enligt output/granskning/280.md:
- 2026-10-25T18:51:31Z python3 -m scripts.chrome_preflight exit=1 (recovery forsok 1, alla 6 varianter TimeoutError)
- 2026-10-25T19:00:44Z python3 -m scripts.chrome_preflight exit=1 (recovery forsok 2, alla 6 varianter TimeoutError)
- 2026-10-25T19:09:55Z python3 -m scripts.chrome_preflight exit=1 (recovery forsok 3, alla 6 varianter TimeoutError)

Totalt: 8 korningar, 3 fallna (python3 -m scripts.chrome_preflight). Ingen av dessa ar en avvikelse — alla tre faller inom sessionens matning (aterhamtning efter sviten), och ar sjalva poängen med session 280.

VPS: ej kontrollerad.

Status: OK.

## Forslag

- Lagg `python3 -m scripts.chrome_preflight` som forsta kommando i deployspecar som kor Playwright, med explicit vantelogik 5 min + omforsok (ca 35 min efter en nyligen avslutad svit).
- Fundera pa att flytta e2e/extra-kontroller till FORE sviten i framtida kodeploy-specar, sa att en 31-min vanta inte lagger sig i den kritiska vägen.

HEAD lokalt: c223c67. origin/main: c223c67. VPS: ej kontrollerad.
