# Session 731 - Ko-servern: orsak och rattning for test_os_kvalitet_444, test_nvi_kandidat_507 (AssertionError pa Linux) och Playwright-timeouten 5000 ms (714). Lokalt pa Macen, inget mot servern.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BKS, BKT, BKU, exakt de och inga andra.

## Bakgrund
Plan output/spec/plan_ko_server.md etapp 1. Sviten pa startklart-ko (Ubuntu 24.04, Python 3.12.3, Chromium) gav efter 714/715 bara tre kvarvarande fel: tests/test_os_kvalitet_444.py, tests/test_nvi_kandidat_507.py (AssertionError) och en Playwright-timeout 5000 ms. Underlag: output/korningar/712b/, 713/, 714/, 715/rapport.md och deras loggar. Macen (Python 3.14) ar gron. Mal: sviten gron pa bada, sedan etapp 2 (Max godkanner ssh-jobbet separat).

## BKS - orsak
Las rapporterna och felutskrifterna for de tre felen. Las testerna och koden de provar. Bestam orsaken for varje: plattformsberoende (sokvag, teckenkodning/locale, sorteringsordning, fontmatt, tidszon, Python-version 3.12 vs 3.14, filsystemets skiftlagesberoende), saknad fil i rsync-kopian, eller verkligt fel i koden. Prova lokalt det som gar: t.ex. LC_ALL=C, TZ=UTC, PYTHONHASHSEED, en Python 3.12-venv om den finns (installera inget globalt; skapa ingen venv om det kraver natverk utover pip). Redovisa bevis per fel.
Nyckelord: orsak.

## BKT - rattning
Ar orsaken i produktkoden eller i testens plattformsberoende (t.ex. hardkodad sokvag, beroende av sorteringsordning eller locale): ratta sa att testet provar samma sak pa bada plattformarna. Testforvantningar far inte smalnas; andras ett test redovisas diff och skal (testmandatet 2026-11-27). Ar orsaken en fil som saknas pa servern: ingen kodandring, skriv vilken fil och foreslagen rsync-andring. Playwright-timeouten: hoj INTE timeouten i blindo; ar det en riktig vantan som ar for kort pa en langsammare maskin far den hojas till hogst samma som ovriga tester i filen, med motivering.
Tillatna filer: tests/test_os_kvalitet_444.py, tests/test_nvi_kandidat_507.py, testfilen med Playwright-timeouten, och produktfilen de provar om felet ligger dar (redovisa). Inga andra filer. Ingen andring av data/regler/, static/, routes eller mejl.
Kor de andrade testfilerna och sedan HELA sviten EN gang: bash scripts/svit.sh 731, vanta i forgrunden med bash scripts/k.sh bash -c 'until grep -q "^SVIT RESULTAT" /tmp/svit_731.log; do sleep 20; done; grep -E "RESULTAT|STOPP" /tmp/svit_731.log | tail -8' (timeout 1800000 ms).
Nyckelord: passed.

## BKU - commit
Om nagot andrats: en commit pa main 'Ko 731: ko-servern - 444/507/timeout plattformsoberoende', push. Annars ingen commit. Skriv sist i rapporten exakt vilka kommandon ett kommande ssh-jobb (732, Max godkanner) ska kora pa startklart-ko for att bevisa gron svit (rsync av andrade filer + svit), ordagrant.
Nyckelord: SAMLAT.
