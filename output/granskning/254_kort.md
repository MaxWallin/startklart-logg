# Kort granskning session 254

## COMMITS
3667227 test(session254): stabilisera fem instabila tester (vantan, inte forvantan)

## FALLNA KOMMANDON
- 2026-10-24T04:34:09Z exit=2 grep -ln test_andrad_kundinfo_aktiverar_knappen tests/
- 2026-10-24T04:36:07Z exit=2 grep -A100 test_modell_utan_kalla_oforandrad /tmp/svit_245.log
- 2026-10-22T09:09:53Z exit=1 lsof -i :8000
- 2026-10-24T04:38:22Z exit=2 grep -n function eldModChange\\\|eldModChange\\s\*\(\\\|eldModChange\( static/admin_dop.html static/index.html static/in
- 2026-10-24T05:24:55Z exit=1 python3 -c import urllib.request\; import time\; t=time.time\(\)\; print\(urllib.request.urlopen\(\'http://localhost:800
- 2026-10-24T05:25:14Z exit=1 python3 -m pytest tests/test_frontend_eldstad_behavior.py::test_a7_0115_hacksta_wizard_http200_och_nedladdninglankar --t
- 2026-10-24T06:31:21Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-22T09:04:59Z  1 skipped (hel svit)
- 2026-10-22T09:05:11Z  1 skipped (hel svit)
- 2026-10-24T04:35:36Z  1 skipped (hel svit)
- 2026-10-24T04:35:58Z  1 skipped (hel svit)
- 2026-10-24T04:36:42Z  1 skipped (hel svit)
- 2026-10-24T04:36:52Z  1 skipped (hel svit)
- 2026-10-24T04:36:56Z  1 skipped (hel svit)
- 2026-10-24T06:28:37Z  2613 passed, 1 skipped, 59 warnings in 2064.69s (0:34:24)

## TESTANDRINGAR
- Edit tests/test_server_sh.py (HEAD)
  + ny: assert r.returncode == 0, r.stdout + r.stderr

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## QB — baslinje och orsaker
## QC — stabilisering
## QD — avslut

## FORSLAG
1. Produkt-race i `/api/generate/eldstad` när det anropas efter flera test-körningar — servern blockeras utan att dö. Rekommendation: separat utredning av varför en POST-request kan hänga; kan vara trådblockering eller resurs-lock. Hög nytta (låser upp A7-testet).
2. Lägg till en pytest-fixture `_live_server_health` med scope='session' som verifierar `/health` svarar innan testsessioner mot localhost:8000 börjar — undviker att hela testfiler skippas pga trög uppstart. Medelstor nytta.
3. Flytta uvicorn-tråd + port-polling från `test_rivning_default_223.py` till en delad fixture (t.ex. i conftest.py), så andra tester kan använda samma mönster utan att duplicera 25 rader. Låg nytta, viss risk att röra conftest.
