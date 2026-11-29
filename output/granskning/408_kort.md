# Kort granskning session 408

## COMMITS
7353fdf docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-05T17:01:16Z exit=1 python3 -m pytest tests/test_fasad_nvi3000_408.py -q
- 2026-11-05T17:01:55Z exit=1 python3 -m pytest tests/test_fasad_nvi3000_408.py -q
- 2026-11-05T17:03:33Z exit=1 python3 -m pytest tests/test_fasad_nvi3000_408.py -q
- 2026-11-05T17:09:45Z exit=2 python3 /Users/max/StartKlart/output/e2e_408/kor_eldstad_rutt.py
- 2026-11-05T17:11:12Z exit=1 python3 /Users/max/StartKlart/output/e2e_408/screenshots_fasadsteg.py
- 2026-11-05T17:17:37Z exit=1 git add STATUS.md docs/status_arkiv.md startklart/generators/fasadritning.py startklart/generators/kontrollplan_eldstad.

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_fasad_nvi3000_408.py (ny)
- Edit tests/test_kontrollplan_facit_406.py (HEAD)
  + ny: assert 'Datum' not in huvud_text, huvud_text

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## LK — baslinje och kartläggning
Status: OK
## LL — backend
Status: OK
## LM — ritning och fasadsteget
Status: OK
## LN — kontrollplanfixar och tester
Status: OK
## LO — bilder och avslut
Status: OK

## FORSLAG
1. Full_page-screenshot för iPhone-vy så NVI-raden syns under fold. Liten UI-regression (rad under fold osynlig på mobil).
2. Lägg till test för `_takbelaggning_hojd` med utanpåliggande skorsten + NVI-fallback (idag hårdkodad 1.0) så framtida ändringar inte bryter tyst.
3. Visa en ljusgrön 'Uppfyllt' / röd 'Under krav' indikator i fasadsteget även för beräknade värden (idag visas varning bara vid justerat värde under krav).
