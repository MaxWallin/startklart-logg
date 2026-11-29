# 638 - Skydd del C1: rivningens klassning (_rvRakna) fran webblasaren till servern

Bakgrund: Max backlog i StartKlart OS, overst: 'Skydd del C: regellogiken fran webblasaren till servern + minifierad kod'. Kartlaggning 630 (output/korningar/630/rapport.md AXN.2/AXO e): (e1) static/js/rivning.js:136-158 _rvRakna() avgor fri/anmalan/lov ur inom, area, lovfri, kulturhist med trosklar pa klienten; (e2) avstandslogik eldstad.js:1346-1410; (e3) fasadsteg eldstad.js:410/2686; (g) minifiering. Denna session gor BARA e1, med bevis att resultatet ar identiskt. Gren main (git log -1 redovisas). Ingen deploy.

## BAL - facit fran nuvarande JS
1. Las rivning.js:_rvRakna och allt den anropar. Skriv output/korningar/638/facit.mjs som laddar funktionen ur rivning.js (utan att andra filen) och kor den i node over en matris av alla relevanta indata (inom ja/nej, area 0/49/50/50.1/120/250, lovfri ja/nej, kulturhist ja/nej, plus ovriga falt funktionen laser). Spara indata -> utdata som tests/fixtures/rivning_klassning_638.json. Finns inte node: STOPP.

## BAM - servern
1. Ny modul startklart/rules/rivning_klass.py med samma logik i Python (konstanter i modulen, inte i klienten) och ny route POST /api/rivning/klassificera (kraver pilotkod som ovriga /api/, raknas INTE mot taket) som tar samma falt och svarar {resultat, rubrik, text} exakt som klienten visar i dag.
2. rivning.js: _rvRakna ersatts av anrop till routen (async, samma UI-flode och samma texter; felmeddelande i befintligt felomrade om anropet misslyckas). Trosklar och regeltexter far inte finnas kvar i rivning.js (grep visar 0 traffar for trosklarna).
3. Hoj cacheversionen i static/index.html (samma strang pa alla stallen).

## BAN - prova
Ny testfil tests/test_rivning_klass_638.py: Python-funktionen ger exakt facit for varje rad i fixturen; routen svarar 401 utan cookie med PILOTSPARR=1 och samma resultat med. Kor dessutom alla befintliga rivningstester (grep -l rivning tests/) mot lokal server (bash scripts/server.sh start KUNDFLODE=1) och tests/test_frontend_kontrakt.py, tests/test_cacheversion_519.py, tests/test_entreprenor_bara_namn_591.py. Sedan EN gang bash scripts/svit.sh 638 och redovisa SVIT RESULTAT. Mal failed 0 (362/475/463 far falla och redovisas).

## BAO - avslut
Commits: facit, server+klient, tester. Push. Rapport till output/korningar/638/rapport.md med grep-beviset att trosklarna ar borta ur rivning.js. Sist: HEAD main, origin/main, git branch --show-current, raden SAMLAT. VPS ej kontrollerad.
