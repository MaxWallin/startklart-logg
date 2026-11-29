# Kort granskning session 507

## COMMITS
515aed6 507: fyra NVI-skorstenar ur dryrun_502 som kandidat

## FALLNA KOMMANDON
- 2026-11-12T13:00:10Z exit=1 python3 -c $'\nimport os, sys, json\nsys.path.insert(0, \'/Users/max/StartKlart\')\nfrom startklart.db import query\nrow
- 2026-11-12T13:06:24Z exit=1 python3 /Users/max/StartKlart/scripts/kontrollera_integritet.py
- 2026-11-12T13:08:33Z exit=1 wc -c /Users/max/StartKlart/STATUS.md /Users/max/StartKlart/CLAUDE.md

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_nvi_kandidat_507.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AAG — baslinje, skript, torrkorning — Status: OK
## AAH — skrivning och kontroll — Status: OK
## AAI — avslut — Status: OK

## FORSLAG
- Nagon av NVI:s fyra DoP:er behover en riktig PDF (eller skarp godkannande fran NVI) innan de kan ga fran kandidat till verifierad. Det kraver dessutom innerdiameter per modell, en flagga `samma_dop_nr` for NVI 2000 T450 + Combi (DELAD DOPSE-T450-CPR-265403), och Max-godkannande av modellnamnet `Bastu 3000` vs DoP-rubriken `NVI 3000`.
- Kontrollera_integritet flaggar `4 produkter utan dokument`. Det ar ett permanent FEL tills DoP-PDF:erna finns. En varning i stallet for FEL skulle beskriva situationen battre for kandidat-rader utan ladat DoP; i dag hoger integritetsrapporten "3 FEL" men inget behover rattas.
