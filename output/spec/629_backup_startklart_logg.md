# 629 - Steg 0 backup: nattlig push av arbetsfiler till privat repo startklart-logg

Bakgrund: plan v2 steg 0 (Max Godkanns 2026-11-24). Max har skapat repot startklart-logg pa GitHub (2026-11-25). Kartlaggning: output/korningar/626/rapport.md (klass B ~12 MB). Inga hemligheter far nagonsin hamna i repot.

## AXJ - repo och kontroll
1. Ta reda pa agaren ur git remote get-url origin i /Users/max/StartKlart (MaxWallin). Repo-URL: https://github.com/MaxWallin/startklart-logg.git.
2. Kontrollera att repot ar PRIVAT: anonym curl -s -o /dev/null -w '%{http_code}' https://github.com/MaxWallin/startklart-logg ska ge 404. Ger den 200: STOPP (publikt repo, inget pushas).
3. Klona till /Users/max/StartKlart-logg (syskonmapp, utanfor huvudrepot). Finns mappen: anvand den om origin ar ratt, annars STOPP. Hanger eller nekas clone/push: STOPP direkt, las aldrig inloggningsuppgifter.

## AXK - skript
Skapa scripts/natt/push_logg.sh i huvudrepot (bash, set -euo pipefail, absoluta sokvagar):
- rsync --delete (bara dessa) fran /Users/max/StartKlart till /Users/max/StartKlart-logg: output/ARBETSSATT.md, output/STRATEGI.md, output/beslutslogg.md, output/spec/, output/natt/, output/docs/, output/mockups/, docs/screenshots/, output/korningar/*/rapport.md (bara rapport.md, struktur korningar/<NNN>/rapport.md), ~/Library/LaunchAgents/ai.startklart.*.plist (till launchd/), STATUS.md, CLAUDE.md.
- Uteslut alltid: .env*, lokal_hemligt/, *.pem, *.key, *.p12, claude.jsonl, k.log, filer > 20 MB.
- Hemlighetssparr fore commit: grep -rIlE i kopian efter 'BEGIN [A-Z ]*PRIVATE KEY|ghp_[A-Za-z0-9]{20,}|github_pat_|AKIA[0-9A-Z]{16}|sk-ant-|postgres(ql)?://[^ ]*:[^ ]*@|_SECRET=[^ <]|_TOKEN=[^ <]|_PASSWORD=[^ <]'. Traff: skriv bara filnamnen till logg, ingen commit, exit 3. Visa aldrig traffens innehall.
- Storlekssparr: du -sm av kopian (utan .git) > 100: ingen commit, exit 4.
- git add -A; commit bara om andringar: 'logg: <ISO-datum>'; git push origin HEAD:main. Logg till output/ko/push_logg.log (tid, antal filer, MB, exit).
Kor skriptet en gang. Redovisa exit, antal filer, MB och git log --oneline -1 i StartKlart-logg. Exit 3: redovisa filnamnen, STOPP (inget pushat).

## AXL - nattlig korning
Skapa scripts/launchd/ai.startklart.logg.plist efter monster av befintliga ai.startklart.*.plist (StartCalendarInterval Hour 4 Minute 40, ProgramArguments /bin/bash /Users/max/StartKlart/scripts/natt/push_logg.sh, loggar till output/ko/). Kopiera till ~/Library/LaunchAgents/ och ladda med launchctl bootstrap gui/$(id -u) <plist>. Nekas det: redovisa, STOPP (rors inte vidare). Visa launchctl print gui/$(id -u)/ai.startklart.logg | head -20.

## AXM - avslut
Commit pa main: scripts/natt/push_logg.sh + scripts/launchd/ai.startklart.logg.plist ('Backup till startklart-logg (629)'), git push origin main. HELA SVITEN KORS INTE. Rapport enligt CLAUDE.md till output/korningar/629/rapport.md. Sist: HEAD main, origin/main, git branch --show-current, raden SAMLAT. VPS ej kontrollerad.
