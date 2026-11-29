`scripts/granska.py` kan losa upp `errors`-raden sarskilt (i dag loggas den bara om pytest skriver `N errors` i tail), sa fallna svitkorningar med collection error noteras tydligt i granskningen.
`test_health_kontrolleras_med_200` matchar exakt curl-raden — flytta stranggen till en konstant i svit.sh om raden ska kunna formateras om utan att testet gar sonder.
Lagg till ett pytest-prov i `tests/test_svit_sh_400.py` som verifierar att SVIT STOPP inte skrivs vid 10 skipped + 0 failed + 0 errors (grans fran 342-regeln).
