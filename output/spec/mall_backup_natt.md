# Mall: nattlig text-backup av output/ till startklart-logg (Max Godkanns 2026-11-29)

Nattchatten lagger varje natt ett kojobb output/ko/<NNN>/ med prompt.md enligt nedan (byt NNN och beteckningar). Ingen spec-fil behovs utover denna mall (ange denna fil som Specifikation, storlek med wc -c). Jobbet kors sist i natten, efter ovriga nattsessioner.

## Prompt (klistras, NNN byts)
Session NNN - Nattlig text-backup av output/ till startklart-logg. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/mall_backup_natt.md (<storlek> bytes). Las hela filen och kontrollera storleken med bash scripts/k.sh wc -c. Fel storlek: STOPP. Finns en annan PAGAR utan KLAR/AVBRUTEN i output/ko/: STOPP.

Regler: ALDRIG cd i Bash (git -C). Aldrig git stash/reset/clean/push --force. Bash-anrop med push: timeout 600000 ms. Bara /Users/max/startklart-logg andras (plus output/korningar/NNN/ och output/backup_logg/). Inget i StartKlart-repot committas. Inga tester, ingen deploy, inga mejl, inget mot servern. Las aldrig inloggningsuppgifter/.env/lokal_hemligt; inga credential-/security-/keychain-kommandon. Hanger push: STOPP. Status OK bara nar provat. Avsluta utan fragor.

Steg (beteckning X):
1. bash scripts/backup_logg.sh
2. python3 scripts/backup_logg_sakerhet.py /Users/max/startklart-logg/output ; exit 2 = STOPP (ingen commit), redovisa bara filnamn + radnummer.
3. git -C /Users/max/startklart-logg add -A; inga andringar = klart (Status: OK, 'inget nytt'). Annars commit 'Backup output/ <datum>' och git push EN gang.
4. Redovisa: antal andrade filer, git -C /Users/max/startklart-logg rev-parse HEAD origin/main, du -sh .git.
Nyckelord: SAMLAT.

## Nattchatten granskar
KLAR + HEAD = origin/main i startklart-logg -> rad i nattfilen. STOPP (sakerhet eller push) -> PushNotification till Max pa morgonen via morgonchatten.
