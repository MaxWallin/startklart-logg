# Kort granskning session 317

## COMMITS
ba5abfd docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-10-29T15:16:41Z exit=127 TZ=Europe/Stockholm date +%Y-%m-%d %H:%M %Z
- 2026-10-29T15:34:46Z exit=1 python3
- 2026-10-29T15:45:19Z exit=1 python3 -m scripts.chrome_preflight
- 2026-10-29T15:58:32Z exit=1 python3 -m scripts.chrome_preflight
- 2026-10-29T16:11:24Z exit=1 python3 -m scripts.chrome_preflight
- 2026-10-29T16:24:26Z exit=1 python3 -m scripts.chrome_preflight
- 2026-10-29T16:37:18Z exit=1 python3 -m scripts.chrome_preflight
- 2026-10-29T16:50:11Z exit=1 python3 -m scripts.chrome_preflight
- 2026-10-29T17:05:13Z exit=2 grep -A5 KOMMUNER\\\|kommuner_lista\\\|0115\\\|five\\\|fem output/e2e_prod_307/\*.sh
- 2026-10-29T17:05:20Z exit=2 grep -rn e2e_prod\\\|kor.py docs/natt/2026-10-28.md output/natt/2026-10-28.md
- 2026-10-29T17:08:31Z exit=1 python3 output/e2e_prod_317/kor.py --bas https://startklart.ai --kommun 0115 --ut output/e2e_prod_317/0115 --rokkanal in
- 2026-10-29T17:13:05Z exit=1 python3 output/e2e_prod_317/kor.py --bas https://startklart.ai --kommun 0117 --ut output/e2e_prod_317/0117 --rokkanal in
- 2026-10-29T17:25:02Z exit=1 lsof -i :8000
- 2026-10-29T17:25:29Z exit=1 lsof -nP -iTCP:8000
- 2026-10-29T15:16:41Z exit=127 TZ=Europe/Stockholm date +%Y-%m-%d %H:%M %Z
- 2026-10-29T17:23:43Z exit=1 python3 -c import time\; time.sleep\(60\)
- 2026-10-29T17:25:02Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-29T15:30:18Z  2814 passed, 5 skipped, 36 warnings in 723.51s (0:12:03)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ZP — forkontroll (passed)
Status: OK.
## ZQ — deploy (migrations)
Status: OK.
## ZR — kontroll efter deploy (e2e_prod_317)
Status: AVVIKELSE (0115+0117 forhandsvisning saknas; 0160/0162/0188 OK; preflight OK forst omg 8; punkt 1-3 OK).
## ZS — dokumenten (COMMITS)
Status: OK.
## ZT — avslut (granska)
Status: OK.

## FORSLAG
- Rata rotorsaken till `0115+0117` forhandsvisning: saknas (kant sedan session 301). Just nu redovisas det bara som AVVIKELSE varje deploy. Nytta: faktisk kontrolltackning i de tva kommunerna. Risk: tar tid att rotorsaksanalysera.
- Automatisera `preflight`-retry inom en session (ex. `scripts/preflight_vanta.py --max-min 40 --intervall-s 300`) som avslutar 0 nar preflighten kommer igang, 2 annars. Nytta: tar bort manuell sleep/paste. Risk: later Claude gora saker som idag styrs manuellt.
- Hoj kontrollen i `kontrollera_integritet.py` sa pre-existerande FEL med 48 rader `rokror_diameter_mm` endast_ytterdiameter antingen stangs (listas som varning i stallet) eller atgardas i registret. Nytta: ren ZT. Risk: dolja riktiga problem.
