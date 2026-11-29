Lägg kundguide_layout.py en liten `s.get('text_slut')`-stöd så notis-steget `Observera` kan ligga under tabellen utan egen stegnumrering.
Flytta `_MONTOR_NAMN` i `scripts/e2e_prod.py` till ett namn utan `Mont\u00f6r` så guidens case-insensitive scan också blir ren (frånsett person-namn).
Lägg `tests/test_frontend_pilot_j4.py` som skipp när `KUNDFLODE=1` i servermiljön; i dag faller testen när full svit körs mot server med KUNDFLODE=1.
