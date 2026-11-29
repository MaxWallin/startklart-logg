# Kort granskning session 174

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-17T11:48:39Z exit=1 python3 -m playwright install webkit
- 2026-10-17T11:57:06Z exit=1 lsof -ti:8000

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
(inga)

## FORSLAG
1. Lagg till explicit `AbortController` + ett retry-forsok i `eldGenerate` (static/js/eldstad.js) sa att en tappad fetch forsoks igen i stallet for att visa `Load failed` direkt till kunden. Nytta: minskar fonstret dar Mobile Safari avbryter under 10 s-anropet. Risk: dubbla PDF-renderingar i serverns kortlivade cache.
2. Visa en explicit progressindikator (0-100 % eller spinner med "det kan ta upp till 15 sekunder") sa att kunden inte vaxlar flik under tiden. Nytta: faller en viktig andel av `Load failed`. Risk: ingen funktionell.
3. Minska generate-tiden genom att cacha situationsplanens ortofoto-mosaik per fastighet mellan `/api/eldstad/fasad_forhandsvisning` och `/api/generate/eldstad`. Nytta: 10 s -> under 3 s. Risk: narvarande TTL/invalidering maste designas.
---
HEAD lokalt: 0b68a250784a3abe2d3bfe364c033693fa9a0002
origin/main: 0b68a250784a3abe2d3bfe364c033693fa9a0002
VPS HEAD: 8df323d
