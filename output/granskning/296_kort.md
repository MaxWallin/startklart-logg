# Kort granskning session 296

## COMMITS
2f51d5b feat(session296): 11 Jotul 150 mm enligt tillverkarens mejlsvar

## FALLNA KOMMANDON
- 2026-10-27T13:29:58Z exit=1 lsof -nP -iTCP:8000 -sTCP:LISTEN

## SVITEN
- 2026-10-27T13:27:35Z  2755 passed, 5 skipped, 57 warnings in 2282.90s (0:38:02)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Write tests/test_skriv_rokror_296.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## WQ — baslinje och kontroll fore
Status: OK.
## WR — skript med torrkorning
Status: OK.
## WS — skrivning och kontroll
Status: OK.
## WT — avslut
Status: OK.

## FORSLAG
1. `F 100 ECO.2` behover en kort textfix i steg 2 ("125 mm gar ocksa") — ska goras i egen kodsession enligt specen.
2. `scripts/skriv_rokror_296.py` ar nastan identisk med 234/225/214/210 — overvag en gemensam `scripts/skriv_rokror.py --csv/--ids --kalla --bekrafta`-mall for kommande inlasningar.
3. 'manuell' som kalla_falt-varde for rokror_diameter_mm fanns inte i produktion fore 296 (DB hade bara `anvisning` 109 + `katalog` 14); i session 296 kom 11 rader med `manuell`. Om du foredrar att halla DB-vardena fa, overvag att i stallet anvanda `katalog` for mejlsvar.
HEAD lokalt: `2f51d5bbdff63f576b970e46f48a32fed6a87705`
origin/main: `2f51d5bbdff63f576b970e46f48a32fed6a87705`
VPS: ej kontrollerad.
