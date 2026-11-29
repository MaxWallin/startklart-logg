Patch av `kundguide_layout.py` kan goras via cp i chatten enligt CLAUDE.md-regeln; mall:
Byt `c.setAuthor('StartKlart')` till blocket `from ..skydd import spar as _spar; c.setAuthor('StartKlart'); _spar.satt_canvas_metadata(c)` samt `_spar.rita_canvas_osynlig(c)` fore `c.save()`. Da tacker kod-id aven kundguiden.
Lagg `SPAR_SALT` i `/opt/startklart-secrets/mejl.env` pa VPS (ej i denna session) sa hashar och kod-id blir produktionsunika.
Vid eventuell fas 2: logga aven request-id och antal bytes i `[spar]`-raden sa att mem-trends kan matas utan att rora persondata.
--
