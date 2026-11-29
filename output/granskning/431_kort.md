# Kort granskning session 431

## COMMITS
0b66249 docs: lagtexter och verifiering (session 431)

## FALLNA KOMMANDON
- 2026-11-06T19:50:44Z exit=1 python3 /tmp/sok_2025.py
- 2026-11-06T19:52:19Z exit=1 python3 /tmp/sok2.py
- 2026-11-06T20:04:17Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## PB — baslinje och hamtning
Status: OK
## PC — verifiering av varje lagrum
Status: OK
## PD — resultat och avslut
Status: OK

## FORSLAG
1. Byt hanvisningarna i koden (resolver.py, actions/__init__.py, index.html, kundguide.py, eldstad.js) fran "PBL 6 kap 5 §" till **"PBF 6 kap 1 § 4"** for eldstadsanmalan — affektar 6 forekomster hogrisk som idag visar fel lagrum for kunden.
2. Byt "Lag 2000:832" i fullmakt-PDF (`kontrollplan.py:269`) till **"eIDAS (EU) 910/2014 art. 25 och lag (2016:561)"** eftersom 2000:832 ar upphavd sedan 2016.
3. Byt "PBL 9 kap 4a §" i attefall/rivning-texter till **"PBL 9 kap 34 §"** (bygglov narmare gransen an 4,5 m); formulera om "allman vag" till "gransen".
---
HEAD lokalt: `0b66249dbe05020b9a4c9215f56fa904d702613f`
origin/main: `0b66249dbe05020b9a4c9215f56fa904d702613f`
VPS: ej kontrollerad.
