# AVSLUTSRAPPORT session 294 — Lasande kontroll av VPS (PHP, uppdateringar)

Hetzner mejlade Max 2026-10-27 om tva kritiska PHP-sakerhetsluckor (php.net 2026-10-21). StartKlart kor Python (Dockerfile `FROM python:3.9-slim`) och anvander inte PHP, men Max godkande en lasande kontroll av servern. Fem ssh-kommandon mot `root@89.167.47.25`, ordagrant ur specen, en gang var. Ingen kod andrades, ingen deploy, inget installerades.

## WN — forkontroll (BASLINJE)

- `output/ko/293/KLAR` finns.
- `git switch main`:

```
Already on 'main'
Your branch is up to date with 'origin/main'.
```

- `git pull --ff-only`:

```
Already up to date.
```

- HEAD = origin/main:

```
2949194edab5e96242c91dd6d1d65c855b26b402
2949194edab5e96242c91dd6d1d65c855b26b402
```

Nyckelord: BASLINJE. Status: OK.

## WO — lasande kontroll (PHP)

(1) PHP pa vardsystemet:

```
INGEN_PHP_PA_VARDEN
```

(2) PHP i containern:

```
time="2026-10-27T12:34:24Z" level=warning msg="/opt/startklart/docker-compose.yml: the attribute `version` is obsolete, it will be ignored, please remove it to avoid potential confusion"
INGEN_PHP_I_CONTAINERN
```

(3) Korande containrar:

```
startklart-web startklart-web-1 Up 19 hours
```

(4) Ubuntu-version, karna, omstart:

```
Ubuntu 26.04 LTS
7.0.0-15-generic
/var/run/reboot-required
```

(5) Sakerhetsuppdateringar + head -60:

