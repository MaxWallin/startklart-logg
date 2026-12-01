Session 714 - Deploy-godkant ssh-jobb (Max Godkanns kravs i chatten) mot ko-servern startklart-ko 37.27.46.167, INTE produktionen: Chrome till Playwright + output/ till servern, sedan hela sviten igen. Ingen kodandring.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Ingen specfil: denna prompt ar hela uppdraget. Finns output/ko/713/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt.

Bakgrund (713): av 405 failed/32 errors pa servern beror ca 400 pa att Playwright startar kanalen 'chrome' (/opt/google/chrome/chrome saknas), ca 15 pa att output/ inte kopierades. Kvar efter det vantas bara 4-6 tester med /Users/max-sokvagar och 2 riktiga AssertionError (test_os_kvalitet_444, test_nvi_kandidat_507) - de rattas INTE i denna session.

VIKTIGT: Serverkommandona nedan kors ORDAGRANT, ett per Bash-anrop, med prefixet bash scripts/k.sh (inget annat andras, inga extra flaggor, inga pipes efter). Andra ssh/scp/rsync-anrop an dessa far inte koras. Sparrar hooken ett av dem: STOPP och redovisa.

Regler i korthet: ALDRIG cd i Bash pa Macen. Sessionen kors utan fonster, ingen svarar pa fragor. All korning pa Macen via bash scripts/k.sh. Bash-anrop med apt, playwright install eller rsync: timeout 600000 ms. Sviten kors INTE pa Macen. Produktionsservern (89.167.47.25) rors ALDRIG, ingen deploy, inga mejl, inga migrationer. .env och lokal_hemligt/ lases aldrig. Ingen kod andras, inga commits. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Kor aldrig git credential, security, gh auth eller keychain-kommandon. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background; vanta med bash scripts/k.sh sleep 120 i forgrunden. Doda aldrig processer. Avsluta utan fragor.

Kommandon mot servern:
BIP - Chrome (i ordning):
ssh root@37.27.46.167 '/home/ko/StartKlart/.venv/bin/python -m playwright install --with-deps chrome'
ssh ko@37.27.46.167 'ls -la /opt/google/chrome/chrome && /opt/google/chrome/chrome --version'
BIQ - output/ (i ordning; natloggar och jsonl exkluderas av sakerhetsskal):
rsync -a '--exclude=natdiagnos/' '--exclude=*netlog*' '--exclude=*.jsonl' '--exclude=ko/' '--exclude=.DS_Store' /Users/max/StartKlart/output/ ko@37.27.46.167:/home/ko/StartKlart/output/
ssh ko@37.27.46.167 'du -sh /home/ko/StartKlart/output; ls /home/ko/StartKlart/output/dop/nvi | head -3; ls /home/ko/StartKlart/output/e2e_414 | head -3; git -C /home/ko/StartKlart status --short | wc -l'
BIR - sviten:
ssh ko@37.27.46.167 'cd /home/ko/StartKlart && date -u +%FT%TZ && PATH=/home/ko/StartKlart/.venv/bin:$PATH bash scripts/svit.sh 714'
ssh ko@37.27.46.167 'date -u +%FT%TZ; grep -E "FAS . START|FAS .+ RESULTAT|SVIT (RESULTAT|STOPP)" /tmp/svit_714.log; tail -c 300 /tmp/svit_714.log'
BIS - felanalys och stadning:
ssh ko@37.27.46.167 'grep -ohE "^tests/[A-Za-z0-9_/]+\.py:[0-9]+: [A-Za-z]+" /tmp/svit_714.log.fasA /tmp/svit_714.log.fasB1 | sed -E "s/:[0-9]+: / /" | sort | uniq -c | sort -rn | head -60'
ssh ko@37.27.46.167 'grep -hE "^E  " /tmp/svit_714.log.fasA /tmp/svit_714.log.fasB1 | cut -c1-160 | sort | uniq -c | sort -rn | head -40'
ssh ko@37.27.46.167 'ss -ltn | grep -c ":8000 " || true; ls -la /tmp/startklart_svit.pid 2>&1'

Uppgifter:
BIP: installera Chrome-kanalen, redovisa version. Misslyckas: STOPP.
BIQ: kopiera output/ (tar kanske 10-30 min), redovisa storlek och stickprov.
BIR: kor BIR-start EN gang, sedan BIR-status + bash scripts/k.sh sleep 120 tills SVIT RESULTAT eller SVIT STOPP, hogst 90 min. Redovisa FAS A/B och SVIT RESULTAT, start/slut och total tid.
BIS: gruppera kvarvarande fel per rotorsak (som 713). Bedomning: kvar bara kodandringsfel (G3/G4) ja/nej.

Beteckningar:
BIP - Chrome
BIQ - output
BIR - sviten
BIS - felanalys

Nyckelord:
BIP: chrome
BIQ: rsync
BIR: SVIT RESULTAT
BIS: rotorsak

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/714/rapport.md.
Rapportrad: BIP, BIQ, BIR, BIS
Sist i rapporten: HEAD main pa Macen, git status pa Macen. VPS ej kontrollerad.
