# Session 712 - Ko-servern etapp 1b: hela sviten pa startklart-ko (37.27.46.167), tid och resultat mot Macen. Ingen deploy, ingen kodandring.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BIL, BIM, BIN, exakt de och inga andra.

## Bakgrund
711c KLAR: Ubuntu 24.04, ufw bara ssh, anvandare ko, /home/ko/StartKlart = 8648e8f, venv Python 3.12.3 (samma som produktionens Dockerfile python:3.12-slim; Macen 3.14.4), Playwright Chromium, test_skordare_621 63 passed. Macen: svit 4588/0 (691/699). scripts/svit.sh kor redan pytest-xdist -n 4 --dist=loadfile i tva faser (A, B med KUNDFLODE=1) och skriver SVIT RESULTAT i /tmp/svit_<NNN>.log. Pa servern kors den med venv forst i PATH. Endast serverkommandona i prompten far koras (hooken kraver ordagrant).

## BIL - forkontroll
1. Serverkommando BIL: HEAD 8648e8f, inga uvicorn-processer, ingen /tmp/startklart_svit.pid. Annat HEAD: STOPP.
2. Macens svittid: las output/korningar/699/rapport.md och 691/rapport.md; finns svitens tid angiven, redovisa den, annars 'okand'.
Nyckelord: 8648e8f.

## BIM - sviten pa servern
1. Serverkommando BIM-start (en gang). Skriver pid och logg.
2. Vanta: kor serverkommandot BIM-status, sedan bash scripts/k.sh sleep 120, upprepa tills raden 'SVIT RESULTAT' eller 'SVIT STOPP' finns, hogst 120 minuter. Utan resultat efter 120 min: redovisa sista statusen, STOPP (doda inget).
3. Redovisa: starttid och sluttid (UTC, ur statuskommandot), FAS A/B RESULTAT och SVIT RESULTAT, samt total tid i minuter.
Nyckelord: SVIT RESULTAT.

## BIN - felanalys och avslut
1. Serverkommando BIN-fel: felande testfiler (FAILED/ERROR-rader, hogst 80). Gruppera per orsak (t.ex. typsnitt/PDF, sokvag, macOS-specifikt, Neon/live_server-timeout, saknat systempaket). Ingen rattning, inga omkorningar.
2. Serverkommando BIN-stad: inga kvarvarande uvicorn-processer (servern stoppas av svit.sh; finns processer kvar: redovisa, doda inget).
3. Bedomning: kan sviten koras pa servern i stallet for pa Macen (ja/nej + skal). Forslag pa atgarder for avvikande tester.
Nyckelord: SAMLAT.
