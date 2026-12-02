Session 738 - Natt: rotorsak for instabila tester test_ordning_steg3_284 och test_ag2_pilotrutan. Analys och omkorning, inga kod- eller testandringar. Gren natt/2026-12-02. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/738_natt_instabila_284_ag2.md (1946 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns en annan PAGAR utan KLAR eller AVBRUTEN i output/ko/: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar, git -C). Aldrig git stash, git reset, git clean eller push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Svit-anrop: Bash-timeout 600000 ms, vanta i forgrunden med bash scripts/k.sh sleep 60 och grep '^SVIT RESULTAT' /tmp/svit_738.log. Inga commits, ingen push, ingen merge. Inga andringar i kod, tester, config eller data; bara nya filer under output/korningar/738/. HELA SVITEN KORS INTE (bara SVIT_FILER med en fil i taget). Lokal server bara via svit.sh (MEJL_TRANSPORT=mock). Ingen deploy, inga mejl, inget mot servrar, VPS eller ssh. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Las aldrig .env eller lokal_hemligt/; kor aldrig git credential, security, gh auth eller keychain-kommandon. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor, TaskOutput eller run_in_background. Doda aldrig processer. Spara tokens. Avsluta utan fragor.

Beteckningar:
BLL - omkorning
BLM - rotorsak och forslag

Nyckelord:
BLL: SVIT RESULTAT
BLM: rotorsak

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/738/rapport.md.
Rapportrad: BLL, BLM
Sist i rapporten: HEAD main, origin/main, git branch --show-current (ska vara main), git status. VPS ej kontrollerad.
