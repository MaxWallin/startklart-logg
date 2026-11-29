# Kort granskning session 167

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-16T22:09:49Z exit=2 python3 scripts/baslinje.py
- 2026-10-16T22:10:01Z exit=1 python3 scripts/baslinje.py --head 2cabafc
- 2026-10-16T22:26:54Z exit=1 ls scripts/__init__.py
- 2026-10-16T22:47:08Z exit=1 lsof -nP -iTCP:8000 -sTCP:LISTEN

## SVITEN
- 2026-10-16T22:10:34Z  2208 passed, 1 skipped, 54 warnings in 844.60s (0:14:04)
- 2026-10-16T22:29:58Z  2211 passed, 1 skipped, 54 warnings in 839.95s (0:13:59)

## TESTANDRINGAR
- Write tests/test_fasadritning_skorsten_bas_langsida.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
(inga)

## FORSLAG
- Lägg till `logs/server.pid` i `.gitignore`. Nytta: `scripts/baslinje.py` kan köras när som helst utan att se den som "arbetskatalog inte ren". Risk: ingen; filen är redan ignorerad under sessionen genom att inte committas.
- Gör `scripts/e2e_166.py` parameteriserbart via `--out`-flagga istället för att behöva skapa en wrapper per session. Nytta: färre engångsfiler i `scripts/`. Risk: ändrar signaturen på ett befintligt skript — bör göras tillsammans med motsvarande cleanup.
