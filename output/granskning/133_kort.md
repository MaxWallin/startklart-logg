# Kort granskning session 133

## COMMITS
(KLAR saknar head_fore/head_efter)

## FALLNA KOMMANDON
- 2026-10-13T07:54:22Z exit=1 grep -c ANVAND INTE PRODUKTIONS-DB UNDER TESTER logs/k.log
- 2026-10-13T08:02:42Z exit=1 python3 -m pytest tests/test_docs_storlek.py -q
- 2026-10-13T08:03:46Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-13T07:46:27Z  2047 passed, 1 skipped, 38 warnings in 469.14s (0:07:49)

## TESTANDRINGAR
- Write tests/test_fasadritning_aa.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
(inga)

## FORSLAG
1. Full-beteckning blir ömtåligt när trakt innehåller flera ord (`'TÄBY LAHÄLL 12:9'` som trakt). Lägg en explicit `kort_beteckning(beteckning, kommunnamn)`-funktion i `utils/beteckning.py` som delar både kommunprefix och block/enhet säkert — importeras av både fasadritning och kundguide; en enda funktion för alla handlingar.
2. A/B-pilarna på planskissen pekar i fasaders normalvektors riktning men inte alltid mot närmaste polygon-sida (för L-formade hus kan de hamna vid utbyggnader). För en skarp koppling: projicera `v_lang_normal` och `v_gav_normal` på polygonens exterior för att hitta pilens landningspunkt.
3. `form_varning=True` är i meta men visas inte för granskaren. En notis i ritningshuvudet (`OBS: utbyggnader ritas som rektangel`) när formavvikelsen passerar tröskeln skulle hjälpa granskaren se att ritningen är approximativ innan vi är klara med L-stöd.
