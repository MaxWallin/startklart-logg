# Kort granskning session 259

## COMMITS
6f47e88 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-10-23T19:50:48Z exit=1 python3 output/e2e_prod_259/extra/extra_rivning_0162.py
- 2026-10-23T19:51:47Z exit=1 python3 output/e2e_prod_259/extra/extra_rivning_0162.py
- 2026-10-23T20:02:05Z exit=1 cat /private/tmp/claude-501/-Users-max-StartKlart/1e48ccb5-abe0-4e2f-9d3c-60ac609ec98f/tasks/b9kt0xi5n.output

## SVITEN
- 2026-10-23T19:39:59Z  2613 passed, 1 skipped, 59 warnings in 2150.36s (0:35:50)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## QT
## QU
## QV
## QW
## QX
## QY

## FORSLAG
- (lagt) Lagg till en liten CA-cert-fix for lokal Python 3.14 (`pip install certifi; export SSL_CERT_FILE=$(python3 -m certifi)`) i `scripts/k.sh` eller en wrapper, sa att urllib-anrop till produktion inte faller pa saknad root-cert — hjalpte redan behovet att plocka in Playwrights `ctx.request` under session 259. Nytta: fler verktyg kan natkolla utan att behova routa via Playwright. Risk: tiny.
- Flytta omslaget `output/e2e_prod_259/kor.py` till `scripts/e2e_prod_proxyfri.py` sa att framtida deploy-sessioner slipper monkey-patcha i korning. Nytta: aterbrukbart i 263/267-sessioner. Risk: scripts/-mappen vaxer, men det ar en liten modul.
- Lagg `--no-proxy-server` som default i Playwright-helper for alla produktionstester (via gemensam fixture `conftest.py:produktion_browser`). Nytta: tar bort behovet av per-skript-flagga nar Macens TLS-mellanhand ligger kvar. Risk: paverkar inget pa CI dar det inte finns proxy.
