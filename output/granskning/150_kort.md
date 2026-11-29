# Kort granskning session 150

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-15T06:24:54Z exit=1 grep -n function eldWizStep static/js/eldstad.js
- 2026-10-15T06:43:19Z exit=1 python3 -m pytest tests/test_fasad_forhandsvisning.py -q
- 2026-10-15T06:47:51Z exit=1 python3 -m pytest tests/test_fasad_steg2.py tests/test_frontend_sektioner.py tests/test_frontend_kontrakt.py tests/test_
- 2026-10-15T06:52:41Z exit=1 python3 -m pytest tests/test_fasad_steg2.py -q
- 2026-10-15T06:55:03Z exit=1 python3 -m pytest tests/test_fasad_steg2.py -q
- 2026-10-15T07:28:43Z exit=1 grep -c SKIP\\\|skip\\\|skipped /private/tmp/claude-501/-Users-max-StartKlart/c0316ef8-8fc2-4551-8f69-25126fa49915/tasks

## SVITEN
- 2026-10-15T07:15:56Z  2127 passed, 2 skipped, 38 warnings in 740.22s (0:12:20)
- 2026-10-15T07:18:17Z  2127 passed, 2 skipped, 38 warnings in 740.22s (0:12:20)
- 2026-10-15T07:18:23Z  2127 passed, 2 skipped, 38 warnings in 740.22s (0:12:20)
- 2026-10-15T07:42:43Z  2128 passed, 1 skipped, 38 warnings in 710.98s (0:11:50)
- 2026-10-15T07:42:58Z  2128 passed, 1 skipped, 38 warnings in 710.98s (0:11:50)
- 2026-10-15T07:42:59Z  2128 passed, 1 skipped, 38 warnings in 710.98s (0:11:50)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AP1 — baslinje — Status: OK
## AP2 — kartläggning — Status: OK
## AP3 — förhandsvisning i servern — Status: OK
## AP4 — steg 4 'Fasad' i kundflödet — Status: OK
## AP5 — samma ritning — Status: OK
## AP6 — riktig körning i webbläsaren — Status: OK
OK 0160/steg4_1280.png
## AP7 — svit och dokument — Status: OK
## AP8 — commits och avslut — Status: OK

## FORSLAG
1. Lägg till slider (`<input type="range">`) kopplad till sifferfältet för vägghöjd + taklutning i steg 4 så UI matchar mockupens reglage-metafor (spec sa "reglage + sifferfält"; nu har bara sifferfält).
2. Avstånd från fasad A i grön ruta — hämta ur `meta.wall_info` + `skorsten_x_m` i framtida iteration.
3. Takform-kortens bilder i steg 4 är små (56×36 px); överväg SVG-knappar med bättre proportioner för 2-kol-layouten eller breddökning för vänsterkolumnen när höger inte behövs.
