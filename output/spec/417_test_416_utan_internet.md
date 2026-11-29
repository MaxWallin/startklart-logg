# Session 417 — Test 416 oberoende av internet (Chrome efter hela sviten). Dagtid pa main. Ingen deploy.

Bakgrund: deploy 415 STOPP i MP: hela sviten 3349 passed, 9 skipped, 3 failed (alla Chrome-Playwright). test_rokror_forifyllning_211 passed vid omkorning. tests/test_rattning_416.py::test_nockhojd_rad_visar_siffra_sadeltak_lahall och ::test_nockhojd_andras_nar_taklutning_justeras foll aven vid omkorning (wait_for_selector '#eldp4f.active' timeout). De gick igenom i 416 (fore sviten). Kand miljo (lardom 2026-10-28, 308/309): efter hela sviten nar Chrome pa Macen inte internet tills omstart. Misstanke: testen hamtar Leaflet (unpkg) och/eller Lantmateriets flygbild/byggnader over internet; ovriga Playwright-tester mockar detta.

Las om den har filen efter varje kontextsammanfattning. Rapportera under MX, MY, MZ, exakt de och inga andra.

## Regler
Som session 406 ## Regler (las output/spec/406_regelregister_kontrollplan.md). HELA SVITEN KORS INTE (pytest tests/ ar forbjudet, inte scripts/svit.sh). Macen startas inte om. Tillatet: andra tests/test_rattning_416.py (raden 'Tillatna testandringar' i prompten) — BARA testens uppsattning (page.route-mockar, fixturer, vantan), ingen assert-rad andras eller tas bort, inga tester tas bort eller skippas. Inga andra befintliga tester andras. Ingen produktkod andras. Sakerhetsspärren fran 413 ar aktiv. Hanger eller misslyckas git push: STOPP och rapportera; las aldrig inloggningsuppgifter, dod inga processer.

## MX — baslinje och orsak
Krav output/ko/415/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (alla 40 tecken). Baslinje. Kor de tva testerna med lokal server (KUNDFLODE=1) och logga vilka natverksanrop som gar utanfor 127.0.0.1 (page.on('request') i en tillfallig kopia under output/e2e_417/, inte i testfilen) och vilka som misslyckas. Jamfor med hur tests/test_steg4_rader_414.py och tests/test_frontend_klick.py mockar Leaflet/flygbild/Lantmateriet (grep page.route i tests/). Orsak i en mening. Skriv BASLINJE.

## MY — rattning
Gor tests/test_rattning_416.py hermetisk med samma mockar som ovriga Playwright-tester (Leaflet via page.route mot lokal kopia eller stubb, Lantmateriet/flygbild via befintliga fixturer) sa att inga anrop gar utanfor 127.0.0.1. Assert-raderna oforandrade (visa git diff av filen). Kor tests/test_rattning_416.py tre ganger i rad + tests/test_rokror_forifyllning_211.py + tests/test_steg4_rader_414.py + test_docs_storlek med lokal server: 0 failed, 0 skipped. Kontrollera i loggen fran MX-kopian att inga externa anrop sker efter rattningen. Nyckelord: hermetisk.

## MZ — avslut
Commit med STATUS.md i SAMMA commit ('## Session 417 (2026-11-06) — Test 416 utan internet' overst, 'Senast uppdaterad: 2026-11-06 (session 417)', under 20000 byte). Push main. spegla_docs.py. Servern stoppad. granska.py --session 417 --bas <HEAD fran MX, alla 40 tecken> sist; rapporten aven till output/korningar/417/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