```
0
Listing...
apparmor/resolute-updates 5.0.2-0ubuntu1~26.04.1 amd64 [upgradable from: 5.0.0~beta1-0ubuntu7]
apport-core-dump-handler/resolute-updates 2.34.1-0ubuntu0.1 all [upgradable from: 2.34.0-0ubuntu2]
apport/resolute-updates 2.34.1-0ubuntu0.1 all [upgradable from: 2.34.0-0ubuntu2]
base-files/resolute-updates 14ubuntu6.2 amd64 [upgradable from: 14ubuntu6]
cloud-init-base/resolute-updates 26.2-0ubuntu1~26.04.1 all [upgradable from: 26.1-0ubuntu2]
cloud-init/resolute-updates 26.2-0ubuntu1~26.04.1 all [upgradable from: 26.1-0ubuntu2]
console-setup-linux/resolute-updates 1.237ubuntu3.1 all [upgradable from: 1.237ubuntu3]
console-setup/resolute-updates 1.237ubuntu3.1 all [upgradable from: 1.237ubuntu3]
containerd/resolute-updates 2.2.2-0ubuntu1.2 amd64 [upgradable from: 2.2.2-0ubuntu1.1]
dmidecode/resolute-updates 3.6-2ubuntu1 amd64 [upgradable from: 3.6-2build1]
dnsmasq-base/resolute-updates 2.92-1ubuntu0.5 amd64 [upgradable from: 2.92-1ubuntu0.4]
gir1.2-packagekitglib-1.0/resolute-updates 1.3.4-3ubuntu1.2 amd64 [upgradable from: 1.3.4-3ubuntu1]
grub-pc-bin/resolute-updates 2.14-2ubuntu2.1 amd64 [upgradable from: 2.14-2ubuntu2]
grub2-common/resolute-updates 2.14-2ubuntu2.1 amd64 [upgradable from: 2.14-2ubuntu2]
iproute2/resolute-updates 6.19.0-1ubuntu1.1 amd64 [upgradable from: 6.19.0-1ubuntu1]
keyboard-configuration/resolute-updates 1.237ubuntu3.1 all [upgradable from: 1.237ubuntu3]
libapparmor1/resolute-updates 5.0.2-0ubuntu1~26.04.1 amd64 [upgradable from: 5.0.0~beta1-0ubuntu7]
libaudit-common/resolute-updates 1:4.1.2-1ubuntu0.1 all [upgradable from: 1:4.1.2-1build1]
libaudit1/resolute-updates 1:4.1.2-1ubuntu0.1 amd64 [upgradable from: 1:4.1.2-1build1]
libnetplan1/resolute-updates 1.2-1ubuntu5.1 amd64 [upgradable from: 1.2-1ubuntu5]
libnss-systemd/resolute-updates 259.9-0ubuntu0.1 amd64 [upgradable from: 259.5-0ubuntu3.4]
libopeniscsiusr/resolute-updates 2.1.11-3ubuntu3.1 amd64 [upgradable from: 2.1.11-3ubuntu3]
libpackagekit-glib2-18/resolute-updates 1.3.4-3ubuntu1.2 amd64 [upgradable from: 1.3.4-3ubuntu1]
libpam-systemd/resolute-updates 259.9-0ubuntu0.1 amd64 [upgradable from: 259.5-0ubuntu3.4]
libsystemd-shared/resolute-updates 259.9-0ubuntu0.1 amd64 [upgradable from: 259.5-0ubuntu3.4]
libsystemd0/resolute-updates 259.9-0ubuntu0.1 amd64 [upgradable from: 259.5-0ubuntu3.4]
libudev1/resolute-updates 259.9-0ubuntu0.1 amd64 [upgradable from: 259.5-0ubuntu3.4]
mdadm/resolute-updates 4.5-5ubuntu1.1 amd64 [upgradable from: 4.5-5ubuntu1]
motd-news-config/resolute-updates 14ubuntu6.2 all [upgradable from: 14ubuntu6]
netplan-generator/resolute-updates 1.2-1ubuntu5.1 amd64 [upgradable from: 1.2-1ubuntu5]
netplan.io/resolute-updates 1.2-1ubuntu5.1 amd64 [upgradable from: 1.2-1ubuntu5]
open-iscsi/resolute-updates 2.1.11-3ubuntu3.1 amd64 [upgradable from: 2.1.11-3ubuntu3]
open-vm-tools/resolute-updates 2:13.0.10-1ubuntu1.1 amd64 [upgradable from: 2:13.0.10-1ubuntu1]
packagekit/resolute-updates 1.3.4-3ubuntu1.2 amd64 [upgradable from: 1.3.4-3ubuntu1]
python-apt-common/resolute-updates 3.1.0ubuntu1.1 all [upgradable from: 3.1.0ubuntu1]
python3-apport/resolute-updates 2.34.1-0ubuntu0.1 all [upgradable from: 2.34.0-0ubuntu2]
python3-apt/resolute-updates 3.1.0ubuntu1.1 amd64 [upgradable from: 3.1.0ubuntu1]
python3-distupgrade/resolute-updates 1:26.04.27 all [upgradable from: 1:26.04.18]
python3-netplan/resolute-updates 1.2-1ubuntu5.1 amd64 [upgradable from: 1.2-1ubuntu5]
python3-problem-report/resolute-updates 2.34.1-0ubuntu0.1 all [upgradable from: 2.34.0-0ubuntu2]
python3-software-properties/resolute-updates 0.120.1 all [upgradable from: 0.120]
qemu-guest-agent/resolute-updates 1:10.2.1+ds-1ubuntu3.3 amd64 [upgradable from: 1:10.2.1+ds-1ubuntu3]
rust-coreutils/resolute-updates 0.10.0-1ubuntu2~26.04.1 amd64 [upgradable from: 0.8.0-0ubuntu3]
snapd/resolute-updates 2.77.1+ubuntu26.04.2 amd64 [upgradable from: 2.76+ubuntu26.04.3]
software-properties-common/resolute-updates 0.120.1 all [upgradable from: 0.120]
sos/resolute-updates 4.11.2-0ubuntu0.1 all [upgradable from: 4.10.2-1]
systemd-cryptsetup/resolute-updates 259.9-0ubuntu0.1 amd64 [upgradable from: 259.5-0ubuntu3.4]
systemd-resolved/resolute-updates 259.9-0ubuntu0.1 amd64 [upgradable from: 259.5-0ubuntu3.4]
systemd-sysv/resolute-updates 259.9-0ubuntu0.1 amd64 [upgradable from: 259.5-0ubuntu3.4]
systemd/resolute-updates 259.9-0ubuntu0.1 amd64 [upgradable from: 259.5-0ubuntu3.4]
tmux/resolute-updates 3.6a-2ubuntu0.2 amd64 [upgradable from: 3.6a-2ubuntu0.1]
ubuntu-helper-virt-hwe/resolute-updates 1:10.2.1+ds-1ubuntu4.4 all [upgradable from: 1:10.2.1+ds-1ubuntu4]
ubuntu-pro-client-l10n/resolute-updates 38ubuntu0~26.04 amd64 [upgradable from: 37.2ubuntu0.1]
ubuntu-pro-client/resolute-updates 38ubuntu0~26.04 amd64 [upgradable from: 37.2ubuntu0.1]
ubuntu-release-upgrader-core/resolute-updates 1:26.04.27 all [upgradable from: 1:26.04.18]
ubuntu-virt/resolute-updates 1:10.2.1+ds-1ubuntu3.3 amd64 [upgradable from: 1:10.2.1+ds-1ubuntu3]
udev/resolute-updates 259.9-0ubuntu0.1 amd64 [upgradable from: 259.5-0ubuntu3.4]
```

