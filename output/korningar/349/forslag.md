Kontextuell e2e-fixture som delar `pw.chromium.launch(channel='chrome', headless=True)` mellan testfiler. Nytta: snabbare suite + fardre Chrome-krascher. Risk: delad kontext laker state mellan tester om kontextcleanup glomms.
Smoke-regex i `tests/test_frontend_kontrakt.py` som bevakar att alla `#*-nummer`-fält har `inputmode='decimal'`. Nytta: hindrar framtida regress tillbaka till `numeric`. Risk: ingen, enkel grep-regex.
Hjalpscript `scripts/skarmbild_steg1.py` som genererar iPhone-vyn pa begaran via argparse. Nytta: aterkommande upprepning av 349-flodet (`3,68`) blir en kommandorad; dagens `scripts/bild_349.py` kan ersattas av det. Risk: liten; ingen produktionslogik.
HEAD lokalt: c07a90d7eb461ac5e9f89e289d645d2198c6423b
origin/main: c07a90d7eb461ac5e9f89e289d645d2198c6423b
VPS: ej kontrollerad.
