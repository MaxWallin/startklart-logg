# Rapport 759 - Nattlig korning av iCloud-spegeln

## BNS - spegel

Status: OK

Specfilens storlek:

```
     892 /Users/max/StartKlart/output/spec/759_icloud_natt.md
```

Enda PAGAR utan KLAR/AVBRUTEN i output/ko/ ar 759 (egen korning):

```
759
```

Steg 1 - MAL-kataloger finns:

```
drwxr-xr-x@ 30 max  staff  960 Dec  2 02:04 /Users/max/Library/Mobile Documents/com~apple~CloudDocs/StartKlart-backup/spegel
drwxr-xr-x@  4 max  staff  128 Dec  2 13:39 /Users/max/Library/Mobile Documents/com~apple~CloudDocs/StartKlart-backup/vecka
```

Steg 2 - bash scripts/backup_icloud.sh kord via bash scripts/k.sh. Processen slutade med exit code 0. Ny rad hittad efter forsta 60s-pollen.

Steg 3 - redovisning:

Sista raden i output/backup_logg/icloud.log:

```
BACKUP_ICLOUD OK 2026-12-03 9.1G
```

du -sh pa spegel:

```
9.1G	/Users/max/Library/Mobile Documents/com~apple~CloudDocs/StartKlart-backup/spegel
```

ls -la vecka (hogst 4 zip; 1 lokal zip + 2 iCloud-stubbar synliga, inom gransen):

```
total 13211752
drwxr-xr-x@ 5 max  staff         160 Dec  3 01:09 .
drwxr-xr-x@ 4 max  staff         128 Dec  3 01:20 ..
-rw-r--r--@ 1 max  staff         181 Nov 29 21:57 .StartKlart_2026-11-29.zip.icloud
-rw-r--r--@ 1 max  staff         181 Dec  2 01:47 .StartKlart_2026-12-02.zip.icloud
-rw-r--r--  1 max  staff  6764407050 Dec  3 01:19 StartKlart_2026-12-03.zip
```

.env finns i spegeln (bara ls, innehall ej last):

```
-rw-r--r--  1 max  staff  575 Oct  4 15:12 /Users/max/Library/Mobile Documents/com~apple~CloudDocs/StartKlart-backup/spegel/.env
```

Nyckelord: spegel.

## Forslag

- Veckozipen for 2026-11-30 och 2026-12-01 saknas i listan (bara 11-29, 12-02 och 12-03 finns). Skriptet raknar tydligen bara vissa veckodagar - om detta avviker fran "spegel varje natt + veckozip, 4 veckor" bor det tittas pa i en kommande session.
- Ingen granskningsfil for 759 i output/granskning/. Specen ror inte regler/kundtext/handlingar, sa regelexpert ar inte tillamplig har - men om Granskningskrav ska galla for alla spec bor det fastslas i specmallen.

---

HEAD main: `78e2d5f Ko 753: 0114 Upplands Vasby ej valbar tills ritmotor sektion/gavel (17 pilotkommuner)`
origin/main: `78e2d5f Ko 753: 0114 Upplands Vasby ej valbar tills ritmotor sektion/gavel (17 pilotkommuner)`

git status:

```
(ren - inga andringar)
```

VPS ej kontrollerad.
