# Kort granskning session 422

## COMMITS
0f910b8 422: data/regler med i Docker-bilden (.dockerignore) + test

## FALLNA KOMMANDON
- 2026-11-06T10:16:31Z exit=1 python3 -c import pathspec\; print\(pathspec.__version__\)
- 2026-11-06T10:21:16Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_dockerbild_422.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## NQ — baslinje och kartläggning
Status: OK.
## NR — rättning och test
Status: OK.
## NS — avslut
Status: OK.

## FORSLAG
- Fånga rotorsaken till 421-STOPP i hooken: lägg till test som kör `docker build --dry-run` lokalt när `.dockerignore`, `Dockerfile` eller `requirements.txt` ändras (nytta: deploy stoppas inte först i produktion; risk: långsamt lokalt bygge).
- Lägg till `pathspec` i `requirements-dev.txt` så framtida `.dockerignore`-tester kan använda den etablerade parsern istället för egen tolkning (nytta: färre buggar i glob-tolkningen; risk: extra dev-dep).
- Ersätt `COPY . .` i `Dockerfile` med explicita `COPY`-rader för `startklart/`, `data/regler/`, `docs/regler/`, `scripts/`, `migrations/`, `static/`, `requirements.txt` (nytta: bild blir mindre och beroendet av `.dockerignore` försvinner; risk: en ny katalog måste läggas till explicit, vilket `test_dockerbild_422` inte fångar — testet antar `COPY . .`).
HEAD lokalt: `0f910b8c5eb6f54c6a9ce0a2a7b76015f808e398`
origin/main: `0f910b8c5eb6f54c6a9ce0a2a7b76015f808e398`
VPS: ej kontrollerad
