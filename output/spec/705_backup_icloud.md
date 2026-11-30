# Session 705 - Daglig kopia av hela StartKlart till iCloud Drive (Max Godkanns 2026-11-29, inklusive hemligheter). Forsta korning nu.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BHU, BHV, BHW, exakt de och inga andra.

## Bakgrund
Max: alltid sakerhetskopierad, dagligen. 200 GB iCloud. Godkant: spegel varje natt + veckovis zip, 4 veckor sparas; inget raderas i spegeln nar nagot raderas pa Macen; .env och lokal_hemligt/ foljer med.
iCloud Drive pa Macen: /Users/max/Library/Mobile Documents/com~apple~CloudDocs/ (MAL nedan = <den>/StartKlart-backup).

## BHU - atkomst
1. ls -ld "/Users/max/Library/Mobile Documents/com~apple~CloudDocs" (redovisa om den finns). mkdir -p "<MAL>/spegel" "<MAL>/vecka". Skriv en testfil och ta bort den.
2. Nekas atkomst (Operation not permitted / TCC): STOPP for resten, redovisa felraden exakt (Claude ber Max ge kon Fullstandig skivatkomst).
Nyckelord: atkomst.

## BHV - skript och forsta korning
1. Skriv scripts/backup_icloud.sh (ren bash, set -euo pipefail):
   - rsync -a (INGEN --delete) /Users/max/StartKlart/ "<MAL>/spegel/" med --exclude='.venv/' --exclude='venv/' --exclude='__pycache__/' --exclude='*.pyc' --exclude='.pytest_cache/' --exclude='.playwright/' --exclude='node_modules/' --exclude='.DS_Store'.
   - Om idag ar sondag ELLER <MAL>/vecka saknar zip: skapa <MAL>/vecka/StartKlart_<AAAA-MM-DD>.zip av spegeln med ditto -c -k --sequesterRsrc --keepParent; behall de 4 nyaste zip-filerna, ta bort aldre (bara *.zip i <MAL>/vecka).
   - Skriv sista raden 'BACKUP_ICLOUD OK <datum> <du -sh spegel>' till /Users/max/StartKlart/output/backup_logg/icloud.log.
2. Kor skriptet (timeout 600000 ms per Bash-anrop; tar det langre: nohup bash scripts/backup_icloud.sh > /tmp/icloud_705.log 2>&1 & disown och vanta i forgrunden med sleep 60-loopar tills sista raden finns, hogst 60 minuter).
3. Redovisa: du -sh <MAL>/spegel, ls -la <MAL>/vecka, antal filer i spegeln (find | wc -l) mot kallan (samma exkluderingar), att .env finns i spegeln (ls -la, ALDRIG innehall).
Nyckelord: spegel.

## BHW - commit + mall
1. StartKlart: git add scripts/backup_icloud.sh; commit 'Ko 705: daglig kopia av StartKlart till iCloud Drive'; git push origin main (timeout 600000 ms).
Nyckelord: SAMLAT.
