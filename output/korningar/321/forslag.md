Vid vriden byggnad (0117) hamnar centroiden ibland utanfor inre polygon och snappas till kant. En server-side `shapely.representative_point()` som exponeras via JS skulle ge mer representativa trafpunkter.
`satt_pilotcookie` har hard 30 s `page.goto`-timeout; 0162 foll tva ganger pa langsam Chrome-cold-start. En retry eller env-varlig `PW_GOTO_TIMEOUT` i `pw_prod.py` skulle spara manuell retry.
KAND-raden i `kontrollera_integritet.py` skrivs via `print(...)` medan FEL/OK gar via `_fel`/`_ok`. Ett `_kand`-hjalpar skulle gora andra kanda rester lika latta att markera konsekvent.
