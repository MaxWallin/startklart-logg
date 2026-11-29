# Avslutsrapport session 505c

Spec: `output/spec/505c_test475_dator_fel.md` (2695 B, bekraftad).

## AAN — orsak och rattning

STOPP for rattning. Testet `tests/test_skorsten_nock_475.py::test_playwright_dolt_falt_haller_sig_inom_reglagets_intervall_dator` faller identiskt pa HEAD och pa 1005343 (produktion); det ar inte en kodregression utan en infrastrukturfraga (servern i testets fixtur maste startas med `KUNDFLODE=1`). Spec AAN sager uttryckligen: "Om felet visar sig vara timing i testet (faller ocksa pa 1005343): ratta inte, redovisa exakt varfor med bevis, STOPP for rattning." Testet skapades i session 475 med titel som namner `(KUNDFLODE=1)`.

**Tabell commit x utfall (3 korningar vardera, default server `KUNDFLODE=0`):**

| Commit | Session | Utfall |
|--------|---------|--------|
| 661ac8e (HEAD) | 506+ (main) | 3 failed / 3 |
| 1005343 | 497b (produktion) | 3 failed / 3 |
| 488af25 | 501f | 3 failed / 3 |
| 0df2571 | 504 | 3 failed / 3 |
| 25be524 | 505 | 3 failed / 3 |

**Rakt citat ur fallet pa HEAD:**

```
E       AssertionError: {'aktivt_steg': 'eldp4', 'dolt_text': '1,0', 'rad_text': 'Beräknas när eldstaden är placerad.', 'reglage': '1', ...}
E       assert ('Beräknas när eldstaden är placerad.' and 'taktäckningen' in 'Beräknas när eldstaden är placerad.')

tests/test_skorsten_nock_475.py:238: AssertionError
============================== 1 failed in 25.74s ==============================
```

**Rakt utfall pa 1005343 (worktree):**

```
=== 1005343 run 1 ===
============================== 1 failed in 30.92s ==============================
=== 1005343 run 2 ===
============================== 1 failed in 26.07s ==============================
=== 1005343 run 3 ===
============================== 1 failed in 25.84s ==============================
```

**Rakt utfall pa 488af25 (worktree):**

```
=== 488af25 run 1 ===
============================== 1 failed in 30.94s ==============================
=== 488af25 run 2 ===
============================== 1 failed in 25.89s ==============================
=== 488af25 run 3 ===
============================== 1 failed in 25.50s ==============================
```

**Rakt utfall pa 0df2571 (worktree):**

```
=== 0df2571 run 1 ===
============================== 1 failed in 30.82s ==============================
=== 0df2571 run 2 ===
============================== 1 failed in 27.50s ==============================
=== 0df2571 run 3 ===
============================== 1 failed in 27.15s ==============================
```

**Rakt utfall pa 25be524 (worktree):**

```
=== 25be524 run 1 ===
============================== 1 failed in 30.71s ==============================
=== 25be524 run 2 ===
============================== 1 failed in 26.05s ==============================
=== 25be524 run 3 ===
============================== 1 failed in 25.93s ==============================
```

**Bevis att det passerar med `KUNDFLODE=1`:**

```
$ bash scripts/server.sh start KUNDFLODE=1
SERVER OK
$ curl -s http://localhost:8000/api/mejl/status | head -c 500
{"aktiv":false, ..., "kundflode":true}
$ python3 -m pytest tests/test_skorsten_nock_475.py::test_playwright_dolt_falt_haller_sig_inom_reglagets_intervall_dator
tests/test_skorsten_nock_475.py .                                        [100%]
============================== 1 passed in 25.72s ==============================
```

**Debug-utskrift av browsers tillstand (default server, HEAD):**

```json
{
  "s": {"dolt_text":"1,0","reglage":"1","rad_text":"Beräknas när eldstaden är placerad.","aktivt_steg":"eldp4","senaste_meta_over_nock":null},
  "extra": {"fvRespCount":0,"fvResp":[],"nvi":null,"just":{...},"eldPlacement":{"x":3.18...,"y":0.68...}}
}
```

