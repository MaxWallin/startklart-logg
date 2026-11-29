Byggsession 396 enligt forslaget i `output/spec/395_kartlaggning_resultat.md` (KA/KB/KC/KD/KE). `Tillatna testandringar: tests/test_frontend_klick.py, scripts/e2e_prod.py`.
Overvag att lagga till Playwright-test som kontrollerar att `.ruta-grid-rad` med `--rad-kolumner:4` faktiskt ger EN rad pa 390 × 844 (bounding box-test). Minskar risken for att framtida stilandringar bryter mobilvarianten utan att man upptacker det.
`scripts/e2e_prod.py`-defaulten `--rokkanal invandig` (rad 564) ar daterad: Max har bett om `befintlig`-forval i vara pilotflod efter session 128/394. Borde atminstone noteras i `docs/ref/kommuner_byggr.md` sa nya skript inte arvsatar defaulten.
HEAD lokalt: `e7bb0c36fa82742f8ab7062c6158822dad824f46`
origin/main: `e7bb0c36fa82742f8ab7062c6158822dad824f46`
VPS: ej kontrollerad.
