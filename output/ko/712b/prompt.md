Session 712b - Deploy-godkant ssh-jobb (Max Godkanns i chatten 2026-11-30 10:09; ersatter 712 som sparrades av k.sh) mot ko-servern startklart-ko 37.27.46.167, INTE produktionen: hela testsviten pa servern, tid och resultat mot Macen. Ingen kodandring.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/712_svit_pa_ko_servern.md (2070 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/712/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

VIKTIGT: I specen betyder 'inga uvicorn-processer' att ss-raknaren for port 8000 ar 0. Serverkommandona nedan kors ORDAGRANT, ett per Bash-anrop, med prefixet bash scripts/k.sh (inget annat andras, inga extra flaggor, inga pipes efter). Andra ssh/scp/rsync-anrop an dessa far inte koras. Sparrar hooken ett av dem: STOPP och redovisa.

Regler i korthet: ALDRIG cd i Bash pa Macen (absoluta sokvagar, git -C). Aldrig git stash/reset/clean/push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning pa Macen via bash scripts/k.sh. Sviten kors INTE pa Macen. Produktionsservern (89.167.47.25) rors ALDRIG, ingen deploy, inga mejl. .env och lokal_hemligt/ lases aldrig och visas aldrig. Ingen kod andras, inga commits, inga filer andras pa servern utom det sviten sjalv skriver. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Kor aldrig git credential, security, gh auth eller keychain-kommandon. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background; vanta med bash scripts/k.sh sleep 120 i forgrunden. Doda aldrig processer, varken pa Macen eller servern. Avsluta utan fragor.

Kommandon mot servern:
BIL:
ssh ko@37.27.46.167 'git -C /home/ko/StartKlart rev-parse --short HEAD; ss -ltn | grep -c ":8000 " || true; ls -la /tmp/startklart_svit.pid 2>&1; nproc'
BIM-start:
ssh ko@37.27.46.167 'cd /home/ko/StartKlart && date -u +%FT%TZ && PATH=/home/ko/StartKlart/.venv/bin:$PATH bash scripts/svit.sh 712'
BIM-status:
ssh ko@37.27.46.167 'date -u +%FT%TZ; grep -E "FAS . START|FAS .+ RESULTAT|SVIT (RESULTAT|STOPP)" /tmp/svit_712.log; tail -c 300 /tmp/svit_712.log'
BIN-fel:
ssh ko@37.27.46.167 'grep -hE "^(FAILED|ERROR) " /tmp/svit_712.log.fasA /tmp/svit_712.log.fasB1 /tmp/svit_712.log.fasB2 2>/dev/null | head -80'
BIN-stad:
ssh ko@37.27.46.167 'ss -ltn | grep -c ":8000 " || true; ls -la /tmp/startklart_svit.pid 2>&1'

Beteckningar:
BIL - forkontroll
BIM - sviten pa servern
BIN - felanalys och avslut

Nyckelord:
BIL: 8648e8f
BIM: SVIT RESULTAT
BIN: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/712b/rapport.md.
Rapportrad: BIL, BIM, BIN
Sist i rapporten: HEAD main pa Macen, HEAD pa servern (fran BIL), git status pa Macen. VPS ej kontrollerad.
