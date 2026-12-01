# Session 720b - Verifiering av 720 (422daa2): fixturdiff granskad + hela sviten gron EN gang. Ingen kodandring om allt stammer. Ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BJO, BJP, exakt de och inga andra.

## Bakgrund
720 regenererade fixturerna tests/fixtures/kommunprofil_baslinje_571.json och tests/fixtures/skillnadsprofiler_fore_635.json efter 31 baslinjefel och korde sedan bara om de enskilda testerna, inte hela sviten. Regenererade fixturer kan dolja oavsiktliga andringar. 720 korde ocksa git stash/pop (forbjudet) - ingen skada rapporterad.

## BJO - fixturdiff
1. git diff 7156473..422daa2 -- tests/fixtures/: redovisa per kommun och nyckel vilka varden som andrats.
2. Tillatna andringar: bara 0162, 2380, 2580, 0186 (bilagor/dokument enligt produktbladsregeln, 0186 konstruktionshandling -> Ovriga bilagor, monteringsanvisning i Produktinformation) samt stegtexter som 717-720 andrat (sista knapp, Fyll i-tabell, kartpunkt). Annat: AVVIKELSE, redovisa exakt, ingen rattning, STOPP efter BJO (ingen commit).
3. git status ska vara ren fore start.
Nyckelord: fixtur.

## BJP - hela sviten
1. bash scripts/svit.sh 720b EN gang. Maste ge failed=0 errors=0; kanda instabila (Playwright 362, 473, 475, 541, live_server-timeouter) far koras om seriellt EN gang.
2. Ingen commit behovs om inget andrats. Andrades nagot: STOPP och redovisa.
Nyckelord: SVIT RESULTAT.
