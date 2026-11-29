Lagg till `page.evaluate("document.getElementById('rv-area').value = '30';")` fore `wizStep(3)` i `tests/test_rivning_default_223.py:82` som eget uppdrag (inte som del av 439b). Det ar strikt en setup-rad, inte en assert-andring, men den ligger utanfor spec 439b.
Alternativt: aterstall en default-value pa `rv-area` i HTML eller i `startRivning`, saa UI och testet aterspeglar sessionens 443-utseende. Val av vag bor Max fatta.
Innan nasta deploy: ett regressionstest som bevarar "default state visar en bedomning", saa att UI-andringar framtida sessioner inte brytes tyst.
