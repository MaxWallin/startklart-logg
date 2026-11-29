# Kort granskning session 304

## COMMITS
3394de4 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-10-28T06:43:34Z exit=1 python3 -m scripts.chrome_preflight
- 2026-10-28T06:52:40Z exit=1 python3 -m scripts.chrome_preflight
- 2026-10-28T07:01:47Z exit=1 python3 -m scripts.chrome_preflight
- 2026-10-28T07:10:54Z exit=1 python3 -m scripts.chrome_preflight
- 2026-10-28T07:20:01Z exit=1 python3 -m scripts.chrome_preflight
- 2026-10-28T07:29:07Z exit=1 python3 -m scripts.chrome_preflight
- 2026-10-28T07:38:13Z exit=1 python3 -m scripts.chrome_preflight
- 2026-10-28T07:47:19Z exit=1 python3 -m scripts.chrome_preflight
- 2026-10-28T07:52:21Z exit=2 grep -oE fetch\[\^\;\]+ startklart/static/js/pilotkoder.js
- 2026-10-28T08:01:08Z exit=1 lsof -i :8000 -t

## SVITEN
- 2026-10-28T06:30:24Z  2779 passed, 5 skipped, 50 warnings in 697.57s (0:11:37)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## XU — forkontroll
Status: OK.
## XV — deploy
Status: OK.
## XW — kontroll efter deploy
Status: AVVIKELSE (e2e fem kommuner EJ KORD; GET/POST-punkterna OK).
## XX — dokumenten
Status: OK.
## XY — avslut
Status: OK.

## FORSLAG
1. Chrome-preflight har fallit i tva pa varandra foljande deploy-sessioner (301 OK efter 15 min, 304 fallet i hela 40 min). Natet funkar for Python requests — det ar Chrome mot `example.com` som timmar. Byt preflight-matet fran example.com till ett IP (eller /health pa en kand server) och lagg till en flagga for att skippa preflighten nar deploy avser bara infrastruktur (sviten + requests racker). Nytta: slipper 40 min do-time; risk: liten regression om preflight-utslaget doljer en akta Chrome-regression.
2. Integritetskontrollen rapporterar 1 FEL (48 rader `rokror_diameter_mm` med `endast_ytterdiameter`). Felet ar antagligen gammalt (data), inte denna sessions. Satt upp ett veckoschema som kor `kontrollera_integritet.py` och mejlar vid nytt fel sa det inte vaxer i det tysta. Nytta: upptacker regressioner tidigt; risk: brus om alertet triggas pa kant kvarstaende fel — fixa listan forst.
3. Hela XW-biten korde requests-kontrollerna 1-2 pa 2 s medan preflighten tog 40 min och gav AVVIKELSE anda. Omsorter prompten sa punkt 1-2 kors fore preflighten (lokalt kravs ingen Chrome), och lat Chrome-utslaget bara gora punkt 3 (e2e) till AVVIKELSE. Nytta: snabbare feedback; risk: minimal.
