# Kort granskning session 275

## COMMITS
a455ce3 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-10-25T09:52:16Z exit=1 python3 scripts/kontrollera_integritet.py
- 2026-10-25T09:54:37Z exit=1 python3 scripts/granska.py --session 275 --bas 98dc47b

## SVITEN
- 2026-10-25T09:40:29Z  2636 passed, 5 skipped, 57 warnings in 1837.01s (0:30:37)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## TL — forkontroll (Nyckelord: passed)
Status: OK.
## TM — deploy (Nyckelord: migrations)
Status: OK.
## TN — kontroll i fem kommuner (Nyckelord: e2e_prod_275)
AVVIKELSE: Chrome-regression efter sviten (samma symtom som sessionerna 261/269). Preflight variant a och variant d (60 s mellanrum) timade bada ut mot `example.com` och `startklart.ai`. `curl` svarar 200 fran samma maskin, sa produktionen ar framme — det ar Chrome lokalt som fallerat. Spec sager: "Faller den i TN: redovisa ordagrant, AVVIKELSE, fortsatt med TO-TQ."
## TO — montorsflodet stangt (Nyckelord: 404)
Status: OK.
## TP — dokumenten (Nyckelord: COMMITS)
Status: OK.
## TQ — avslut (Nyckelord: granska)
Status: OK.

## FORSLAG
- Chrome+Playwright fallerar lokalt direkt efter en 30-min sviten (observerat 261, 269 och nu 275). Lagga till `conftest.py`-fixture som delar en pw.chromium-launch i alla Playwright-tester, eller flytta over sviten till `pytest-playwright` med en session-scope-browser; da slipper vi att Chrome-processens tillstand skadas av 50+ enskilda launch/close under sviten. Oppna fragan: ta ut Playwright-testerna ur den stora sviten och kora dem i egen fas efter en kort paus.
- Scripts/granska.py drar in arkivloggar fran forra sessioner till en deploy-session, vilket producerar hundratals irrelevanta fallna kommandon i rapporten. Overvag att hos `scripts/granska.py` lagga en `--sedan <timestamp>`-flagga eller filtrera arkivloggar vars sista rad ligger fore sessionsstart; da speglar rapporten bara det som hant sedan `logs/k.log` tomdes med `--ny`.
- Resterande datafel: 48 rader rokror_diameter_mm med flagga `endast_ytterdiameter` (`i40`, `Connect 596`, `Connect 556`, `i400`, `Connect 510` + 43 till). Overvag en liten utredning av om dessa ar riktig innerdiameter eller om listan ska ersattas med andra ratt rokrorsdiametrar. Oppna fragan: kor pa innerdiameter dar flaggan ar `endast_ytterdiameter`?
HEAD lokalt: a455ce3
origin/main: a455ce3
VPS: Updating 5bbcc53..a455ce3 Fast-forward (git pull pa 89.167.47.25)
