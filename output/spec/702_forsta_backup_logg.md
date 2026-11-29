# Session 702 - Forsta backup av output/ (text) till privat repo startklart-logg. Max Godkanns 2026-11-29.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BHM, BHN, BHO, exakt de och inga andra. Plan: output/kartlaggning_700/plan.md.

## BHM - klon och spegling
1. Finns /Users/max/startklart-logg: anvand den (git -C ... status). Annars: git clone https://github.com/MaxWallin/startklart-logg.git /Users/max/startklart-logg (timeout 600000 ms). Tomt repo ar ok.
2. Skriv /Users/max/startklart-logg/.gitignore med: .env, lokal_hemligt/, *.log, *.jsonl, karantan/, .DS_Store.
3. Skriv scripts/backup_logg.sh i StartKlart (exakt rsync-raden ur planen b), MAL=/Users/max/startklart-logg/output, ingen commit/push i skriptet) och scripts/backup_logg_sakerhet.py (monster ur planen e; exit 2 vid traff; tillatelselista = de 4 dokumentationsfiler 700 BHI pekade ut, med fullstandig sokvag; skriver bara filnamn + radnummer, aldrig traffen). Kor skriptet.
Nyckelord: spegel.

## BHN - hemlighetskontroll
Kor backup_logg_sakerhet.py mot /Users/max/startklart-logg/output. Exit 2: STOPP, ingen commit, redovisa filnamn + radnummer. Exit 0: fortsatt.
Nyckelord: sakerhet.

## BHO - commit och push
1. I /Users/max/startklart-logg: git add -A; git commit -m 'Backup output/ 2026-11-29 (text, utan jsonl/binart)'; git push -u origin HEAD:main EN gang (timeout 600000 ms). Hanger/fel: redovisa, STOPP.
2. git -C /Users/max/startklart-logg ls-remote origin (antal refs) och du -sh .git.
3. I StartKlart: committa scripts/backup_logg.sh + scripts/backup_logg_sakerhet.py ('Ko 702: nattlig text-backup av output/ till startklart-logg') och git push origin main (timeout 600000 ms).
Nyckelord: SAMLAT.
