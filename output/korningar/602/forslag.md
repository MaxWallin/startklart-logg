Spec ASG.1.d vs ASG.4 for 2580 i test_kundguide_j2: pa langre sikt bor 2580:s stegordnings-tester harmoniseras med ovriga kommuner (antingen brytas ut som 2580-specifika stegtester, eller mjukas upp i original-asserts). I 602 loste jag det med en subset-kodlista.
test_kundguide_j2 test_sokanderoll_efter_bilagor forutsatter att alla kommuner har sokanderoll_steg. Kan omformuleras till att gaelle enbart kommuner dar sokanderoll_steg inte ar tom, sa 2580 (och framtida liknande) hanteras naturligt.
`_plan_zip_entries` fallback-loopen kors nu bara nar profilen saknar falt_defs. Alla pilotkommuner har profil, sa fallback bara aktiveras om en kommun utan profil tillkommer — overvag att ta bort den helt om sa aldrig forvantas, och istallet markera okand kommun som 422 vid eldstad-generering.
HEAD lokalt (main): c9d9427bc420799e078c79e4a28778a22853ead0
origin/main (efter push): c9d9427bc420799e078c79e4a28778a22853ead0
VPS: ej kontrollerad (ingen deploy i 602)
SAMLAT: OK
