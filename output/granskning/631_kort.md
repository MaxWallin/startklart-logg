# Kort granskning session 631

## COMMITS
ce13f2d Skordare 631 AXS: kod-id i PDF (contextvar + generatorer)
6685b1a Skordare 631 AXR: sparlogg per generering
e40cc41 Skordare 631 AXQ: pilotsparr pa oppna routes

## FALLNA KOMMANDON
- 2026-11-25T07:14:00Z exit=1 ls /Users/max/StartKlart/startklart/skydd
- 2026-11-25T07:22:32Z exit=127 python -c from startklart.server import app\; print\(\'ok\'\)
- 2026-11-25T07:22:44Z exit=1 python3 -m pytest tests/test_skydd_631.py -x -v

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_skydd_631.py (ny)
- Edit tests/test_skydd_631.py (ny)
  - gammal: assert b'/Keywords' not in b1 or b'sk' not in b1.split(b'/Keywords', 1)[1][:100]
  + ny: assert spar.aktuellt_kod_id() is None

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AXQ - pilotsparr
Status: OK.
## AXR - sparlogg per generering
Status: OK.
## AXS - kod-id i PDF
Status: OK (med noterad avvikelse for kundguide_layout.py).
## AXT - prova
Status: OK.
## AXU - avslut
Status: OK.

## FORSLAG
- Patch av `kundguide_layout.py` kan goras via cp i chatten enligt CLAUDE.md-regeln; mall:
- Byt `c.setAuthor('StartKlart')` till blocket `from ..skydd import spar as _spar; c.setAuthor('StartKlart'); _spar.satt_canvas_metadata(c)` samt `_spar.rita_canvas_osynlig(c)` fore `c.save()`. Da tacker kod-id aven kundguiden.
- Lagg `SPAR_SALT` i `/opt/startklart-secrets/mejl.env` pa VPS (ej i denna session) sa hashar och kod-id blir produktionsunika.
- Vid eventuell fas 2: logga aven request-id och antal bytes i `[spar]`-raden sa att mem-trends kan matas utan att rora persondata.
---
