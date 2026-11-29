Lägg in de 4-5 måtten i steg 2 under modellvalet när vi är redo att röra UI — kort rad per mått med `enligt prestandadeklarationen` som liten gråtext under måttblocket, inte per rad.
Backfilla `avstand_bak_brannbart_cm` och `avstand_sida_brannbart_cm` ur DoP eller installationsanvisningen — fält som finns i koden men saknar data i registret.
Rensa koden i `startklart/routes/produkter.py:46-75` från spec-nycklar som aldrig får värden (`avstand_*`, `rokror_diameter_mm` kommer via `stos_ytterdiameter_mm`-vägen), så backend-posten speglar det registret faktiskt levererar.
