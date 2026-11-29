# Kort granskning session 364

## COMMITS
303c485 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-02T20:14:28Z exit=1 ls output/e2e_prod_362/
- 2026-11-02T20:15:05Z exit=2 grep -n def generate\\\|/api/generate/eldstad\\\|async def eldstad\\\|@router.post\\\|/api/pilot/kod startklart/routes/e
- 2026-11-02T20:20:34Z exit=141 git log --oneline -- static/js/eldstad.js
- 2026-11-02T20:20:41Z exit=141 git log --oneline 2f80475 -- static/js/eldstad.js

## SVITEN
- 2026-11-02T20:12:40Z  2999 passed, 5 skipped, 51 warnings in 1016.33s (0:16:56)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## FO — förkontroll
Status: OK.
## FP — deploy
Status: OK.
## FQ — kontroll efter deploy
Status: AVVIKELSE (p4: preflight timade ut lokalt; p1-3 OK).
## FR — dokumenten
Status: OK.
## FS — avslut
Status: OK.

## FORSLAG
1. `scripts/chrome_preflight` timar ut mot example.com återkommande (sessioner 298, 359, 364 alla fallit). Byt preflight-URL till en Startklart-ägd `GET /health` (snabb, egen domän) så punkt 4 kan köras utan att hälsan på example.com styr. Nytta: färre AVVIKELSER för punkt 4; risk: täcker inte generell internet-anslutning längre (men den testas ändå när Playwright försöker nå startklart.ai senare).
2. `/api/generate/eldstad` returnerade pilvärdet `0,0 m` för västra pilen vid placement_x=1.5 i LAHÄLL 12:9 — med nya kant-mätningen från 363 blir avståndet 0 om rektangelns bakre kant snäpps mot innerlinjen. Lägg till en test som verifierar att UI och PDF båda ger samma `0,0 m` i detta fall (eller `_eldSnapRektTillInre` kan stoppa snäppet så en liten marginal kvarstår). Nytta: dokumenterad invariant; risk: ingen om bara test, viss risk om snap ändras.
3. Script `output/e2e_prod_364/fq2.py` innehåller mycket boilerplate (login via /api/pilot/kod, bygg_formdata, zip-extraktion, PDF-rendering) som återanvänds från `output/e2e_362/bilder_route.py`. Lyft gemensamma hjälpare till `scripts/prod_api.py` så framtida sessioner inte duplicerar koden. Nytta: mindre dubblering; risk: ingen om endast flytt.
