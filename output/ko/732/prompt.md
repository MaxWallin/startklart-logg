Session 732 - Deploy-godkant ssh-jobb (Max Godkanns kravs i chatten) mot ko-servern startklart-ko 37.27.46.167, INTE produktionen: kod (main 3d271af) + output/ + tva otrackade filer till servern, sedan hela sviten. Ingen kodandring.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Ingen specfil: denna prompt ar hela uppdraget. Finns output/ko/731/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt.

Bakgrund (731): 444 och 507 faller pa servern bara for att filer saknas i kopian (output/ och tva otrackade filer: config/playwright_mcp.json, lokal_hemligt/pilotkod_e2e.txt - Max Godkanns 2026-11-29 att hemligheter far kopieras). Playwright-timeouten 5000 ms kunde inte lokaliseras; den har sessionen tar fram testfil och rad. Macens svit pa 3d271af: 4734/0.

VIKTIGT: Serverkommandona nedan kors ORDAGRANT, ett per Bash-anrop, med prefixet bash scripts/k.sh (inget annat andras, inga extra flaggor, inga pipes efter). Andra ssh/scp/rsync-anrop an dessa far inte koras. Sparrar hooken ett av dem: STOPP och redovisa.

Regler i korthet: ALDRIG cd i Bash pa Macen. Sessionen kors utan fonster, ingen svarar pa fragor. All korning pa Macen via bash scripts/k.sh. Bash-anrop med rsync: timeout 600000 ms. Sviten kors INTE pa Macen. Produktionsservern (89.167.47.25) rors ALDRIG, ingen deploy, inga mejl, inga migrationer. .env och lokal_hemligt/ lases aldrig (filen kopieras bara). Ingen kod andras, inga commits. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Kor aldrig git credential, security, gh auth eller keychain-kommandon. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor, TaskOutput eller run_in_background; vanta med bash scripts/k.sh sleep 120 i forgrunden. Doda aldrig processer. Avsluta utan fragor.

Kommandon mot servern:
BKV - kopiera (i ordning):
rsync -a '--exclude=.git/' '--exclude=.venv/' '--exclude=output/' '--exclude=lokal_hemligt/' '--exclude=.env' '--exclude=node_modules/' '--exclude=__pycache__/' '--exclude=.DS_Store' /Users/max/StartKlart/ ko@37.27.46.167:/home/ko/StartKlart/
rsync -a '--exclude=natdiagnos/' '--exclude=*netlog*' '--exclude=*.jsonl' '--exclude=ko/' '--exclude=.DS_Store' /Users/max/StartKlart/output/ ko@37.27.46.167:/home/ko/StartKlart/output/
rsync -a /Users/max/StartKlart/config/playwright_mcp.json ko@37.27.46.167:/home/ko/StartKlart/config/playwright_mcp.json
rsync -a /Users/max/StartKlart/lokal_hemligt/pilotkod_e2e.txt ko@37.27.46.167:/home/ko/StartKlart/lokal_hemligt/pilotkod_e2e.txt
ssh ko@37.27.46.167 'ls -la /home/ko/StartKlart/output/dop/dryrun_502.csv /home/ko/StartKlart/output/spar/drift/LAGE.md /home/ko/StartKlart/config/playwright_mcp.json | cut -c1-60; grep -c "_kompakt_d" /home/ko/StartKlart/startklart/generators/kundguide.py'
BKW - sviten:
ssh ko@37.27.46.167 'cd /home/ko/StartKlart && date -u +%FT%TZ && PATH=/home/ko/StartKlart/.venv/bin:$PATH bash scripts/svit.sh 732'
ssh ko@37.27.46.167 'date -u +%FT%TZ; grep -E "FAS . START|FAS .+ RESULTAT|SVIT (RESULTAT|STOPP)" /tmp/svit_732.log; tail -c 300 /tmp/svit_732.log'
BKX - felanalys:
ssh ko@37.27.46.167 'grep -hE "^FAILED|^ERROR " /tmp/svit_732.log.fasA /tmp/svit_732.log.fasB1 /tmp/svit_732.log.fasB2 | cut -c1-200 | head -30'
ssh ko@37.27.46.167 'grep -h -B30 "TimeoutError: Page.wait_for_function" /tmp/svit_732.log.fasA /tmp/svit_732.log.fasB1 | grep -E "^tests/|^_+ test|wait_for_function" | head -30'
ssh ko@37.27.46.167 'ss -ltn | grep -c ":8000 " || true; ls -la /tmp/startklart_svit.pid 2>&1'

Uppgifter:
BKV: kopiera, redovisa stickprov (tre filer finns, _kompakt_d finns = koden ar 3d271af-niva).
BKW: kor BKW-start EN gang, sedan BKW-status + bash scripts/k.sh sleep 120 tills SVIT RESULTAT eller SVIT STOPP, hogst 90 min. Redovisa FAS A/B, SVIT RESULTAT, tid.
BKX: lista kvarvarande fel med testfil::testnamn och rad; for Playwright-timeouten: exakt fil, rad och vilket villkor som vantas pa. Bedomning: sviten gron pa servern ja/nej; om nej, vad nasta lokala session (733) ska ratta.

Beteckningar:
BKV - kopiera
BKW - sviten
BKX - felanalys

Nyckelord:
BKV: rsync
BKW: SVIT RESULTAT
BKX: rotorsak

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/732/rapport.md.
Rapportrad: BKV, BKW, BKX
Sist i rapporten: HEAD main pa Macen, git status pa Macen. VPS ej kontrollerad.
