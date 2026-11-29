# Kort granskning session 129

## COMMITS
ac2ad45 docs: uppdatera CLAUDE.md och STATUS.md
9c5770f feat(kundguide): du-texter + fasad-saknas i KUNDFLODE=1, Danderyd situationsplan som notis

## FALLNA KOMMANDON
- 2026-10-12T15:05:10Z exit=1 python3 -m pytest tests/ -q --no-header -x --tb=short
- 2026-10-12T15:05:44Z exit=1 python3 -m pytest tests/ -q --no-header --tb=line --ignore=tests/test_docs_storlek.py
- 2026-10-12T15:13:41Z exit=1 python3 -m pytest tests/test_frontend_pilot_j4.py -v --tb=short
- 2026-10-12T15:20:47Z exit=1 grep -n Mont\\u00f6ren install\\\|Montören install /Users/max/StartKlart/startklart/generators/kundguide.py
- 2026-10-12T15:22:46Z exit=1 grep -nA2 logiska_nycklar.\*fasad\\\|fasad.\*logiska_nycklar /Users/max/StartKlart/startklart/data/byggr/0115.json /User
- 2026-10-12T15:26:02Z exit=1 ls /Users/max/StartKlart/tests/test_w3\*
- 2026-10-12T15:26:32Z exit=1 python3 -m pytest tests/test_w3_montortexter.py -v --tb=short
- 2026-10-12T15:33:00Z exit=2 grep -c filer att ladda upp /Users/max/StartKlart/output/e2e_128/0115/guide_text.txt /Users/max/StartKlart/output/e2e_12
- 2026-10-12T15:52:18Z exit=1 python3 -m pytest tests/ --tb=no -r s --no-header
- 2026-10-12T16:02:22Z exit=1 python3 -m pytest tests/ --tb=short -q
- 2026-10-12T16:18:53Z exit=1 grep -c ANVAND INTE PRODUKTIONS-DB UNDER TESTER /Users/max/StartKlart/logs/k.log
- 2026-10-12T16:25:56Z exit=1 lsof -i:8000

## SVITEN
- 2026-10-12T15:05:44Z  1 skipped (hel svit)
- 2026-10-12T15:42:21Z  1976 passed, 2 skipped, 28 warnings in 475.42s (0:07:55)
- 2026-10-12T16:00:33Z  1918 passed, 60 skipped, 28 warnings in 89.40s (0:01:29)
- 2026-10-12T16:02:22Z  1 skipped (hel svit)
- 2026-10-12T16:11:09Z  1977 passed, 1 skipped, 28 warnings in 454.65s (0:07:34)

## TESTANDRINGAR
- Write tests/test_w3_montortexter.py (ny)
- Write tests/test_w4_danderyd_notis.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## W1 — baslinje
OK
## W2 — test_a7_0115
AVVIKELSE (W2a/b) + OK (W2c)
## W3 — montörstexter i guiden med KUNDFLODE=1
OK (W3a, W3c), AVVIKELSE (W3b)
## W4 — Danderyds situationsplan som notis
OK
## W5 — körning, hela sviten och dokumenten
OK
## W6 — commits, granskning, spegling
OK

## FORSLAG
- Lägg kundguide_layout.py en liten `s.get('text_slut')`-stöd så notis-steget `Observera` kan ligga under tabellen utan egen stegnumrering.
- Flytta `_MONTOR_NAMN` i `scripts/e2e_prod.py` till ett namn utan `Mont\u00f6r` så guidens case-insensitive scan också blir ren (frånsett person-namn).
- Lägg `tests/test_frontend_pilot_j4.py` som skipp när `KUNDFLODE=1` i servermiljön; i dag faller testen när full svit körs mot server med KUNDFLODE=1.
