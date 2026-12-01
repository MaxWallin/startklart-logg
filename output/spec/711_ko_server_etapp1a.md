# Session 711 - Ko-servern etapp 1a: grundinstallation av startklart-ko (37.27.46.167) + kod och miljo + ett testprov. Ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BIH, BII, BIJ, BIK, exakt de och inga andra.

## Bakgrund
Max 2026-11-29 Godkanns: egen server CCX13 (Hetzner, Helsingfors) for kon och testerna; .env + lokal_hemligt/ far kopieras dit (ssh-nyckel). Max bestallde 2026-11-30, nyckel 'max' (samma som Macen anvander mot produktionen). Plan: output/spec/plan_ko_server.md etapp 1. Denna session: server klar + kod + ett testprov. Parallell svit och jamforelse mot Macen = nasta session.
S = root@37.27.46.167 (forsta ssh: -o StrictHostKeyChecking=accept-new). Produktionsservern rors ALDRIG.

## BIH - forkontroll
ssh S 'uname -a; cat /etc/os-release | head -3; nproc; free -h; df -h /'. Redovisa. Annat OS an Ubuntu 24.04: AVVIKELSE, fortsatt. ssh nekas: STOPP (bara BIK-rapport).
Nyckelord: os-release.

## BII - grundinstallation (som root)
1. ssh S 'DEBIAN_FRONTEND=noninteractive apt-get update && DEBIAN_FRONTEND=noninteractive apt-get -y upgrade && DEBIAN_FRONTEND=noninteractive apt-get -y install python3 python3-venv python3-pip python3-dev git rsync ufw build-essential unattended-upgrades' (timeout 600000 ms).
2. Anvandare ko: ssh S 'id ko || adduser --disabled-password --gecos "" ko; mkdir -p /home/ko/.ssh; cp /root/.ssh/authorized_keys /home/ko/.ssh/; chown -R ko:ko /home/ko/.ssh; chmod 700 /home/ko/.ssh; chmod 600 /home/ko/.ssh/authorized_keys'. ko far INTE sudo.
3. ssh-harding: ssh S 'printf "PasswordAuthentication no\nKbdInteractiveAuthentication no\nPermitRootLogin prohibit-password\n" > /etc/ssh/sshd_config.d/10-startklart.conf && sshd -t && systemctl reload ssh'. sshd -t fel: ta bort filen, STOPP.
4. Brandvagg: ssh S 'ufw allow OpenSSH && ufw --force enable && ufw status verbose'.
5. Kontroll: ssh -o BatchMode=yes ko@37.27.46.167 'whoami' maste ge ko. Annars STOPP.
Nyckelord: ufw.

## BIJ - kod och miljo (som ko)
1. rsync -az fran Macen /Users/max/StartKlart/ till ko@37.27.46.167:/home/ko/StartKlart/ med --exclude='.venv/' --exclude='venv/' --exclude='output/' --exclude='node_modules/' --exclude='__pycache__/' --exclude='*.pyc' --exclude='.pytest_cache/' --exclude='.DS_Store'. .git, .env och lokal_hemligt/ foljer med (Max Godkanns). Innehallet i .env/lokal_hemligt LASES ALDRIG, bara ls -la. Efter: ssh ko@... 'chmod 600 /home/ko/StartKlart/.env; chmod -R go-rwx /home/ko/StartKlart/lokal_hemligt'.
2. ssh ko@... 'git -C /home/ko/StartKlart status --short | head; git -C /home/ko/StartKlart rev-parse --short HEAD' (ska vara samma som Macens HEAD).
3. venv: ssh ko@... 'python3 -m venv /home/ko/StartKlart/.venv && /home/ko/StartKlart/.venv/bin/pip install -q -U pip && /home/ko/StartKlart/.venv/bin/pip install -q -r /home/ko/StartKlart/requirements.txt' plus requirements-dev.txt om den finns (timeout 600000 ms). Redovisa python-version pa servern och pa Macen.
4. Playwright: ssh S 'cd /home/ko/StartKlart && .venv/bin/python -m playwright install-deps chromium' (som root, deps), sedan ssh ko@... '/home/ko/StartKlart/.venv/bin/python -m playwright install chromium'.
5. du -sh /home/ko/StartKlart pa servern.
Nyckelord: venv.

## BIK - testprov och avslut
1. ssh ko@... 'cd /home/ko/StartKlart && .venv/bin/python -m pytest -q tests/test_skordare_621.py 2>&1 | tail -3' (Macen 63 passed i 710). Redovisa sista raden. Inte grona: AVVIKELSE med felraderna, ingen rattning.
2. ssh ko@... 'cd /home/ko/StartKlart && .venv/bin/python -c "from playwright.sync_api import sync_playwright as p; b=p().start().chromium.launch(); print(b.version); b.close()"'. Redovisa.
3. Ingen commit i StartKlart behovs; inga filer andras pa Macen utom output/korningar/711/.
Nyckelord: SAMLAT.
