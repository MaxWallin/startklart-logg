# Kort granskning session 630

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-25T06:20:59Z exit=1 ls /Users/max/StartKlart/server.py

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AXN - vad lamnas ut i dag
### AXN.1 Routes (metod, URL, fil:rad, pilotkod, innehall)
Status: OK (pilotkolumn kontrollerad mot server.py:77-91 + router-prefix).
### AXN.2 static/ serveras helt oppet
Status: OK.
### AXN.3 Rate limit och pilotkod-identifiering
Status: OK.
### AXN.4 Loggning per generate och nginx IP-headers
Status: OK (loggkartlaggning gjord, nginx-konfig inte funnen i repot).
### AXN.5 Kod-id i PDF-metadata och osynlig text
Status: OK.
## AXO - forslag
Status: OK.
## AXP - avslut
Status: OK.

## FORSLAG
- Forsta steget bor vara (b) + (d) + (f) i en enda session eftersom (b) ger spar i loggen for att mata effekten av (c) och (e) senare. (d) kan deployas tillsammans, det ger omedelbar sparbarhet i lackta PDF:er innan storre serverandringar gors.
- Innan (e) startas: lagga till regressionstester som laser ut fasad_niva, avstand och rivningsklassificering via webb-endpoints, sa serverversionen kan verifieras mot nuvarande klient-svar.
- (a) och (c) bor paras: smalnar man svaret till `kommunkrav/{kod}` och samtidigt lagger tak, blir det tydligare 429-trigger om nagon slingrar.
---
