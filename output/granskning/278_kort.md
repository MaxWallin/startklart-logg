# Kort granskning session 278

## COMMITS
2bb0698 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-10-25T14:13:17Z exit=1 ls output/e2e_prod_278/
- 2026-10-25T14:13:25Z exit=1 python3 output/e2e_prod_278/preflight.py a
- 2026-10-25T14:54:46Z exit=1 python3 output/e2e_prod_278/preflight.py a
- 2026-10-25T14:56:03Z exit=1 python3 output/e2e_prod_278/preflight.py d
- 2026-10-25T15:01:19Z exit=1 bash scripts/server.sh status
- 2026-10-25T15:03:14Z exit=1 lsof -i :8000
- 2026-10-25T15:03:46Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-25T14:48:48Z  2646 passed, 5 skipped, 57 warnings in 1841.10s (0:30:41)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## TY — förkontroll
Status: AVVIKELSE (preflight föll före sviten; sviten grön 2646 passed, 5 skipped).
## TZ — deploy
Status: OK.
## UA — kontroll i fem kommuner (inget mejl)
Status: AVVIKELSE (Playwright+Chrome fallerade både före och efter sviten; kontroll i fem kommuner inte körd. Extra kontrollerna 1-3 EJ KÖRDA av samma skäl).
## UB — montörsflödet stängt
Status: OK.
## UC — dokumenten
Status: COMMITS OK (commit 2bb0698 pushad, servern uppdaterad).
## UD — avslut
Status: granska OK, docs speglade, server stoppad, port 8000 fri.

## FORSLAG
1. Playwright+Chrome mot `startklart.ai` headless timar ut på denna Mac i både 261/269/275/278 — undersök varför `--no-proxy-server` + `channel='chrome'` inte räcker; en firstclass-reparation (t.ex. byte till `chromium` + `playwright install chromium` på Mac 14+, eller Chrome Canary) skulle låta `e2e_prod_278` köras automatiskt och inte bara via `curl`. Nytta: hela UA-kontrollen körs utan AVVIKELSE. Risk: upgraden kan bryta Python-brödrarna som sedan session 115 kör `channel='chrome'`.
2. `scripts/kontrollera_integritet.py`:s FEL om 48 rader `endast_ytterdiameter` är ihållande (sedan 276). Lägg till `--acceptera-endast-ytterdiameter` eller flytta regeln till ett separat varningssteg så att integritetsutgången blir OK när övriga 17 kontroller är gröna. Nytta: avslutsrapportens UD slutar innehålla "RESULTAT: 1 FEL" som inte är kodrelaterat. Risk: om regeln dämpas missas en framtida riktig regression.
3. När UA-preflighten faller samtidigt som /health från `curl` är OK, skriv en "liten curl-UA": GET på `/`, `/api/mejl/status` samt (om möjligt) `/api/kommunkrav/<kod>` för alla fem kommuner. Nytta: minsta kontroll per kommun blir alltid gjord även när Playwright kraschar. Risk: täcker inte Playwright-flödet, bara att servern svarar på kommunens API-nyckel.
