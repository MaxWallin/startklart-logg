# Kort granskning session 602

## COMMITS
c9d9427 Kommunspecifika handlingar (602)

## FALLNA KOMMANDON
- 2026-11-22T20:15:49Z exit=1 ps -E
- 2026-11-22T20:17:01Z exit=1 ls /Users/max/StartKlart/output/korningar/eldstad_lulea_ersnas_18_22_7d2b8fb1/
- 2026-11-22T20:17:11Z exit=2 grep -n OUTPUT_DIR /Users/max/StartKlart/startklart/config.py
- 2026-11-22T20:20:49Z exit=1 python3 -m pytest tests/test_zip_i_guide_och_mejl.py tests/test_mejl_facit.py tests/test_kundguide_j2.py tests/test_komm
- 2026-11-22T20:21:26Z exit=1 python3 -m pytest tests/test_kundguide_j2.py -v

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_kommunspecifika_handlingar_602.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ASE — Kartlagg
Status: OK
## ASF — Ratta
Status: OK
## ASG — Tester och bilder
Status: OK (med en AVVIKELSE ang. j2-parametrisering, se nedan)
## ASH — Avslut
Status: OK

## FORSLAG
- Spec ASG.1.d vs ASG.4 for 2580 i test_kundguide_j2: pa langre sikt bor 2580:s stegordnings-tester harmoniseras med ovriga kommuner (antingen brytas ut som 2580-specifika stegtester, eller mjukas upp i original-asserts). I 602 loste jag det med en subset-kodlista.
- test_kundguide_j2 test_sokanderoll_efter_bilagor forutsatter att alla kommuner har sokanderoll_steg. Kan omformuleras till att gaelle enbart kommuner dar sokanderoll_steg inte ar tom, sa 2580 (och framtida liknande) hanteras naturligt.
- `_plan_zip_entries` fallback-loopen kors nu bara nar profilen saknar falt_defs. Alla pilotkommuner har profil, sa fallback bara aktiveras om en kommun utan profil tillkommer — overvag att ta bort den helt om sa aldrig forvantas, och istallet markera okand kommun som 422 vid eldstad-generering.
HEAD lokalt (main): c9d9427bc420799e078c79e4a28778a22853ead0
origin/main (efter push): c9d9427bc420799e078c79e4a28778a22853ead0
VPS: ej kontrollerad (ingen deploy i 602)
SAMLAT: OK
