# Session 400 — Natt (kvallskon, beslut Max 2026-10-27): svit.sh startar lokal server FORE testinsamlingen och raknar 'errors'. Gren natt/2026-11-04. Ingen deploy.

Bakgrund: deploy 389 STOPP:ade pa 11 skipped — tests/test_ag2_pilotrutan.py:95 och :111 skippas ('kravs: localhost:8000 + playwright') nar servern inte svarar vid insamling; 390 gick igenom nar servern startades fore sviten. Ersatter 393 (AVBRUTEN av omstart 16:56). 342-rest: SVIT RESULTAT raknar inte 'N errors'.

Las om den har filen efter varje kontextsammanfattning. Rapportera under KJ, KK, KL, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md, docs/ref/ko.md och scripts/svit.sh forst. All korning via bash scripts/k.sh. Arbeta pa grenen natt/2026-11-04 (git switch -c natt/2026-11-04 fran main i KJ), push av grenen, ALDRIG main. Inga tester andras, tas bort eller skippas; inga andrade testforvantningar. Bara scripts/svit.sh, docs/ref/ko.md, STATUS.md och nya tester i tests/test_svit_sh_400.py far andras/skapas. Kor INTE hela sviten (den slar ut Chrome); prova svit.sh med en liten delmangd om skriptet tillater det (t.ex. miljovariabel for testurval), annars bara de nya testerna. Ingen deploy, inga mejl, inget mot startklart.ai eller servern, mot Neon bara SELECT. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Status OK bara nar det provats, exakt 'Status: OK'. Commit och push av grenen utan fraga. Avsluta utan fragor.

## KJ — baslinje och gren
git switch main, git pull --ff-only, HEAD = origin/main (visa alla 40 tecken). git switch -c natt/2026-11-04 (finns grenen redan fran 393: visa git log main..natt/2026-11-04; saknar den egna commits: git branch -D natt/2026-11-04 och skapa om fran main; har den commits: STOPP, bara KL). Visa var svit.sh kontrollerar/startar servern (rad) och hur SVIT RESULTAT byggs. Skriv BASLINJE.
Nyckelord: BASLINJE.

## KK — svit.sh
(1) Servern startas och /health = 200 verifieras (hogst 60 s) INNAN pytest startar; svarar den inte: 'SVIT STOPP: lokal server' och avsluta. (2) SVIT RESULTAT far falten passed, failed, errors, skipped; 'SVIT STOPP' aven nar errors > 0. (3) docs/ref/ko.md: kort stycke om andringen. Nya tester i tests/test_svit_sh_400.py (parsning av slutrad med och utan errors, ordning server fore pytest via statisk kontroll av skriptet). Kor de nya testerna + test_docs_storlek. Nyckelord: errors.

## KL — avslut
STATUS.md '## Session 400 (2026-11-04) — svit.sh: server före insamling, errors' overst, 'Senast uppdaterad: 2026-11-04 (session 400)', under 20000 byte; test_docs_storlek passerar. Commit pa grenen + git push -u origin natt/2026-11-04. Skriv output/natt/2026-11-04.md: vad som kordes, resultat, gren redo att sla ihop ja/nej. spegla_docs.py. granska.py --session 400 --bas <HEAD fran KJ, alla 40 tecken> sist; rapporten aven till output/korningar/400/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
