# Kort granskning session 214

## COMMITS
d417e0d data(session214): rokrorsdiameter 150 mm for 8 Jotul F 305 inlast i registret

## FALLNA KOMMANDON
- 2026-10-20T07:23:47Z exit=127 wait 87524
- 2026-10-20T07:43:43Z exit=1 lsof -i :8000
- 2026-10-20T07:44:01Z exit=1 lsof -nP -iTCP:8000 -sTCP:LISTEN

## SVITEN
- 2026-10-20T07:33:57Z  1 skipped (hel svit)

## TESTANDRINGAR
- Write tests/test_skriv_rokror_214.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## KD — baslinje och kontroll fore
Status: OK.
## KE — skript med torrkorning
Status: OK.
## KF — skrivning och kontroll
Status: OK.
## KG — avslut
Status: OK.

## FORSLAG
1. Nasta deploy till prod bor inkludera session 214:s dataandring (ren data; inga kodandringar, inga migrationer). Nytta: 8 Jotul F 305-eldstader far forifylld rokrorsdiameter i steg 2.
2. Session 215:s 32 FORSLAG (30 rader 150 mm + 2 rader F 602 ECO 125 mm) kan skrivas med samma monster nar Max godkanner. Nytta: taljer registrets rokror-tackning med 32 ytterligare Jotul-eldstader.
3. Overvag att andra `scripts/skriv_rokror_210.py` till samma UPDATE-SQL som 214 (dvs. ta bort `kalla_falt` NULL-kravet) sa att framtida inlasningar inte faller nar `kalla_falt.rokror_diameter_mm='dop'` redan ar satt utan vardepassning. Nytta: enklare omkorning utan datarensning i forvag; risk: ingen vag att slagvakta mot avsiktliga `anvisning`-overskrivningar — mitigeras av `--bekrafta N`-kravet.
