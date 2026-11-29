Session 695 - Pilotkontrollen 11/11 (MATRIS for 6 kommuner). Lokal commit pa main, ingen push, ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/695_pilotkontroll_11.md (1754 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/694/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash, aldrig git reset, aldrig git clean. INGEN git push (GitHub-token fornyas av Max). Lokal commit pa main utan fraga. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Bara scripts/pilotklart.py och testfilen pa raden Tillatna testandringar far andras (plus output/korningar/695/). Ingen deploy, inga mejl (MEJL_TRANSPORT=mock), inget mot servern, produktionen eller Neon-skrivningar. startklart/ och static/ rors inte. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Las aldrig inloggningsuppgifter eller .env (inte heller variabelnamn). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt, spara tokens. Avsluta utan fragor.

Tillatna testandringar: tests/test_pilotklart.py

Beteckningar:
BGX - MATRIS
BGY - tester och commit

Nyckelord:
BGX: MATRIS
BGY: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/695/rapport.md.
Rapportrad: BGX, BGY
Sist i rapporten: HEAD main, origin/main, git status. VPS ej kontrollerad.
