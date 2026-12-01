# Session 721 - Natt: gren natt/2026-12-01 + omkorning av 720c-felen fil for fil. Inga andringar, ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BJR och BJS, exakt dem och inga andra.

## Bakgrund
720c (hela sviten pa main 422daa2): SVIT RESULTAT passed=4673 failed=6 errors=9. Errors: 9 live_server-timeouter i tests/test_rivning_ui_439.py. Failed: tests/test_admin.py::test_godkann_grupp_fel_antal (Neon PoolTimeout, No route to host), 4 Playwright-timeouter i tests/test_rokror_stos150_282.py, 1 i tests/test_rattning_425.py. Ingen omkorning gjordes. Deploy 721 i morgon kraver att felen ar visade instabila.

## BJR - gren
1. git status: smutsigt utanfor output/ = STOPP. git fetch origin.
2. git checkout -b natt/2026-12-01 origin/main. HEAD ska vara 422daa2 (annat: STOPP). git push -u origin natt/2026-12-01 (Bash-timeout 600000 ms; hanger/misslyckas: STOPP).
3. Skriv raden 'gren natt/2026-12-01'.
Nyckelord: natt/2026-12-01.

## BJS - omkorning fil for fil
Pa grenen (samma kod som main 422daa2). En fil i taget, i denna ordning, varje fil EN gang:
1. tests/test_rivning_ui_439.py -> logg /tmp/svit_721a.log
2. tests/test_rokror_stos150_282.py -> /tmp/svit_721b.log
3. tests/test_rattning_425.py -> /tmp/svit_721c.log
4. tests/test_admin.py -> /tmp/svit_721d.log
Kommando (exempel fil 1): bash scripts/k.sh env SVIT_FILER=tests/test_rivning_ui_439.py bash scripts/svit.sh 721a
svit.sh startar i bakgrunden och svarar direkt. Vanta i forgrunden (sleep 30 per anrop) tills raden 'SVIT RESULTAT' finns i loggen, hogst 20 minuter per fil, innan nasta startas. 'SVIT KOR REDAN': vanta, starta inte parallellt.
Redovisa per fil: raderna FAS ... RESULTAT och SVIT RESULTAT, samt for varje fel testnamn + forsta felraden.
Mal: alla fyra filer failed=0 errors=0 -> skriv '720c-felen instabila: omkorda grona' och Status: OK. Faller nagot igen: AVVIKELSE, redovisa, ingen rattning, ingen ny omkorning.
Inga commits. Sist: git checkout main (ren).
Nyckelord: SVIT RESULTAT.
