# Session 711c - Ko-servern etapp 1a (37.27.46.167)

Specifikation: output/spec/711_ko_server_etapp1a.md (3773 bytes, kontrollerad).
711b: KLAR finns, ingen spärr.

## BIH - forkontroll

Status: OK (os-release funnen)

```
Linux startklart-ko 6.8.0-151-generic #151-Ubuntu SMP PREEMPT_DYNAMIC Wed Nov 11 01:28:36 UTC 2026 x86_64 x86_64 x86_64 GNU/Linux
PRETTY_NAME="Ubuntu 24.04.5 LTS"
NAME="Ubuntu"
VERSION_ID="24.04"
2
               total        used        free      shared  buff/cache   available
Mem:           7.6Gi       401Mi       7.2Gi       4.7Mi       225Mi       7.2Gi
Swap:             0B          0B          0B
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        75G  1.1G   71G   2% /
```

## BII - grundinstallation

Status: OK (ufw aktivt, ko loggar in)

apt-get update + upgrade + install:
```
Running kernel seems to be up-to-date.
No services need to be restarted.
No containers need to be restarted.
No user sessions are running outdated binaries.
No VM guests are running outdated hypervisor (qemu) binaries on this host.
```

Anvandare ko (skapad):
```
id: 'ko': no such user
info: Adding user `ko' ...
info: Selecting UID/GID from range 1000 to 59999 ...
info: Adding new group `ko' (1000) ...
info: Adding new user `ko' (1000) with group `ko (1000)' ...
info: Creating home directory `/home/ko' ...
info: Copying files from `/etc/skel' ...
info: Adding new user `ko' to supplemental / extra groups `users' ...
info: Adding user `ko' to group `users' ...
```

ssh-hardening: sshd -t OK, reload OK (ingen output).

ufw:
```
Rules updated
Rules updated (v6)
Firewall is active and enabled on system startup
Status: active
Logging: on (low)
Default: deny (incoming), allow (outgoing), disabled (routed)
New profiles: skip

To                         Action      From
--                         ------      ----
22/tcp (OpenSSH)           ALLOW IN    Anywhere
22/tcp (OpenSSH (v6))      ALLOW IN    Anywhere (v6)
```

ko whoami:
```
ko
```

## BIJ - kod och miljo

Status: OK (venv skapad, 83 paket, playwright installerad)

rsync: OK (ingen output, standardbeteende).

ls -la + HEAD + git status:
```
total 176
drwxr-xr-x 18 ko ko  4096 Nov 29 18:53 .
drwxr-x---  5 ko ko  4096 Nov 30 08:41 ..
drwxr-xr-x  4 ko ko  4096 Nov 29 20:45 .claude
-rw-r--r--  1 ko ko    78 Nov  6 10:17 .dockerignore
-rw-------  1 ko ko   575 Oct  4 13:12 .env
-rw-r--r--  1 ko ko  1113 Nov 18 12:59 .env.example
drwxr-xr-x  7 ko ko  4096 Nov 30 08:13 .git
drwxr-xr-x  2 ko ko  4096 Oct  1 18:45 .githooks
-rw-r--r--  1 ko ko   872 Nov  5 15:32 .gitignore
drwx------  4 ko ko  4096 Nov 29 20:45 .playwright
-rw-r--r--  1 ko ko  8724 Nov 29 18:45 CLAUDE.md
-rw-r--r--  1 ko ko   543 Nov 28 12:39 Dockerfile
-rw-------  1 ko ko   120 Nov 11 11:22 Logga_in_Claude_Code.applescript
-rw-r--r--  1 ko ko  1730 Sep 24 13:39 README.md
-rw-r--r--  1 ko ko 19828 Nov 29 18:53 STATUS.md
drwxr-xr-x  3 ko ko  4096 Nov 29 14:04 config
drwxr-xr-x 18 ko ko  4096 Nov 22 22:43 data
drwxr-xr-x  7 ko ko  4096 Nov 29 20:45 docs
drwxr-xr-x  7 ko ko  4096 Nov  5 14:19 inbox
drwxr-xr-x  3 ko ko  4096 Nov 30 08:40 logs
drwx------  2 ko ko  4096 Oct 26 15:51 lokal_hemligt
drwxr-xr-x  2 ko ko  4096 Nov 22 10:38 migrations
-rw-r--r--  1 ko ko   189 May 29  2026 render.yaml
-rw-r--r--  1 ko ko    49 Oct 28 14:50 requirements-dev.txt
-rw-r--r--  1 ko ko   194 Oct  5 12:59 requirements.txt
drwxr-xr-x  7 ko ko 12288 Nov 29 20:47 scripts
drwxr-xr-x  8 ko ko  4096 May 27  2026 src
drwxr-xr-x 15 ko ko  4096 Nov 25 19:50 startklart
drwxr-xr-x  6 ko ko  4096 Nov 28 12:39 static
drwxr-xr-x  4 ko ko 28672 Nov 30 05:35 tests
8648e8f
 D output/kartlaggning_311/html/danderyd/358e6e475e0e_-och-miljo_energi_eldning_och_sotning_kaminer-och-eldstader_.txt
 D output/kartlaggning_311/html/danderyd/754d2de83d50_ygga-andra-riva_checklistor_checklista-eldstad-och-rokkanal_.txt
 D output/kartlaggning_311/html/danderyd/e7f6ee99b4f8_-miljo_bygga-andra-riva_exempelritningar-och-kontrollplaner_.txt
 D output/kartlaggning_311/html/norrtalje/1af963c6ea61_ten_privatperson_din-eldstad_brandskyddskontroll-av-eldstad_.txt
 D output/kartlaggning_311/html/norrtalje/1b6832806de0__sjalvservice_bygga-bo-miljo_eldstad-och-rokkanal_.txt
 D output/kartlaggning_311/html/norrtalje/204507aae4dc__.txt
 D output/kartlaggning_311/html/norrtalje/236357c3fb16_rivatperson_din-eldstad_nyinflyttad-till-bostad-med-eldstad_.txt
 D output/kartlaggning_311/html/norrtalje/86966e497f23_ddningstjansten_privatperson_din-eldstad_sotning-av-eldstad_.txt
 D output/kartlaggning_311/html/norrtalje/9cd0cb5c9cb8__sjalvservice_trygghet-sakerhet_egensotning-av-eldstad_.txt
 D output/kartlaggning_311/html/norrtalje/9da854443522_dstad_tidsintervall-frister-sotning-och-brandskyddskontroll_.txt
