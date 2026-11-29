# Kort granskning session 234

## COMMITS
1256743 docs: uppdatera CLAUDE.md och STATUS.md
a7f4112 feat(session234): inlasning av rokrorsdiameter for 29 Jotul ur rokror_232.csv (21 x 150 mm, F 105-serien 125 mm)

## FALLNA KOMMANDON
- 2026-10-21T09:00:54Z exit=1 ls scripts/sok_neon.py scripts/db_query.py
- 2026-10-21T09:42:06Z exit=1 lsof -iTCP:8000 -sTCP:LISTEN -P

## SVITEN
- 2026-10-21T09:31:10Z  2457 passed, 1 skipped, 54 warnings in 1796.94s (0:29:56)
- 2026-10-21T09:39:34Z  2457 passed, 1 skipped, 54 warnings in 1796.94s (0:29:56)

## TESTANDRINGAR
- Write tests/test_skriv_rokror_234.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## NA — baslinje och kontroll fore (BASLINJE)
Status: OK
## NB — skript med torrkorning (torrkorning)
Status: OK
## NC — skrivning och kontroll (rokror_diameter_mm)
Status: OK
## ND — avslut (granska)
Status: OK

## FORSLAG
- Hamta Jotul F 164 och F 166 ur en PDF som uttryckligen listar dem (idag OSAKER). Nytta: 2 fler produkter far rokrorsdiameter. Risk: ingen manual har hittats pa documents.jotulgroup.com.
- Utred F 100 ECO.2 (150/125) och F 200 V2/F 205 V2 (144) — bada ar nu undantagna. Faststall vilket invandigt matt som ska skrivas (med Max). Nytta: 8 fler produkter. Risk: 144 ar ovanligt och kan krocka med segmentknappen i steg 2.
- I 320 FRL (frittstaende, pelletskamin): hamta manual ur tillaten kalla. Nytta: en fler. Risk: ingen tillaten kalla har hittats hittills.
HEAD lokalt: 1256743fc479b56cd5b64744ab29735db1f43115
HEAD origin/main: 1256743fc479b56cd5b64744ab29735db1f43115
VPS: ej kontrollerad.
