# 724 - Nattlig korning av iCloud-spegeln

## BJW - spegel

Nyckelord: spegel.

Steg 1 - MAL/spegel och MAL/vecka finns:
```
drwxr-xr-x@ 30 max  staff  960 Nov 30 01:21 /Users/max/Library/Mobile Documents/com~apple~CloudDocs/StartKlart-backup/spegel
drwxr-xr-x@  3 max  staff   96 Nov 29 23:48 /Users/max/Library/Mobile Documents/com~apple~CloudDocs/StartKlart-backup/vecka
```

Steg 2 - bash scripts/backup_icloud.sh klar inom timeout (Bash avslutad utan output).

Steg 3 - sista raden i output/backup_logg/icloud.log:
```
BACKUP_ICLOUD OK 2026-12-01 8.6G
```

du -sh pa spegeln:
```
8.6G	/Users/max/Library/Mobile Documents/com~apple~CloudDocs/StartKlart-backup/spegel
```

ls -la pa vecka (1 zip, hogst 4):
```
total 12085768
drwxr-xr-x@ 3 max  staff          96 Nov 29 23:48 .
drwxr-xr-x@ 4 max  staff         128 Dec  1 01:22 ..
-rw-r--r--  1 max  staff  6187912447 Nov 29 21:57 StartKlart_2026-11-29.zip
```

.env i spegeln (bara ls, innehall ej last):
```
-rw-r--r--  1 max  staff  575 Oct  4 15:12 /Users/max/Library/Mobile Documents/com~apple~CloudDocs/StartKlart-backup/spegel/.env
```

Status: OK

## Forslag

- Veckozip-mappen innehaller nu 1 fil (fran 2026-11-29). Skriptet rensar automatiskt bortom 4 st; ingen manuell atgard behovs.
- Spegeln har vuxit fran 8.3G (2026-11-30) till 8.6G (2026-12-01), inom forvantat spann.

## Git

HEAD main:
```
422daa29651562b684d945c0e5d2217a1782a69c
```

origin/main:
```
422daa29651562b684d945c0e5d2217a1782a69c
```

git status:
```
(tom - inga andringar)
```

VPS ej kontrollerad.
