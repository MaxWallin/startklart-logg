Städa ospårade `scripts/kontroll_rokror_213.py` — rapporterad sedan session 214 utan åtgärd (upprepat från 220, 222, 223, 224, 225).
Lägg till `scripts/kor_svit.py` som pre-importerar `playwright.sync_api` + `startklart.db/storage` innan `pytest.main()` så att sviten blir stabil (upprepat från 223, 225).
`test_knapp_efter_utskick::test_andrad_kundinfo_aktiverar_knappen` (`wait_until='networkidle'`) flaky i 10+ sessioner — byt till `'load'` + explicit `wait_for_function`.
