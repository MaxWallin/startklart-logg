Session 650 — Parkera okommitterade andringar fran 647 + 648 som patch, aterstall arbetskatalogen. Ingen commit pa main, ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/650_parkera_647_648.md (1558 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/649/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), ALDRIG git stash, aldrig git reset, aldrig git clean. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Inget committas eller pushas. Bara de fem namngivna filerna aterstalls/flyttas; inget annat i arbetskatalogen rors. Ingen deploy, inga mejl, inga kommandon mot servern eller VPS. Inga tester kors. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Avsluta utan fragor.

Beteckningar:
BBT — spara
BBU — aterstall

Nyckelord:
BBT: patch
BBU: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/650/rapport.md.
Rapportrad: BBT, BBU
Sist i rapporten: HEAD main, origin/main, git status, sedan raden SAMLAT. VPS ej kontrollerad.
