# Session 703 - Forsta backup, forsok 2: exkludera natdiagnos/netlog, tillat plan-filen, sakerhet, commit + push.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BHP, BHQ, BHR, exakt de och inga andra.

## Bakgrund
702: klon /Users/max/startklart-logg (tomt), rsync 36 MB, sakerhetskontrollen exit 2 med 43 traffar: 42 i output/natdiagnos/*netlog*.json (Chrome-natloggar - kan innehalla riktiga cookies/headers; ska ALDRIG till backup) och 1 i output/kartlaggning_700/plan.md rad 105 (planen beskriver monstret). Inga commits.

## BHP - filter
1. scripts/backup_logg.sh: lagg till --exclude='natdiagnos/' och --exclude='*netlog*' i rsync-raden (fore --exclude='*'). Lagg till --delete-excluded sa att redan speglade netlog-filer tas bort fran /Users/max/startklart-logg/output/.
2. scripts/backup_logg_sakerhet.py: lagg till /Users/max/startklart-logg/output/kartlaggning_700/plan.md i tillatelselistan (samma format som de 4 befintliga).
3. Kor backup_logg.sh. Kontrollera: find /Users/max/startklart-logg/output -name '*netlog*' | wc -l = 0 och ls /Users/max/startklart-logg/output/natdiagnos 2>&1 (ska saknas).
Nyckelord: filter.

## BHQ - sakerhet
Kor backup_logg_sakerhet.py. Exit 2: STOPP, ingen commit, redovisa filnamn + radnummer. Exit 0: fortsatt.
Nyckelord: sakerhet.

## BHR - commit och push
1. /Users/max/startklart-logg: git add -A; git commit -m 'Backup output/ 2026-11-29 (text, utan jsonl/binart/natloggar)'; git push -u origin HEAD:main EN gang (timeout 600000 ms). Hanger/fel: redovisa, STOPP.
2. git -C /Users/max/startklart-logg ls-remote origin; du -sh /Users/max/startklart-logg/.git; antal filer i commit (git -C ... ls-files | wc -l).
3. StartKlart: git add scripts/backup_logg.sh scripts/backup_logg_sakerhet.py; commit 'Ko 702/703: nattlig text-backup av output/ till startklart-logg'; git push origin main (timeout 600000 ms).
Nyckelord: SAMLAT.