```

HEAD 8648e8f pa servern, matchar Macen. `D`-raderna kommer av att output/ exkluderats i rsync - forvantat.

venv-installation + paketantal:
```
Python 3.12.3
83
```

Python pa Macen: 3.14.4. Python pa servern: 3.12.3. AVVIKELSE: olika minor-versioner (3.14 vs 3.12). Forvantat enligt Ubuntu 24.04 (3.12) och macOS Homebrew (3.14). Ingen atgard.

playwright install-deps chromium: OK (apt-paketen redan installerade, Chromium-deps installerade).

playwright install chromium + du:
```
Chrome for Testing 159.0.8154.6 (playwright chromium v1255) downloaded to /home/ko/.cache/ms-playwright/chromium-1255
FFmpeg (playwright ffmpeg v1013) downloaded to /home/ko/.cache/ms-playwright/ffmpeg-1013
Chrome Headless Shell 159.0.8154.6 (playwright chromium-headless-shell v1255) downloaded to /home/ko/.cache/ms-playwright/chromium_headless_shell-1255
3.4G	/home/ko/StartKlart
```

## BIK - testprov och avslut

Status: OK (SAMLAT - 63 passed, playwright 159.0.8154.6)

pytest tests/test_skordare_621.py:
```
...............................................................          [100%]
63 passed in 0.22s
```

Forvantat: 63 passed (Macen 710). Fick: 63 passed. OK.

playwright version:
```
159.0.8154.6
```

## HEAD och status

HEAD Macen (main): 8648e8f
HEAD /home/ko/StartKlart (fran BIJ): 8648e8f
git status Macen: (ren)
VPS (produktion): ej kontrollerad.

## Forslag

- Python-skillnaden (3.14 pa Mac, 3.12 pa server) ar den normala Ubuntu 24.04 vs Homebrew. Oklart om det paverkar nasta sessions jamforelse; vart att dokumentera i plan_ko_server.md om det inte redan star dar.
- `git status` pa servern visar en lang lista "D output/kartlaggning_311/..." eftersom dessa filer ar trackade i git men exkluderades i rsync. Om det blir storande for framtida git-kommandon pa servern kan vi antingen (a) inkludera output/kartlaggning_311/ i rsyncen, eller (b) `git update-index --assume-unchanged` for dessa filer pa servern. Ingen atgard i denna session.
- Ingen deploy, ingen commit, inga mejl - enligt specen.
