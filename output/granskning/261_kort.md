# Kort granskning session 261

## COMMITS
6a01080 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-10-24T08:53:06Z exit=1 python3 scripts/kontrollera_integritet.py
- 2026-10-24T08:55:48Z exit=1 python3 scripts/granska.py --session 261 --bas 6f47e88

## SVITEN
- 2026-10-24T08:43:21Z  2616 passed, 1 skipped, 59 warnings in 2068.39s (0:34:28)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## RC — förkontroll
Status: OK.
## RD — deploy
Status: OK.
## RE — kontroll i fem kommuner
Status: AVVIKELSE (preflight föll, e2e_prod_261 och de fyra extra Playwright-kontrollerna därför ej körda; produktion själv svarar 200 på HTTPS enligt RD/RF — det är Chrome mot utgående TLS-mellanhand som fallerar lokalt).
## RF — montörsflödet stängt
Status: OK.
## RG — dokumenten
Status: OK.
## RH — avslut
Status: OK.

## FORSLAG
1. **Egen Chromium för Playwright mot produktion** — den lokala TLS-mellanhanden blockerar Chrome även med `--no-proxy-server`, så RE-preflighten faller trots att produktion själv svarar 200. Alternativ: ett tunt wrapper-skript som använder Chromiums `--ignore-certificate-errors` **endast mot** `startklart.ai` via `--host-rules`, eller en separat Chromium (`playwright install chromium` på ett annat OS/VM) som inte går via mellanhanden. Risken är att dölja riktiga TLS-fel; nyttan att få RE-kontroller tillbaka. Max avgör.
2. **Markera arkivlogg-rader i granska.py** — fallna kommandon från äldre arkivloggar förtränger sessionens egna fallna (idag 8 ärvda + 1 egen). Förslag: lägg till en sektion `## FALLNA KOMMANDON (sessionen)` som räknar bara `logs/k.log` (inte arkivloggar) så Fallkrav kan särskilja. Nytta: tydligare rapporter; risk: delar hooken i två fall.
3. **Lägg till `tests/test_frontend_eldstad_behavior.py::test_a7_0115_hacksta_wizard_http200_och_nedladdninglankar` under Kända rester i STATUS.md** — session 254 nådde inte 10/10 pga produktkod-race i `/api/generate/eldstad`. Nyttan att hålla kvar påminnelsen; risken ingen.
---
HEAD lokalt: `6a01080` (`6a010809df56245e208bfbaff22ba937a7e0f0fc`)
origin/main: `6a01080` (`6a010809df56245e208bfbaff22ba937a7e0f0fc`)
VPS: `881b455..6a01080  main       -> origin/main` (fast-forward)
