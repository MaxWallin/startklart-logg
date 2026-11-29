# Kort granskning session 483

## COMMITS
392bc7f docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-10T17:52:49Z exit=1 python3 output/e2e_prod_483/wq3_cd_e.py
- 2026-11-10T17:53:09Z exit=1 python3 output/e2e_prod_483/wq3_cd_e.py
- 2026-11-10T17:54:05Z exit=1 python3 output/e2e_prod_483/wq3_cd_e.py
- 2026-11-10T17:54:25Z exit=1 python3 -c import json\; d=json.load\(open\(\'output/e2e_prod_483/wq3_e_sok.json\'\)\)\; bp=d.get\(\'byggnader_on_proper
- 2026-11-10T17:59:26Z exit=1 python3 output/e2e_prod_483/wq3_c_kontrollplan.py
- 2026-11-10T18:00:16Z exit=1 python3 scripts/chrome_preflight.py

## SVITEN
- 2026-11-10T17:42:50Z  9 skipped (hel svit)
- 2026-11-10T17:47:36Z  9 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## WO — forkontroll: OK (med AVVIKELSE)
STOPP-regel 4 (failed > 0 -> omkor varje fallen fil ensam):
## WP — deploy: OK
## WQ — kontroll efter deploy: punkt 1-3 OK, punkt 4 AVVIKELSE
## WR — dokumenten: OK
## WS — avslut: OK

## FORSLAG
- `test_steg3_355.py::test_mobil_klick_pa_eldstad_zoomar_in_utan_att_flytta` och
`test_skorsten_nock_475.py::test_playwright_dolt_falt_haller_sig_inom_reglagets_intervall_dator`
fallar nar `test_samtidighet_476` kors parallellt via xdist mot samma server
(samma monster som 482). Infrastrukturen hittar inte en konflikt, men testerna
bor markeras med `@pytest.mark.xdist_group` sa de kors seriellt mot samma server.
- Chrome-preflight faller systematiskt (sedan session 446). Antingen laga preflighten
eller skriv en separat Playwright-smoke som inte beror pa example.com (anvand
startklart.ai direkt).
- Fasadritning har `Vedspisar` inte i texten men ocksa inte explicit fasad-innehall
(e-tjansten i (a)/(b) visade inte en synlig fasadritning-forhandsvisning). Overvag
att lagga till en /api/eldstad/forhandsvisning som kundflodet kan testa utan
fullstandig generering.
