Session 736 - Deploy-godkant ssh-jobb (Max Godkanns kravs i chatten) mot ko-servern startklart-ko 37.27.46.167, INTE produktionen: kod (main 2df5d6c eller senare) till servern, sedan hela sviten. Ingen kodandring.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Ingen specfil: denna prompt ar hela uppdraget. Finns output/ko/735/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt.

Bakgrund: forra serverkorningen gav 4729/1/25; enda fel test_fasad_forhandsvisning_463 (bild inom 5 s, riktig rendering). 734 (2df5d6c) mockar renderingen i det testet som ovriga tester i filen. output/ och de tva otrackade filerna finns redan pa servern. Kanda instabila under parallellism: tests/test_ordning_steg3_284.py (ELD_VARUMARKEN 30 s).

VIKTIGT: Serverkommandona nedan kors ORDAGRANT, ett per Bash-anrop, med prefixet bash scripts/k.sh (inget annat andras, inga extra flaggor, inga pipes efter). Andra ssh/scp/rsync-anrop an dessa far inte koras. Sparrar hooken ett av dem: STOPP och redovisa.

Regler i korthet: ALDRIG cd i Bash pa Macen. Sessionen kors utan fonster, ingen svarar pa fragor. All korning pa Macen via bash scripts/k.sh. Bash-anrop med rsync: timeout 600000 ms. Sviten kors INTE pa Macen. Produktionsservern (89.167.47.25) rors ALDRIG, ingen deploy, inga mejl, inga migrationer. .env och lokal_hemligt/ lases aldrig. Ingen kod andras, inga commits. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Kor aldrig git credential, security, gh auth eller keychain-kommandon. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor, TaskOutput eller run_in_background; vanta med bash scripts/k.sh sleep 120 i forgrunden. Doda aldrig processer. Avsluta utan fragor.

Kommandon mot servern:
BLF - kopiera kod (i ordning):
rsync -a '--exclude=.git/' '--exclude=.venv/' '--exclude=output/' '--exclude=lokal_hemligt/' '--exclude=.env' '--exclude=node_modules/' '--exclude=__pycache__/' '--exclude=.DS_Store' /Users/max/StartKlart/ ko@37.27.46.167:/home/ko/StartKlart/
ssh ko@37.27.46.167 'grep -c "fasad_forhandsvisning" /home/ko/StartKlart/tests/test_fasad_forhandsvisning_463.py; ls -la /home/ko/StartKlart/output/dop/dryrun_502.csv | cut -c1-40'
BLG - sviten:
ssh ko@37.27.46.167 'cd /home/ko/StartKlart && date -u +%FT%TZ && PATH=/home/ko/StartKlart/.venv/bin:$PATH bash scripts/svit.sh 736'
ssh ko@37.27.46.167 'date -u +%FT%TZ; grep -E "FAS . START|FAS .+ RESULTAT|SVIT (RESULTAT|STOPP)" /tmp/svit_736.log; tail -c 300 /tmp/svit_736.log'
BLH - felanalys:
ssh ko@37.27.46.167 'grep -h -E "^_+ test|^E  " /tmp/svit_736.log.fasA /tmp/svit_736.log.fasB1 /tmp/svit_736.log.fasB2 | cut -c1-200 | head -40'
ssh ko@37.27.46.167 'grep -h "SKIPPED" /tmp/svit_736.log.fasA | cut -c1-200 | head -40'
ssh ko@37.27.46.167 'ss -ltn | grep -c ":8000 " || true; ls -la /tmp/startklart_svit.pid 2>&1'

Uppgifter:
BLF: kopiera koden, redovisa stickprov.
BLG: kor BLG-start EN gang, sedan BLG-status + bash scripts/k.sh sleep 120 tills SVIT RESULTAT eller SVIT STOPP, hogst 90 min. Redovisa FAS A/B, SVIT RESULTAT, tid.
BLH: lista kvarvarande fel (testfil::testnamn, rad, felrad) och alla skip-skal; jamfor skip med Macens 21 (output/korningar/734/rapport.md). Bedomning: sviten gron pa servern ja/nej (fel bara i kanda instabila under parallellism = ja med AVVIKELSE).

Beteckningar:
BLF - kopiera
BLG - sviten
BLH - felanalys

Nyckelord:
BLF: rsync
BLG: SVIT RESULTAT
BLH: rotorsak

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/736/rapport.md.
Rapportrad: BLF, BLG, BLH
Sist i rapporten: HEAD main pa Macen, git status pa Macen. VPS ej kontrollerad.
