# Session 420 — test_rattning_416 (2 Playwright-tester) gron aven efter hela sviten. Dagtid pa main. Ingen deploy.

Bakgrund: deploy 418 STOPP i NA: svit 3350 passed, 9 skipped, 2 failed — test_nockhojd_rad_visar_siffra_sadeltak_lahall och test_nockhojd_andras_nar_taklutning_justeras foll i sviten och vid omkorning (timeout 15000 ms pa '#eldp4f.active' i _oppna_till_steg4), trots att 417 gjorde dem hermetiska mot unpkg/OSM och de dar gick gront 3 ganger (efter 415:s svit). Alla andra Playwright-tester (t.ex. tests/test_steg4_rader_414.py, som ocksa gar till steg 4) ar grona i sviten. Orsaken ar alltsa i testets eget flode, inte i produkten.

Las om den har filen efter varje kontextsammanfattning. Rapportera under NI, NJ, NK, exakt de och inga andra.

## Regler
Som session 406 ## Regler (las output/spec/406_regelregister_kontrollplan.md). HELA SVITEN KORS INTE. Macen startas inte om. Tillatet: andra tests/test_rattning_416.py (raden 'Tillatna testandringar' i prompten) — BARA uppsattning och navigering (mockar, fixturer, vantan, hur steg 1-4 nas), ingen assert-rad andras eller tas bort, inga tester tas bort eller skippas, timeout-hojning ensam ar ingen rattning. Ingen produktkod andras. Sakerhetsspärren fran 413 ar aktiv. Hanger eller misslyckas git push: STOPP och rapportera; las aldrig inloggningsuppgifter, dod inga processer.

## NI — baslinje och orsak
Krav output/ko/418/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (alla 40 tecken). Baslinje. Kor de tva testerna nu (Chrome ar i samma lage som efter sviten) med lokal server KUNDFLODE=1 och en tillfallig kopia under output/e2e_420/ som loggar: varje request (ocksa 127.0.0.1) med status och tid, console-meddelanden, sidfel, och skarmbild vid timeout. Jamfor _oppna_till_steg4 med hur tests/test_steg4_rader_414.py nar steg 4 (radvis: mockar av /api/actions/kommunkrav, Lantmateriet-/fastighetsanrop, byggnadsval, placering). Kor ocksa testerna med pytest -n 4 tillsammans med tests/test_steg4_rader_414.py och tests/test_frontend_klick.py for att se om parallell korning (som i sviten) paverkar. Orsak i en mening med bevis. Skriv BASLINJE.

## NJ — rattning
Gor _oppna_till_steg4 lika robust som test_steg4_rader_414:s flode (samma mockar/fixturer; ateranvand helst samma hjalpfunktion om den finns i tests/conftest.py eller testfilen). Assert-raderna oforandrade (visa git diff). Kor: (a) tests/test_rattning_416.py tre ganger i rad, (b) en gang med -n 4 tillsammans med tests/test_steg4_rader_414.py tests/test_frontend_klick.py tests/test_rokror_forifyllning_211.py, (c) test_docs_storlek — alla med lokal server: 0 failed, 0 skipped. Nyckelord: stabil.

## NK — avslut
Commit med STATUS.md i SAMMA commit ('## Session 420 (2026-11-06) — Test 416 stabilt efter hela sviten' overst, 'Senast uppdaterad: 2026-11-06 (session 420)', under 20000 byte). Push main. spegla_docs.py. Servern stoppad. granska.py --session 420 --bas <HEAD fran NI, alla 40 tecken> sist; rapporten aven till output/korningar/420/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
