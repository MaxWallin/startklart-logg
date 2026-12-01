Session 713 - Deploy-godkant ssh-jobb (Max Godkanns kravs i chatten) mot ko-servern startklart-ko 37.27.46.167, INTE produktionen: LAS-BAR felanalys av sviten 712b (405 failed / 32 errors). Inga nya testkorningar, ingen kodandring.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Ingen specfil: denna prompt ar hela uppdraget. Finns output/ko/712b/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt.

Bakgrund: 712b korde svit.sh pa servern (9 min, Macen 4588/0): FAS A 4084 passed / 388 failed / 32 errors / 24 skipped, FAS B 59/17. Loggar pa servern: /tmp/svit_712.log.fasA, /tmp/svit_712.log.fasB1. OBS: migration 006 ar okord aven for Macens svit (samma Neon via .env) sedan 600 utan att sviten fallit - den ar alltsa INTE orsaken. Misstankta orsaker: output/ kopierades inte till servern, sokvagar /Users/max, typsnitt/PDF pa Linux, systempaket (GDAL), -n 4 pa 2 karnor.

VIKTIGT: Serverkommandona nedan kors ORDAGRANT, ett per Bash-anrop, med prefixet bash scripts/k.sh (inget annat andras, inga extra flaggor, inga pipes efter). Andra ssh/scp/rsync-anrop an dessa far inte koras. Sparrar hooken ett av dem: STOPP och redovisa.

Regler i korthet: ALDRIG cd i Bash pa Macen. Sessionen kors utan fonster, ingen svarar pa fragor. All korning pa Macen via bash scripts/k.sh. Inga tester kors, varken pa Macen eller servern. Produktionsservern (89.167.47.25) och Neon rors ALDRIG, ingen deploy, inga mejl, inga migrationer. .env och lokal_hemligt/ lases aldrig. Ingen kod andras, inga commits, inget andras pa servern. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup eller Monitor. Doda aldrig processer. Avsluta utan fragor.

Kommandon mot servern:
BIO (i ordning):
ssh ko@37.27.46.167 'grep -ohE "^tests/[A-Za-z0-9_/]+\.py:[0-9]+: [A-Za-z]+" /tmp/svit_712.log.fasA /tmp/svit_712.log.fasB1 | sed -E "s/:[0-9]+: / /" | sort | uniq -c | sort -rn | head -80'
ssh ko@37.27.46.167 'grep -hE "^E  " /tmp/svit_712.log.fasA /tmp/svit_712.log.fasB1 | cut -c1-160 | sort | uniq -c | sort -rn | head -60'
ssh ko@37.27.46.167 'grep -hoE "(FileNotFoundError|ModuleNotFoundError|OSError|TimeoutError|PermissionError).{0,140}" /tmp/svit_712.log.fasA /tmp/svit_712.log.fasB1 | sort | uniq -c | sort -rn | head -40'
ssh ko@37.27.46.167 'for m in /Users/max output/ font DejaVu Helvetica gdal proj Timeout live_server; do printf "%s " "$m"; grep -c "$m" /tmp/svit_712.log.fasA; done'
Pa Macen (las-bart):
bash scripts/k.sh grep -l "output/" -r tests --include=*.py
bash scripts/k.sh grep -l "/Users/max" -r tests startklart scripts --include=*.py

Uppgift BIO: kor kommandona, gruppera de 405 failed + 32 errors per ROTORSAK (antal tester per grupp, exempelfiler). For varje grupp: forslag pa atgard i en av tre klasser: (1) miljo pa servern (paket, typsnitt, kopiera mer data), (2) svit.sh/konfig (t.ex. -n efter nproc), (3) kodandring i tester eller produkt (sokvagar). Markera vilka som ar sakra att gora utan Max.
Nyckelord: rotorsak.

Beteckningar:
BIO - felanalys

Nyckelord:
BIO: rotorsak

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/713/rapport.md.
Rapportrad: BIO
Sist i rapporten: HEAD main pa Macen, git status pa Macen. VPS ej kontrollerad.
