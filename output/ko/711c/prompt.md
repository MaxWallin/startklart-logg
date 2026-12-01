Session 711c - Deploy-godkant ssh-jobb (Max Godkanns i chatten 2026-11-30 09:13) mot NY server startklart-ko 37.27.46.167, INTE produktionen: etapp 1a grundinstallation, kod och miljo, ett testprov. Ersatter 711b (hooken sparrade 'ssh S').
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/711_ko_server_etapp1a.md (3773 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/711b/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

VIKTIGT: Specens 'ssh S'-rader ersatts av serverkommandona nedan. Kor dem ORDAGRANT, ett per Bash-anrop, med prefixet bash scripts/k.sh (inget annat andras, inga extra flaggor, inga pipes efter). Andra ssh/scp/rsync-anrop an dessa far inte koras. Sparrar hooken ett av dem: STOPP och redovisa.

Regler i korthet: ALDRIG cd i Bash pa Macen (absoluta sokvagar, git -C). Aldrig git stash/reset/clean/push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning pa Macen via bash scripts/k.sh. Bash-anrop med apt, pip, rsync eller playwright install: timeout 600000 ms. Produktionsservern (89.167.47.25) och Neon rors ALDRIG, ingen deploy, inga mejl. Kopiering av .env och lokal_hemligt/ ar godkand av Max, men innehallet LASES ALDRIG och visas aldrig (bara ls -la). Ingen kod andras, inga commits i StartKlart. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Kor aldrig git credential, security, gh auth eller keychain-kommandon. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup eller Monitor. Doda aldrig processer pa Macen. Avsluta utan fragor.

Kommandon mot servern:
BIH:
ssh -o StrictHostKeyChecking=accept-new root@37.27.46.167 'uname -a; head -3 /etc/os-release; nproc; free -h; df -h /'
BII (i ordning):
ssh root@37.27.46.167 'export DEBIAN_FRONTEND=noninteractive; apt-get update -q && apt-get -y -q upgrade && apt-get -y -q install python3 python3-venv python3-pip python3-dev git rsync ufw build-essential unattended-upgrades'
ssh root@37.27.46.167 'id ko || adduser --disabled-password --gecos "" ko; mkdir -p /home/ko/.ssh; cp /root/.ssh/authorized_keys /home/ko/.ssh/; chown -R ko:ko /home/ko/.ssh; chmod 700 /home/ko/.ssh; chmod 600 /home/ko/.ssh/authorized_keys'
ssh root@37.27.46.167 'printf "PasswordAuthentication no\nKbdInteractiveAuthentication no\nPermitRootLogin prohibit-password\n" > /etc/ssh/sshd_config.d/10-startklart.conf && sshd -t && systemctl reload ssh'
ssh root@37.27.46.167 'ufw allow OpenSSH && ufw --force enable && ufw status verbose'
ssh -o BatchMode=yes ko@37.27.46.167 'whoami'
Aterstallning (bara om sshd -t felar):
ssh root@37.27.46.167 'rm -f /etc/ssh/sshd_config.d/10-startklart.conf && systemctl reload ssh'
BIJ (i ordning):
rsync -az '--exclude=.venv/' '--exclude=venv/' '--exclude=output/' '--exclude=node_modules/' '--exclude=__pycache__/' '--exclude=*.pyc' '--exclude=.pytest_cache/' '--exclude=.DS_Store' /Users/max/StartKlart/ ko@37.27.46.167:/home/ko/StartKlart/
ssh ko@37.27.46.167 'chmod 600 /home/ko/StartKlart/.env; chmod -R go-rwx /home/ko/StartKlart/lokal_hemligt; ls -la /home/ko/StartKlart | head -40; git -C /home/ko/StartKlart rev-parse --short HEAD; git -C /home/ko/StartKlart status --short | head'
ssh ko@37.27.46.167 'python3 --version; python3 -m venv /home/ko/StartKlart/.venv && /home/ko/StartKlart/.venv/bin/pip install -q -U pip && /home/ko/StartKlart/.venv/bin/pip install -q -r /home/ko/StartKlart/requirements.txt && if [ -f /home/ko/StartKlart/requirements-dev.txt ]; then /home/ko/StartKlart/.venv/bin/pip install -q -r /home/ko/StartKlart/requirements-dev.txt; fi; /home/ko/StartKlart/.venv/bin/pip list 2>/dev/null | wc -l'
ssh root@37.27.46.167 '/home/ko/StartKlart/.venv/bin/python -m playwright install-deps chromium'
ssh ko@37.27.46.167 '/home/ko/StartKlart/.venv/bin/python -m playwright install chromium && du -sh /home/ko/StartKlart'
BIK (i ordning):
ssh ko@37.27.46.167 'cd /home/ko/StartKlart && .venv/bin/python -m pytest -q tests/test_skordare_621.py 2>&1 | tail -3'
ssh ko@37.27.46.167 'cd /home/ko/StartKlart && .venv/bin/python -c "from playwright.sync_api import sync_playwright; p = sync_playwright().start(); b = p.chromium.launch(); print(b.version); b.close(); p.stop()"'
Pa Macen (for jamforelse): bash scripts/k.sh python3 --version

Beteckningar:
BIH - forkontroll
BII - grundinstallation
BIJ - kod och miljo
BIK - testprov och avslut

Nyckelord:
BIH: os-release
BII: ufw
BIJ: venv
BIK: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/711c/rapport.md.
Rapportrad: BIH, BII, BIJ, BIK
Sist i rapporten: HEAD main pa Macen, HEAD i /home/ko/StartKlart pa servern (fran BIJ-kommandot), git status pa Macen. VPS ej kontrollerad.
