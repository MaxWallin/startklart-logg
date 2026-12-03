# Session 757 - Natt: logs/server.pid i .gitignore + omprova_pass2.py sedda-mangd. Gren natt/2026-12-03 (aldrig main). Ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BNO, BNP, BNQ, exakt de och inga andra.

## Bakgrund
Backlog [3, natt]: svit.sh/server.sh lamnar logs/server.pid (och logs/server.pid.<port>) otrackad efter SVIT_FILER-korning (738, 756). Backlog [3, natt]: scripts/skordare_290/omprova_pass2.py provar en kod tva ganger - en fil som flyttas till andra/.avvisad/ i forsta loopen provas igen i andra loopen (forslag 725). OBS: deploy 754 vantar; inget far committas eller pushas pa main.

## BNO - gren
1. git -C /Users/max/StartKlart status --porcelain: andringar utanfor output/ (utom otrackad logs/server.pid*) = STOPP. git fetch, git checkout main, git pull --ff-only, HEAD maste vara lika med origin/main. git checkout -b natt/2026-12-03, git push -u origin natt/2026-12-03 (EN gang). Finns grenen redan: git checkout natt/2026-12-03 och git pull --ff-only.
2. Skriv raden 'gren natt/2026-12-03' och HEAD.
Nyckelord: natt/2026-12-03.

## BNP - gitignore
1. Lagg EN rad 'logs/server.pid*' i .gitignore under '# Logs' (efter 'logs/server.log.*'). Inget annat i .gitignore andras.
2. Prov: git check-ignore -v logs/server.pid och logs/server.pid.8001 (bada ska matcha den nya raden). git ls-files logs/ far inte innehalla nagon server.pid (finns en spårad: STOPP, redovisa).
3. git diff .gitignore i rapporten.
Nyckelord: check-ignore.

## BNQ - omprova_pass2 sedda-mangd
1. scripts/skordare_290/omprova_pass2.py, funktionen omprova(): spara namnen som flyttas till AVVISAD_DIR i forsta loopen i en mangd (set) och hoppa over just de namnen i andra loopen. Inget annat beteende andras (samma utskrift, samma markor i .gjort/, samma flytt tillbaka for godkanda som lag i .avvisad/ fran tidigare korning).
2. Ny testfil tests/test_omprova_pass2_757.py (ingen befintlig test andras): tmp_path + monkeypatch av omprova_pass2.UT_DIR, AVVISAD_DIR, GJORT_DIR och omprova_pass2._prova (ingen natverkstrafik, ingen _hamta). Fall: (a) a.json i andra/ underkand -> flyttas till .avvisad/, provas EN gang (rader har en rad for 'a'), markor .gjort/a finns; (b) b.json i .avvisad/ fran start godkand -> flyttas till andra/, .gjort/b tas bort; (c) c.json i andra/ med skal (hamt_fel) -> ligger kvar.
3. Ordning: skriv testet FORST och kor det mot oandrad kod (bash scripts/k.sh python3 -m pytest -q tests/test_omprova_pass2_757.py): fall (a) ska falla (tva rader for 'a'). Andra sedan koden och kor igen: alla grona. Redovisa bada korningarna.
4. Hela sviten kors INTE. Kor dessutom befintliga tester som importerar skordare_290 (grep -l skordare_290 tests/*.py), om nagra finns; alla ska vara grona.
5. Commit pa natt/2026-12-03 med meddelandet '757 natt: logs/server.pid i gitignore + omprova_pass2 sedda-mangd' (bara .gitignore, scripts/skordare_290/omprova_pass2.py, tests/test_omprova_pass2_757.py). git push EN gang till origin natt/2026-12-03.
6. Sist: git checkout main (ren), git branch --show-current (main), HEAD main, origin/main, origin/natt/2026-12-03.
Nyckelord: SAMLAT.
