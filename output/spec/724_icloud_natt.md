# 724 - Nattlig korning av iCloud-spegeln (Max Godkanns 2026-11-29 21:45: spegel varje natt + veckozip, 4 veckor)

Skriptet finns: scripts/backup_icloud.sh (705, main 01fe634). Det andras INTE i denna session. MAL = /Users/max/Library/Mobile Documents/com~apple~CloudDocs/StartKlart-backup.

## BJW - spegel
1. ls -ld "<MAL>/spegel" "<MAL>/vecka". Saknas nagon: STOPP (skriptet skapar inte iCloud-roten; redovisa).
2. Kor bash scripts/backup_icloud.sh (Bash-timeout 600000 ms). Tar det langre: nohup bash scripts/backup_icloud.sh > /tmp/icloud_724.log 2>&1 & disown, och vanta i forgrunden med sleep 60-loopar tills ny rad 'BACKUP_ICLOUD OK' finns i output/backup_logg/icloud.log, hogst 60 minuter.
3. Redovisa: sista raden i output/backup_logg/icloud.log, du -sh "<MAL>/spegel", ls -la "<MAL>/vecka" (hogst 4 zip), att .env finns i spegeln (bara ls -la, ALDRIG innehall).
Nyckelord: spegel.
