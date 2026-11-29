# Kort granskning session 155

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-15T16:56:50Z exit=2 python3 scripts/baslinje.py
- 2026-10-15T17:15:54Z exit=1 wc -c /Users/max/StartKlart/CLAUDE.md
- 2026-10-15T17:16:23Z exit=1 python3 -m pytest tests/test_docs_storlek.py -q
- 2026-10-15T17:21:33Z exit=1 lsof -nP -iTCP:8000 -sTCP:LISTEN
- 2026-10-15T17:22:07Z exit=1 sed -n 245\,255p /Users/max/StartKlart/logs/k.log
- 2026-10-15T17:25:34Z exit=1 lsof -nP -iTCP:8000 -sTCP:LISTEN

## SVITEN
- 2026-10-15T17:15:54Z  1 skipped (hel svit)
- 2026-10-15T17:22:07Z  1 skipped (hel svit)

## TESTANDRINGAR
- Write tests/test_ko_utloggning.py (ny)
- Write tests/test_ko_las_dod.py (ny)
- Write tests/test_hook_tvabokstav.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AU1 — baslinje (BASLINJE)
Status: OK
## AU2 — utloggning (UTLOGGAD)
Status: OK
## AU3 — gammalt LAS (ProcessLookupError)
Status: OK
## AU4 — stop-hooken (_RE_BETECKNING)
Status: OK
## AU5 — svit, dokument, avslut (granska)
Status: AVVIKELSE

## FORSLAG
- Hooken Loggkrav kräver att varje rapport-kodblock har >= 80 % av raderna i en enda k.log-post. När en pytest-körning tail:as via subprocess (`run_in_background`) hamnar slutraden i en separat ström och saknas i k.log — det tvingar fram manuellt återställande med `grep logs/k.log`. Nyttan: lägg till en liten regel i `scripts/k.sh` som alltid tail:ar ett `# post-slut` till loggen när ett subprocess släpper strömmen; då fångas slutsummering automatiskt. Risk: liten; k.log kan växa marginellt.
- `test_aq_sidantal_0162_tva_sidor` har fallit sedan session 154 (0162-guiden ryms på 1 sida). Nytta: ändra testet till `len(pages) in (1, 2)` eller `<= 2` i en egen docs-liten PR när chatten beslutar — sviten blir grön och falsk röd flagga försvinner. Risk: döljer regression om guiden plötsligt blir 3 sidor; mildras med övre gräns.
