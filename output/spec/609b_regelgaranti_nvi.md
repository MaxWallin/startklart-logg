# 609b — Regelgarantin: NVI 3000-texten blir kand forekomst (ATL ur 609, som sparrades av fel id i prompten). Gren main. Ingen deploy.

Dagsession 2026-11-23. Max Godkanns 2026-11-23 regelandringen. 609 (074f5ce) gjorde rivningsguidens officiella namn men ATL sparrades: prompten hade fel id. Nu: id _kanda_forekomster (hookens harledning ur data/regler/_sparrar/kanda_forekomster.json). HEAD main 074f5ce. Ingen deploy, inga mejl, inget mot produktionen, VPS eller Neon.

## ATT — Regelgarantin
Lagg till forekomsterna av 'Ritningen följer branschstandarden NVI 3000 och ' (startklart/routes/eldstad.py:1181 och 1474) i data/regler/_sparrar/kanda_forekomster.json pa exakt samma satt (falt, normalisering, sortering) som befintliga poster; kalla 'Max beslut 2026-11-18 NVI 3000, regelandring godkand 2026-11-23'. Ingen annan post andras. Kor tests/test_regelgaranti_434.py och tests/test_regelgaranti*.py: grona. Sparrar hooken anda: STOPP, ga inte runt.

## ATU — Avslut
Commit 'Regelgaranti: NVI 3000-text kand forekomst (609b)' + push main. granska.py --session 609b --bas 074f5ce. Rapport output/korningar/609b/rapport.md: diff av kanda_forekomster.json, testslutrad. Sist: HEAD main, origin/main, git branch --show-current, git status, raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
