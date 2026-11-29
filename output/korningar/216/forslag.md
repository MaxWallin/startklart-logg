Lagg till `--modell` och `--rokror` i `scripts/regression_kommuner.py` sa att framtida regression kan tacka fler eldstadsmodeller utan att kraven engangsskript.
Normalisera bort referenser till konkreta fastighets-koordinater i `_normalisera` — de slar igenom i guide_text just nu och kan ge falska diffar nar Lantmateri-API:erna byts.
Automatisera nattlig regression via cron med nya referenser nar koden ar stabil ett dygn, sa att regression kopplas till en schemalagd korning istallet for manuellt urval av referenskatalog.
