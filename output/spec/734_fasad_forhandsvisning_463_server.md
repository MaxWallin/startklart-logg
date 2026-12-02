# Session 734 - Ko-servern: test_fasad_forhandsvisning_463 (bild inom 5 s) faller pa servern. Orsak och rattning lokalt, inget mot servern.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BLA, BLB, BLC, exakt de och inga andra.

## Bakgrund
732: sviten pa startklart-ko 4729 passed / 1 failed / 25 skipped (Macen 4734/0/21). Enda felet: tests/test_fasad_forhandsvisning_463.py::test_bild_laddas_inom_5s_och_nockhojd_har_siffra, rad 123-126, wait_for_function 5000 ms pa '#eld-fv-img complete && naturalWidth > 0'. Kor i fas A (standardserver). Se output/korningar/732/rapport.md.

## BLA - orsak
Las testet och vad /api/eldstad/fasad_forhandsvisning gor (startklart/routes/, generators). Gor routen anrop utat (Lantmateriet, ortofoto, fastighetsdata, Neon) eller tung rendering? Mat lokalt tiden for samma anrop som testet gor (5 korningar, median och max) och vilka delar som tar tid (enkel tidtagning i ett hjalpskript, ingen kodandring). Bedom: (a) servern langsammare CPU/kall start, (b) utgaende natanrop fran Helsingfors langsammare/blockerat, (c) skillnad i miljo (fonter, saknat paket, env-variabel som saknas pa servern, t.ex. LM-nyckel i .env), (d) verkligt fel. Las ocksa 25 vs 21 skipped: lista skip-skalen lokalt (pytest -rs pa fas A-filerna med skip) och vilka 4 som troligen skippas extra pa servern (miljovillkor i skipif).
Nyckelord: orsak.

## BLB - rattning
Tillatet bara om orsaken ar testets miljoberoende (t.ex. testet anropar riktig extern tjanst som borde mockas som i ovriga tester i filen) eller saknad env pa servern (da ingen kodandring, beskriv vad servern behover). Testets krav '5 s' far INTE lattas (det ar produktkravet i namnet). Om testet beror pa ett externt natanrop som ovriga Playwright-tester mockar: mocka pa samma satt och redovisa diff. Tillatna filer: tests/test_fasad_forhandsvisning_463.py, scripts/svit_kundflode.txt (bara om testet hor till fas B enligt ovriga kundflodestesters monster - motivera). Kor filen och sedan HELA sviten EN gang (bash scripts/svit.sh 734; vanta i forgrunden: bash scripts/k.sh bash -c 'until grep -q "^SVIT RESULTAT" /tmp/svit_734.log; do sleep 20; done; grep -E "RESULTAT|STOPP" /tmp/svit_734.log | tail -8', timeout 1800000 ms).
Nyckelord: passed.

## BLC - commit
Om nagot andrats: en commit pa main 'Ko 734: test 463 oberoende av servermiljo', push. Annars ingen. Skriv ordagrant de serverkommandon ett kommande ssh-jobb (Max godkanner) behover (rsync av andrad fil eller env-atgard + svit), som 731 BKU.
Nyckelord: SAMLAT.
