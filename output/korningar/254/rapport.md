# AVSLUTSRAPPORT session 254

## QB — baslinje och orsaker

HEAD lokalt och origin/main matchar. Baslinjen OK. Orsaker funna i tidigare loggar.

```
6f47e8855568276c153946fed7fc98699aa2b2c7
6f47e8855568276c153946fed7fc98699aa2b2c7
```

```
BASLINJE anvander HEAD 6f47e8855568276c153946fed7fc98699aa2b2c7
BASLINJE OK
```

Orsaker per test (ur `output/korningar/228/k.log`, `245/k.log` och `248/k.log`):

- `test_a7_0115_hacksta_wizard_http200_och_nedladdninglankar`: `wait_for_timeout(15000)` efter #eld-btn-gen tog slut innan generera-API hunnit svara → `assert is_step4` AVVIKELSE.
- `test_forvalt_nej_ger_samma_resultat_som_tidigare_nej`: fixturen pollar `server.started` (TCP-kondition) i stället för `/health`; `page.goto` fick timeout under belastning.
- `test_stop_frigor_porten`: `_run(['start'])`-returkoden kontrollerades inte, port-check skedde omedelbart utan retry → `AssertionError: assert False` på `_port_open`.
- `test_modell_utan_kalla_oforandrad`: `_valj('i51')` följdes inte av explicit väntan på att `eldModChange` kört klart; under belastning blev `window._KUNDFLODE === true`-wait otillräckligt.
- `test_andrad_kundinfo_aktiverar_knappen`: `wait_for_timeout(200)` efter dispatchat `input`-event räckte inte alltid → `assert dis is False` AVVIKELSE.

```
FAILED tests/test_frontend_eldstad_behavior.py::test_a7_0115_hacksta_wizard_http200_och_nedladdninglankar
FAILED tests/test_rivning_default_223.py::test_forvalt_nej_ger_samma_resultat_som_tidigare_nej
FAILED tests/test_server_sh.py::test_stop_frigor_porten - AssertionError: ass...
3 failed, 2584 passed, 1 skipped, 60 warnings in 2009.04s (0:33:29)
```

Nyckelord: BASLINJE. **Status: OK**.

## QC — stabilisering

Ändringar — bara väntan/isolering, inga förväntningar flyttade:

| Test | Ändring |
|------|---------|
| `test_a7_0115_...` | `wait_for_timeout(15000)` → `wait_for_function` på `eldp4.active` (timeout 120000) |
| `test_forvalt_nej_...` | fast port 8767 → ledig port via `socket.bind(('',0))`; `server.started`-poll → polling av `/health` HTTP 200 |
| `test_stop_frigor_porten` | asserta `r.returncode == 0` och `'SERVER OK' in r.stdout`; port-check i retry-loop (max 10 s) |
| `test_modell_utan_kalla_oforandrad` | `wait_for_function` på `eld-produkt-id.value !== ''` efter `_valj` |
| `test_andrad_kundinfo_aktiverar_knappen` | `wait_for_timeout(200)` → `wait_for_function` på `eld-btn-mejl.disabled === false` (timeout 10000) |

10x bevis i följd:

```
--- RUN 1 ---
1 passed, 1 warning in 14.82s
--- RUN 10 ---
1 passed, 1 warning in 13.81s
```

```
--- RUN 1 ---
1 passed in 45.41s
--- RUN 10 ---
1 passed in 44.08s
```

```
--- RUN 1 ---
1 passed in 17.44s
--- RUN 10 ---
1 passed in 16.14s
```

```
--- RUN 1 ---
1 passed in 5.51s
--- RUN 10 ---
1 passed in 5.48s
```

`test_a7_0115_hacksta_wizard_http200_och_nedladdninglankar` 10/10 EJ UPPNÅTT:

```
--- RUN 1 ---
1 passed in 31.36s
--- RUN 4 ---
1 skipped in 2.11s
--- RUN 7 ---
E   playwright._impl._errors.TimeoutError: Page.wait_for_function: Timeout 120000ms exceeded.
```

Servern blockerades på `/api/generate/eldstad` (sista loggrader):

```
INFO:     startklart.routes.eldstad - produkt_id=966de140-fd8d-4d9f-89ca-40012af471da: effekt_kw fran registret (9.0)
INFO:     startklart.routes.eldstad - produkt_id=966de140-fd8d-4d9f-89ca-40012af471da: verkningsgrad fran registret (0.81)
INFO:     startklart.routes.eldstad - produkt_id=966de140-fd8d-4d9f-89ca-40012af471da: rokgas_temp_c fran registret (290)
```

Verifierat genom direkt health-anrop efter en fallet körning (servern lever men svarar inte):

```
TimeoutError: timed out
```

Produktkod-race i genereringen; produktkod får ej ändras enligt specen → STOPP för 10/10 på det testet.

3x kombinerad körning av de fem testerna tillsammans (server stoppad+startad mellan runs):

```
=== RUN 1 ===
1 failed, 4 passed, 1 warning in 233.91s (0:03:53)
=== RUN 2 ===
5 passed, 1 warning in 135.06s (0:02:15)
=== RUN 3 ===
5 passed, 1 warning in 213.17s (0:03:33)
```

Nyckelord: 10/10. **Status: AVVIKELSE** (test_a7_0115 10/10 ej uppnått; produktkod-race i generering, enligt spec ej åtgärdat).

## QD — avslut

Hela sviten mot nystartad server:

```
2613 passed, 1 skipped, 59 warnings in 2064.69s (0:34:24)
```

Commit med STATUS.md i samma commit, push origin/main, spegla_docs, servern stoppad, granska.py:

```
[main 3667227] test(session254): stabilisera fem instabila tester (vantan, inte forvantan)
 7 files changed, 69 insertions(+), 23 deletions(-)
```

```
To https://github.com/MaxWallin/StartKlart.git
   6f47e88..3667227  main -> main
```

```
Speglat 34 filer till /Users/max/StartKlart/output/docs
stoppad
```

Port 8000 fri:

```
exit=1
```

```
SKREV /Users/max/StartKlart/output/granskning/254.md
```

Fallna kommandon ur `output/granskning/254.md`:

```
2026-10-24T04:34:09Z
2026-10-24T04:36:07Z
2026-10-22T09:09:53Z
2026-10-24T04:38:22Z
2026-10-24T05:24:55Z
2026-10-24T05:25:14Z
2026-10-24T06:31:21Z
```

STATUS.md: session 254 överst, 257 flyttad till docs/status_arkiv.md. test_docs_storlek: `5 passed in 0.10s`. VPS: ej kontrollerad.

Nyckelord: granska. **Status: OK**.

## Förslag

1. Produkt-race i `/api/generate/eldstad` när det anropas efter flera test-körningar — servern blockeras utan att dö. Rekommendation: separat utredning av varför en POST-request kan hänga; kan vara trådblockering eller resurs-lock. Hög nytta (låser upp A7-testet).
2. Lägg till en pytest-fixture `_live_server_health` med scope='session' som verifierar `/health` svarar innan testsessioner mot localhost:8000 börjar — undviker att hela testfiler skippas pga trög uppstart. Medelstor nytta.
3. Flytta uvicorn-tråd + port-polling från `test_rivning_default_223.py` till en delad fixture (t.ex. i conftest.py), så andra tester kan använda samma mönster utan att duplicera 25 rader. Låg nytta, viss risk att röra conftest.

## HEAD

- Lokalt: `3667227045d4e62c1331e981937b279248c2cb5e`
- origin/main: `3667227045d4e62c1331e981937b279248c2cb5e`
- VPS: ej kontrollerad