Sammanfattning WO:
- PHP pa vard: nej (INGEN_PHP_PA_VARDEN).
- PHP i container: nej (INGEN_PHP_I_CONTAINERN).
- Antal vantande uppdateringar: ca 55 (ovriga paket enligt `apt list --upgradable | head -60`).
- Varav sakerhet (per `grep -c -i security`): 0 — alla upgradable-rader kommer fran `resolute-updates`-arkivet, inte `-security`.
- Omstart kravs: ja (`/var/run/reboot-required` satt). Appen kor i container, inget akut.
- Ubuntu-version: Ubuntu 26.04 LTS. Karna: 7.0.0-15-generic.
- Container: `startklart-web startklart-web-1 Up 19 hours`.

Hetzners PHP-varning galler inte StartKlarts stack (varken host eller container har PHP). Nyckelord: PHP. Status: OK.

## WP — avslut (granska)

- STATUS.md: `## ⏳ Session 294 (2026-10-27) — Lasande kontroll av VPS (PHP, uppdateringar). Ingen deploy, ingenting andras pa servern.` overst; `Senast uppdaterad: 2026-10-27 (session 294)`; session 291 flyttad till `docs/status_arkiv.md` overst.
- `tests/test_docs_storlek.py`:

```
.....                                                                    [100%]
5 passed in 0.09s
```

- STATUS.md storlek:

```
   16520 /Users/max/StartKlart/STATUS.md
```

- Commit och push:

```
[main 9788552] docs: session 294 lasande VPS-kontroll
 2 files changed, 23 insertions(+), 12 deletions(-)
   2949194..9788552  main -> main
```

- `scripts/granska.py --session 294 --bas 2949194edab5e96242c91dd6d1d65c855b26b402`:

```
SKREV /Users/max/StartKlart/output/granskning/294.md
```

Fallna kommandon enligt `output/granskning/294.md`: `(inga)`.

- Serverstatus och port 8000:

```
stoppad
PORT_8000_FRI
```

Nyckelord: granska. Status: OK.

## HEAD

- Lokal HEAD:

```
9788552ab19ca8adabef97313dd8ed5989e1c5c2
```

- origin/main:

```
9788552ab19ca8adabef97313dd8ed5989e1c5c2
```

- VPS (fran WO):
  - Container: `startklart-web startklart-web-1 Up 19 hours`.
  - Ubuntu 26.04 LTS, karna `7.0.0-15-generic`.
  - PHP: ingen pa host, ingen i container.
  - Vantande apt-uppdateringar: ca 55 ovriga, 0 raknade som sakerhet.
  - Omstart kravs: ja (reboot-required satt).
  - Deploy-commit i produktion (per CLAUDE.md): `1d43dc5` sedan 2026-10-26; lokal main ligger nu pa `9788552` (bara docs sedan deploy-baslinjen).

## Forslag

- Ingen `-security`-rad i `apt list --upgradable` — Ubuntu 26.04 LTS pa VPS:en verkar sakna `-security`-pocket i sources (allt kommer fran `resolute-updates`). Vart att kolla `/etc/apt/sources.list.d/` i ett senare arende sa att akuta sakerhetsrattningar inte missas. Nytta: tryggare uppdateringar. Risk: liten; bara lasande.
- `reboot-required` har statt satt i minst nagra dagar. Nar deploy sker nasta gang kan `reboot` planeras in samtidigt. Nytta: karnuppdatering appliceras. Risk: ~30 s nertid utanfor ombuds-tider.
- Docker-compose varnar om obsolet `version`-attribut i `/opt/startklart/docker-compose.yml`. Riskfri stadning. Nytta: tystare logg. Risk: ingen funktionell.
