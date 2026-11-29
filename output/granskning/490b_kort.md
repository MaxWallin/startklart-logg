# Kort granskning session 490b

## COMMITS
8a061ba 490b: skorstenarnas DoP skrivna till Neon (kandidat i stallet for utkast)

## FALLNA KOMMANDON
- 2026-11-11T08:53:44Z exit=1 python3 -c $'\nimport sys, json\nsys.path.insert(0, \'/Users/max/StartKlart\')\nfrom startklart.db import query\nrader =
- 2026-11-11T09:00:01Z exit=1 python3 output/korningar/489b/aterstall.py --dry-run

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_skriv_dop_489.py (HEAD)
  + ny: assert "status = 'kandidat'" in skriv_dop_489.SQL_UPDATE_STATUS

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## XN — baslinje, rattning, torrkorning
Status: OK.
## XO — skrivning och kontroll
Status: OK.
## XP — avslut
Status: OK.

## FORSLAG
- 490 lade in `_split_produktbeteckning` + `--utkast-modell`-flagga utan commit (forstorde av 490b:s andringar). Nu committas skriptet, testerna, dryrun_490.md/.csv, dryrun_490b.md/.csv ihop. Overvaga att dela ut `_split_produktbeteckning` till en egen modul om en annan tillverkare behover samma splitting.
- `omvardera_status.py` tror att 6 SMOOTH AIR ar verifierbara trots att de saknar DoP (bara katalog). Overvaga att lagga in en guard i `omvardera_status.py` som respekterar `kandidat` nar ingen DoP-rad finns i dokument-tabellen for produkten, och `kalla='schiedel_katalog'`. Gar bra att skjuta upp — statusen ligger kvar sa lange ingen kor `omvardera_status.py --apply`.
- NVI 3000-numret `DOPSE-T450-CPR-265403` matchar inte DoP-nummer-regexen (`startklart/data/dop_nummer_regex.json`? eller inbyggd). Overvaga att utoka regexen att ocksa acceptera `DOPSE-...` (svensk DoP-numrering).
- Specen namner "antal rader 28 (19 + 9 nya)" — `19 - 0 + 9 = 28` stammer, men en lasare kan undra. Kan forankras tydligare i framtida spec.
