# 708 - Nattlig korning av iCloud-spegeln

## BIB - spegel

Status: OK
Nyckelord: spegel

Katalogerna fanns:
```
drwxr-xr-x@ 30 max  staff  960 Nov 29 23:48 /Users/max/Library/Mobile Documents/com~apple~CloudDocs/StartKlart-backup/spegel
drwxr-xr-x@  3 max  staff   96 Nov 29 23:48 /Users/max/Library/Mobile Documents/com~apple~CloudDocs/StartKlart-backup/vecka
```

Korning av `bash scripts/backup_icloud.sh` klar inom Bash-timeout (ingen nohup behovdes).

Sista raden i `output/backup_logg/icloud.log`:
```
BACKUP_ICLOUD OK 2026-11-30 8.3G
```

Spegelns storlek:
```
8.3G	/Users/max/Library/Mobile Documents/com~apple~CloudDocs/StartKlart-backup/spegel
```

Vecko-zip (hogst 4):
```
total 12085768
drwxr-xr-x@ 3 max  staff          96 Nov 29 23:48 .
drwxr-xr-x@ 4 max  staff         128 Nov 29 23:48 ..
-rw-r--r--  1 max  staff  6187912447 Nov 29 21:57 StartKlart_2026-11-29.zip
```

.env finns i spegeln (bara ls, innehall ej last):
```
-rw-r--r--  1 max  staff  575 Oct  4 15:12 /Users/max/Library/Mobile Documents/com~apple~CloudDocs/StartKlart-backup/spegel/.env
```

## Forslag

- Veckozippen fran 2026-11-29 ar ensam i vecka/. Nasta sondag (2026-12-06) laggs nasta zip till; efter fyra sondagar borjar skriptet rotera bort den aldsta. Ingen atgard kravs nu.

## HEAD

- HEAD main (lokalt): `01fe63438d5241638bedcb5d6a6a5da149c960c2`
- origin/main: `01fe63438d5241638bedcb5d6a6a5da149c960c2`
- `git status`: On branch main / Your branch is up to date with 'origin/main'. / nothing to commit, working tree clean
- VPS: ej kontrollerad (ingen deploy i denna session).
