Session 749b - Cacheversion-bump i static/index.html + commit/push av 749:s ostagade andringar (Fas B komplettering). Lokalt pa Macen. Inget mot servern, ingen deploy, inga mejl.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/749b_cacheversion_commit.md (1112 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns en annan PAGAR utan KLAR eller AVBRUTEN i output/ko/: STOPP direkt.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar, git -C). Aldrig git stash, reset, clean, checkout/restore av filer, rebase eller push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Bara static/index.html (cacheversion) far andras utover 749:s redan ostagade filer. Svit-anrop: Bash-timeout 600000 ms, vanta i forgrunden med bash scripts/k.sh sleep 60 och grep '^SVIT RESULTAT' /tmp/svit_749c.log, aldrig .fasA. Inga ssh/scp/rsync, ingen deploy, inga mejl, inget mot produktionen. Tester tas aldrig bort, hoppas aldrig over och smalnas aldrig. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor, TaskOutput eller run_in_background. Doda aldrig processer; las aldrig inloggningsuppgifter eller .env. Hanger git push: STOPP. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. output/ko/ rors inte. Commit och push utan fraga, avsluta utan fragor.

Beteckningar:
BMV - cacheversion och commit

Nyckelord:
BMV: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/749b/rapport.md.
Rapportrad: BMV
Sist i rapporten: HEAD lokalt, origin/main, git status. VPS och startklart-ko ej kontrollerade.
