# Kort granskning session 272

## COMMITS
dc6afa2 feat(session272): klartext i 'Vald byggnad att riva' + invalidateSize fore fitBounds pa iPhone

## FALLNA KOMMANDON
- 2026-10-24T21:53:14Z exit=1 ls -la /Users/max/StartKlart/data/lantmateriet/
- 2026-10-24T22:08:07Z exit=1 python3 -m pytest tests/ -q
- 2026-10-24T23:02:43Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-24T22:08:07Z  5 skipped (hel svit)
- 2026-10-24T22:31:49Z  2628 passed, 5 skipped, 59 warnings in 1840.66s (0:30:40)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Write tests/test_byggval_272.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## SZ — baslinje
Status: OK.
## TA — klartext och karta på iPhone
Status: OK.
## TB — avslut
Status: OK.

## FORSLAG
1. Lägg Leaflet lokalt under `static/vendor/leaflet/` — Playwright-sessionen blockerar unpkg.com (`ERR_BLOCKED_BY_CLIENT.Inspector`), så kartbeteende kan i dag bara testas via mock. Lokal fallback skulle låta Playwright testa rå Leaflet-rendering.
2. Lägg `#rv-map` + `#kb-map` i en gemensam Leaflet-helper (nu två nästan identiska `invalidateSize/fitBounds`-mönster) så att rätt fitBounds-ordning är svår att få fel i framtiden.
3. Bevara iPhone 390x844-vyn som en reserverad testdimension i `tests/test_byggval_272.py`-stilen för framtida kartändringar — iPhone-specifika layoutproblem har nu återfunnits två gånger (267, 272).