**Rotorsak i kedjan `static/js/*.js`:**
- `static/js/eldstad.js:14` satter `_KUNDFLODE = !!d.kundflode` ur `/api/mejl/status`.
- `static/js/wizard.js:58` `eldStegmatareSynka` returnerar `femStegVisas = (_KUNDFLODE === true)`.
- `static/js/wizard.js:113` `if (n === 4 && femStegVisas && fasadPanelAktivt) eldFasadStegOppnas();` — nar `_KUNDFLODE !== true` kors aldrig `eldFasadStegOppnas` -> `eldFasadForhandsvisa()` kallar aldrig `/api/eldstad/fasad_forhandsvisning`.
- `static/js/eldstad.js:2449-2456` skriver dar som fallback `skRad.textContent = 'Ber\u00e4knas n\u00e4r eldstaden \u00e4r placerad.'` eftersom `_eldFasadNvi` ar `null`.
- Assert pa `taktackningen` (`static/js/eldstad.js:2449-2453` eller `:2410-2414`) faller.

Beteendet ar identiskt pa 1005343 — ingen kodregression finns i 505 eller 506. Testet andras inte (inte tillatet enligt specen) och koden rors inte (STOPP). Status: OK (STOPP for rattning enligt specregeln). Nyckelord: taktackningen.

## AAO — avslut

Status: OK. STATUS.md (13 406 B) har ny session 505c overst + 'Senast uppdaterad: 2026-11-12 (session 505c)'; session 504 flyttad overst i `docs/status_arkiv.md`. `test_docs_storlek`:

```
tests/test_docs_storlek.py .....                                         [100%]
============================== 5 passed in 0.14s ===============================
```

Commit + push till main:

```
docs: uppdatera CLAUDE.md och STATUS.md
 2 files changed, 15 insertions(+), 8 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   661ac8e..6a346b2  main -> main
```

Spegla docs: `Speglat 37 filer till /Users/max/StartKlart/output/docs`. Server stoppad (`bash scripts/k.sh bash scripts/server.sh status` -> `stoppad`). Worktree borttagen (`git worktree list` -> bara `/Users/max/StartKlart  6a346b2 [main]`). granska.py korde och skrev `/Users/max/StartKlart/output/granskning/505c.md`:

```
SKREV /Users/max/StartKlart/output/granskning/505c.md
```

Nyckelord: granska.

## Forslag

- `tests/test_skorsten_nock_475.py` forutsatter en server startad med `KUNDFLODE=1`. I dag flaggan `_SKIP` kraver bara att `/health` svarar. Alternativ: lagg till en pre-check i testerna som ocksa kraver `/api/mejl/status.kundflode === true` och skip:ar annars. Det kraver andring i ett befintligt test, som specen inte tillater i 505c — bor plockas i egen session.
- Alternativt: `bash scripts/server.sh start` kan default:a till `KUNDFLODE=1` for lokala Playwright-tester (nar inget annat anges), eller `scripts/k.sh` kan satta `KUNDFLODE=1` for pytest-korningar som rings `test_*_475.py` m.fl. Produktionen pa VPS startar redan med `KUNDFLODE=1` i `/opt/startklart-secrets/mejl.env`, sa det ar bara lokalen som avviker.
- Sessionerna 504, 505, 506, 505c korde alla testsviten pa main; ingen rapport namnde att 475_dator faller — det tyder pa att de korde manuellt med `KUNDFLODE=1`-satt server eller korde sviten mot en annan uppsattning. 506:s rapport namner at felet var redan dar utan 506:s andringar — det stammer med utfallet har.
- Sammanlagd deploy 508 blockeras inte av kodbuggar utan av testets infrastrukturberoende. Nar Max har beslutat: satt `KUNDFLODE=1` i server-starten for testservern, kor testet, deploya.

## HEAD

- HEAD lokalt: `6a346b2f1c641dfdd9dcb0f7de463564bbd689a6`
- origin/main: `6a346b2f1c641dfdd9dcb0f7de463564bbd689a6`
- VPS: ej kontrollerad
