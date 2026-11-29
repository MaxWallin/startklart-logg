# Kort granskning session 339

## COMMITS
1c9d002 docs: uppdatera CLAUDE.md och STATUS.md
e048eb1 fix(session339): Uven 3 fallback och inre linjen fran server

## FALLNA KOMMANDON
- 2026-10-30T19:08:21Z exit=2 grep -n -E eld-trakt\|eld-block\|eld-enhet static/eldstad.html
- 2026-10-30T19:08:36Z exit=1 ls data/lantmateriet/0188/fi/
- 2026-10-30T19:08:52Z exit=1 python3 scripts/utred_uven3_339.py
- 2026-10-30T19:13:44Z exit=1 env PYTHONPATH=. python3 scripts/visualisera_inre_339.py
- 2026-10-30T19:14:50Z exit=1 env PYTHONPATH=. python3 scripts/visualisera_inre_339.py
- 2026-10-30T19:34:41Z exit=1 lsof -ti:8000

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_fastighet_utan_block_339.py (ny)
- Write tests/test_inre_linje_server_339.py (ny)
- Write tests/test_inre_linje_ui_339.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## CH — utredning Uven 3
## CI — inre linjen
## CJ — avslut

## FORSLAG
1. Byt faltordning i steg 1 till `Trakt / Enhet / Block` (eller slopa Block tills det kravs) — gor det mindre troligt att kunden skriver siffran i fel falt. **Nytta:** farre 404 vid beteckningar utan block. **Risk:** inlart UI-monster for montorsflodet.
2. Fasa ut `_eldPolygonInat` i `static/js/eldstad.js` nar aldre API-svar inte langre forekommer; funktionen behalls i dag bara som reserv. **Nytta:** mindre fel-prone kod. **Risk:** inget om serverfaltet alltid levereras.
3. Lagg `inner_coords_sweref` ocksa for rivningsflodet (`rivning_karta`) sa ogiltiga eller gropiga byggnader far korrekt inre polygon dar ocksa. **Nytta:** rorelser bakat/framat ger samma matt. **Risk:** ingen fas som automatiskt plockar faltet idag.
HEAD lokalt: `1c9d0025b7f7205277375a571a9a35bf93c2ccba`
origin/main:  `1c9d0025b7f7205277375a571a9a35bf93c2ccba`
VPS: ej kontrollerad.
