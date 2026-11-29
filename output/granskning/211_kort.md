# Kort granskning session 211

## COMMITS
1b20706 feat(session211): forifyll rokrorsdiameter i steg 2 fran registret

## FALLNA KOMMANDON
- 2026-10-19T18:59:14Z exit=1 python3 -c $'\nimport psycopg\nfrom startklart.config import NEON_URL\nwith psycopg.connect(NEON_URL) as c:\n    with c.
- 2026-10-19T18:59:23Z exit=1 python3 -c $'\nimport psycopg\nfrom startklart.config import NEON_DATABASE_URL\nwith psycopg.connect(NEON_DATABASE_URL) 
- 2026-10-19T19:19:11Z exit=1 ps -p 64078
- 2026-10-19T19:34:57Z exit=1 python3 -m pytest tests/test_knapp_efter_utskick.py tests/test_matt_ruta_189.py tests/test_resultat_fasad_m4.py tests/te
- 2026-10-19T19:44:34Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-19T19:19:11Z  1 skipped (hel svit)
- 2026-10-19T19:34:28Z  1 skipped (hel svit)

## TESTANDRINGAR
- Write tests/test_rokror_forifyllning_211.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## JD — baslinje (BASLINJE)
Status: OK.
## JE — forifyllning (tillverkarens uppgift)
Status: OK.
## JF — tester och skarmbilder (rokror_forifylld.png)
Status: OK.
## JG — avslut (granska)
Status: OK.

## FORSLAG
1. Nar modellen har *bade* `rokror_diameter_mm` och `stos_ytterdiameter_mm` visas idag bade forifyllningsraden och stos-ledtexten (`#eld-rok-hint`). Dolj ledtexten nar forifyllning sker sa kunden inte funderar over tva varden samtidigt.
2. Lagg till konstantkallan i radtexten (t.ex. `anvisning` → `enligt installationsanvisningen`) i stallet for det generella `(tillverkarens uppgift)` nar `rokror_diameter_mm_kalla === 'anvisning'`. Samma pattern som rokgastemperaturens `kalla_falt`-hantering i `eldByggMattRuta`.
3. Nasta session kan kora samma monster for ytterligare registervarden som har `kalla_falt`-stod (effekt, verkningsgrad) sa att alla registret-ur-fallen ser likadana ut och vikt + rokror inte lider av olika UI.
