**Markera flaky-testerna som flaky med retry eller isolera dem i egen svit** — `test_a7_0115_hacksta_wizard...`, `test_forvalt_nej_ger_samma_resultat_som_tidigare_nej` och `test_stop_frigor_porten` har fallit sporadiskt i tidigare sessioner (`test_stop_frigor_porten` har racet med portbindning; Playwright-testerna racer med chromium-processstart under last). Nytta: ren slutrad `0 failed` nar sviten korer orort; AVVIKELSE i rapporterna forsvinner. Risk: dolda regressions om markeringen gors fel.
**Lagg till pilotrutan (`#rv-pilot-info`) i rivningsflodet** — fortfarande kvar som forslag fran 244 och 246. Rivningens wizard saknar pilotrutan som eldstadsflodet har. Nytta: samma kundkontrakt genom hela resan. Risk: ingen.
**Kartlagg `attachments_page` for 0117 och 0162** med Max BankID + ByggR-dump — later `_steg_bilagor` for Osteraker och Danderyd anvanda ratt faltnamn (som 0160 redan gor) istallet for den allmanna `Handling`-kolumnen. Nytta: tydligare guide; forberedelse for ombudsmodell. Risk: engangsarbete.
HEAD lokalt: `18d91b27c412efd6e4352e5c077b4a299909c73d`
origin/main: `18d91b27c412efd6e4352e5c077b4a299909c73d`
VPS: ej kontrollerad.
