# Kort granskning session 469

## COMMITS
ee0fc3b 469: fastighetstyp fran LM + tilluft lika for de tre rokkanaltyperna (KUNDFLODE=1)

## FALLNA KOMMANDON
- 2026-11-09T14:28:36Z exit=2 grep -n Bostad\; /Users/max/StartKlart/docs/ref/
- 2026-11-09T14:33:19Z exit=127 python -m pytest tests/test_fastighetstyp_tilluft_469.py -q --no-header
- 2026-11-09T14:33:49Z exit=1 python3 -m pytest tests/test_fastighetstyp_tilluft_469.py -q --no-header
- 2026-11-09T14:37:49Z exit=127 wait 23434
- 2026-11-09T14:43:02Z exit=1 python3 scripts/bilder_469.py
- 2026-11-09T14:44:05Z exit=1 python3 scripts/bilder_469.py
- 2026-11-09T14:51:38Z exit=1 git add STATUS.md docs/status_arkiv.md startklart/routes/eldstad.py startklart/rules/byggnadstyp.py static/index.html st

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_fastighetstyp_tilluft_469.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## UP (baslinje): OK
## UQ (andringar): OK
## UR (tester, bilder, avslut): OK

## FORSLAG
- Reservvagen (Komplementbyggnad/Ovrig byggnad) aktiveras i 0115 och 0117 pa provexemplen. Om detta visar sig ovanligt i produktion (de flesta bygganmaler skickas av bostadsbyggnadens agare), skulle en varning i UI "Byggnaden du valt ar inte en bostadsbyggnad — stamma det?" kunna hjalpa, men det laggs utanfor 469.
- JS- och Python-mappningen `bostad;sm*/fritidshus/flerbostadshus/flerfamilj` dubbelras. Nasta pass kan flytta till en gemensam konfig (JSON) om produkten skal lagga till fler mappningar. Nu racker spegel-logiken.
- `tilluft_resultat.png` visar steg 2 (placement kravs for resultatsida). Om riktig resultat-bild behovs: skripta en hard-codad placement_x/_y i `scripts/bilder_469.py` nar canvas ar renderat — inte nodvandigt for session 469.
