# 615d — Utskickspaketet Lahall om med ratt namn 'Lahäll 12:9'. Ingen kodandring. Ingen deploy.

Dagsession 2026-11-23. 615c AUV genererade output/utskick_2026-11-23/lahall/ med trakt 'LAHALL' (ASCII): namnruta och rubriker visar 'Lahall 12:9' / 'Täby Lahall 12:9'. Paketet ska skickas till kommuner som exempel och maste visa 'Lahäll 12:9'. Samma scenario: placement_lokal (5.31, 6.84), genomforing = eldstadens lage, rakt ovanfor, samma eldstad och skorsten som i output/utskick_2026-11-23/lahall/sammanfattning.json och 615c-rapporten.

## AUX — Generera om
Lokal server (MEJL_TRANSPORT=mock, starta bara om ingen lyssnar, stang den du startade). Generera med trakt 'LAHÄLL', block '12', enhet '9', kommun 0160, samma ovriga falt. Flytta den gamla mappen till output/utskick_2026-11-23/lahall_ascii/ (radera inte) och skriv det nya till output/utskick_2026-11-23/lahall/ (samma filnamn, bild_*.png 120 dpi, sammanfattning.json). Kontroll: pypdf-text for varje PDF: 'Lahäll 12:9' finns, 'Lahall' finns inte; fasadtexten har 'BFS 2024:7' och inte 'NVI 3000'. Oppna bild_fasad_blad1.png och bild_planritning.png med Read.
Undersok (bara las) var namnet tas ifran: anvands sokandens inmatning i stallet for Lantmateriets officiella beteckning? Redovisa fil:rad och forslag.

## AUY — Avslut
Inga commits. Rapport output/korningar/615d/rapport.md. Sist: HEAD main, git status, raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
