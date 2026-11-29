Lägg till `startklart/data/byggnad_*/` och `startklart/data/fi_*/` i `.gitignore` i en separat husrensnings-commit — annars faller `baslinje.py` i varje session (`AVVIKELSE` i VH).
Tidsstämpelraderna "Senast uppdaterad: 2026-10-26 (session N)" i STATUS.md bumpas manuellt och det är lätt att glömma — ett litet skript som läser översta session-rubriken och synkar raden skulle fånga avvikelser automatiskt.
Spar-knappen på `/pilotkoder` saknar återkoppling vid framgång (lägg till en kort "Sparat" en sekund efter ny kod läggs till) — litet men förbättrar admin-UX märkbart för pilotpartner.
