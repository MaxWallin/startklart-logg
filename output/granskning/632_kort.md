# Kort granskning session 632

## COMMITS
ffc360d Skydd 632 AXW: tak per pilotkod (40 gen/dygn, 12 kommuner/dygn, 429 i eldstad.js)
6f8657d Skydd 632 AXV: kommunkrav-vitlista (bara fasad*-nycklar till klient, _grund 404)

## FALLNA KOMMANDON
- 2026-11-25T08:02:01Z exit=1 python3 -c import json\, requests_mock\; from startklart.rules.kommunkrav import krav_for\; from startklart.rules.fasad 

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_skydd_632.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AXV - kommunkrav-urval
Status: OK
## AXW - tak
Status: OK
## AXX - prova
Status: OK
## AXY - avslut
Status: OK

## FORSLAG
- Darkmode-liknande tak for ovriga oppna GET-routes (`/api/actions/kommunkrav` racker inte; `/api/pilot/forhandsvisa` och liknande kan vara nasta steg).
- Logga tak-triggning i Loki-attribut (typ, kod_hash) sa att vi kan rita grafer over nar/hur ofta koder slar i taket.
- AXW-mejl-raknaren tacker bade `/api/mejl/skicka` och `/api/mejl/kund/skicka` som samma "generering". Overvag att dela upp till en separat typ om vi vill ha olika tak for mejlutskick vs handling-generering.
SAMLAT
