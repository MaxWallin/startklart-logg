**Egen Chromium för Playwright mot produktion** — den lokala TLS-mellanhanden blockerar Chrome även med `--no-proxy-server`, så RE-preflighten faller trots att produktion själv svarar 200. Alternativ: ett tunt wrapper-skript som använder Chromiums `--ignore-certificate-errors` **endast mot** `startklart.ai` via `--host-rules`, eller en separat Chromium (`playwright install chromium` på ett annat OS/VM) som inte går via mellanhanden. Risken är att dölja riktiga TLS-fel; nyttan att få RE-kontroller tillbaka. Max avgör.
**Markera arkivlogg-rader i granska.py** — fallna kommandon från äldre arkivloggar förtränger sessionens egna fallna (idag 8 ärvda + 1 egen). Förslag: lägg till en sektion `## FALLNA KOMMANDON (sessionen)` som räknar bara `logs/k.log` (inte arkivloggar) så Fallkrav kan särskilja. Nytta: tydligare rapporter; risk: delar hooken i två fall.
**Lägg till `tests/test_frontend_eldstad_behavior.py::test_a7_0115_hacksta_wizard_http200_och_nedladdninglankar` under Kända rester i STATUS.md** — session 254 nådde inte 10/10 pga produktkod-race i `/api/generate/eldstad`. Nyttan att hålla kvar påminnelsen; risken ingen.
--
HEAD lokalt: `6a01080` (`6a010809df56245e208bfbaff22ba937a7e0f0fc`)
origin/main: `6a01080` (`6a010809df56245e208bfbaff22ba937a7e0f0fc`)
VPS: `881b455..6a01080  main       -> origin/main` (fast-forward)
