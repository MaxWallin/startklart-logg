# Session 738 - Natt: rotorsak for instabila tester test_ordning_steg3_284 och test_ag2_pilotrutan. Analys, inga kod- eller testandringar. Gren natt/2026-12-02 (skapad i 737).

Las om den har filen efter varje kontextsammanfattning. Rapportera under BLL, BLM, exakt de och inga andra.

## Bakgrund
Backlog: test_ordning_steg3_284 foll under parallellism i 734 (ELD_VARUMARKEN 30 s; seriellt 11 passed). test_ag2_pilotrutan foll i 729c-sviten (Playwright, pilotrutan steg 1); seriell omkorning gav bara skipped (ingen server). Lardom: omkorning med SVIT_FILER=<fil> bash scripts/svit.sh <NNN> (server + Playwright startas); vanta med grep '^SVIT RESULTAT' /tmp/svit_738.log i forgrunden (bash scripts/k.sh sleep 60 mellan), aldrig .fasA, aldrig TaskOutput/run_in_background.

## BLL - omkorning
1. git checkout natt/2026-12-02 (finns den inte: STOPP), git status ren utom output/.
2. Hitta exakta filnamn (tests/test_ordning_steg3_284.py, tests/test_ag2_pilotrutan*.py). Las felutskrifterna i output/korningar/734/ och 729c/ (och /tmp/svit_734.log* om de finns).
3. Kor varje fil for sig 3 ganger: SVIT_FILER=<fil> bash scripts/svit.sh 738 (Bash-timeout 600000). Vanta pa SVIT RESULTAT innan nasta start. Hogst 60 min totalt; tiden slut = redovisa det som finns.
4. Redovisa per korning: passed/failed/skipped och tid; vid fel testnamn, rad, felrad.
Nyckelord: SVIT RESULTAT.

## BLM - rotorsak och forslag
1. Las testkoden och de routes/JS den vantar pa (ELD_VARUMARKEN-laddning, pilotrutans steg 1). Ange trolig rotorsak (t.ex. delad server/port, kallstart, fast timeout, ordningsberoende, Neon) med radnummer.
2. Forslag (genomfors INTE): minsta rattning som inte lattar villkoren (ingen hojd timeout som enda atgard utan skal, inga borttagna asserts, ingen skip), och om filen bor in bland kanda instabila i svit.sh/deployspecar.
3. Sist: git checkout main (ren), git branch --show-current (main), HEAD main, origin/main.
Nyckelord: rotorsak.
