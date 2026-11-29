# Kort granskning session 489b

## COMMITS
cd342c3 489b: dry-run av DoP-skrivning till Neon + PDF:er till R2

## FALLNA KOMMANDON
- 2026-11-11T07:54:48Z exit=127 pdftotext -layout /Users/max/StartKlart/output/dop/nvi/nvi_dop_file_119.pdf -
- 2026-11-11T07:54:52Z exit=1 which pdftotext
- 2026-11-11T07:55:44Z exit=1 python3 -c $'\nimport os, sys, json\nsys.path.insert(0, \'/Users/max/StartKlart\')\nfrom startklart.db import query\nrad
- 2026-11-11T07:58:35Z exit=1 python3
- 2026-11-11T08:02:20Z exit=1 python3 /Users/max/StartKlart/output/korningar/489b/aterstall.py

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_skriv_dop_489.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## XH — baslinje
Status: OK.
## XI — NVI-utlasning och skrivskript
Status: OK.
## XJ — dry-run, avslut
Status: OK.

## FORSLAG
- Innan `--apply` koers i 490: R2-backend-koll (`STORAGE_BACKEND=r2` lokalt eller via produktion). Nu kors `exists` mot R2 direkt lokalt, vilket bekraftar att nycklarna finns/saknas som forvantat. Om 490 ska koras pa Hetzner-servern bor skriptet och fore.json kopieras dit forst.
- Pdftotext saknas pa denna Mac. Byt till pdfplumber ar redan gjort for 489b; ingen lokal paketinstallation behovs. Ingen atgard kravs om spec inte explicit kraver pdftotext.
- NVI 3000 T450 Combi delar DoP-nr med T450 (`DOPSE-T450-CPR-265403`). Flagga `samma_dop_nr_som_nvi3000_t450` lagras. Kan rapporteras till NVI (order@nvi.se) separat.
- Om Max vill ha `dedikerade kolumner` for `produktbeteckning/g_avstand_mm_kod/l_kod/material_tolkning/max_skorstenslangd_m` i tabellen `produkt` i stallet for jsonb-nycklar, kraever det en ny migration — ingen plan for det an.
