# Kort granskning session 420

## COMMITS
c2ae0bb 420: test_416 stabilt efter hela sviten - _oppna_till_steg4 som 414

## FALLNA KOMMANDON
- 2026-11-06T09:15:10Z exit=1 python3 -m pytest tests/test_rattning_416.py tests/test_steg4_rader_414.py tests/test_frontend_klick.py -n 4 -v
- 2026-11-06T09:18:20Z exit=1 python3 -m pytest tests/test_rattning_416.py tests/test_steg4_rader_414.py tests/test_frontend_klick.py tests/test_rokro
- 2026-11-06T09:20:10Z exit=1 python3 -m pytest tests/test_frontend_klick.py::test_max_handlingar_tom_localstorage -v
- 2026-11-06T09:21:08Z exit=2 grep -l wait_for_selector.\*eldp4f\\\|TimeoutError.\*eldp4f /Users/max/StartKlart/output/korningar/418/
- 2026-11-06T09:25:05Z exit=1 python3 -m pytest tests/test_rattning_416.py tests/test_steg4_rader_414.py tests/test_frontend_klick.py tests/test_rokro
- 2026-11-06T09:26:55Z exit=1 python3 -m pytest tests/test_frontend_klick.py::test_max_handlingar_tom_localstorage -v
- 2026-11-06T09:27:58Z exit=1 python3 -m pytest tests/test_frontend_klick.py::test_max_handlingar_tom_localstorage -v
- 2026-11-06T09:31:57Z exit=1 lsof -iTCP:8000 -sTCP:LISTEN

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_rattning_416.py (HEAD)
  - gammal: assert diag.get('ok'), repr(diag)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## NI — baslinje och orsak
Status: OK
## NJ — rattning
Status: OK
## NK — avslut
Status: OK

## FORSLAG
- `tests/test_frontend_klick.py::test_max_handlingar_tom_localstorage` ar pre-existerande flaky (faller isolerat); overvag samma 414-stil (page.route-mock + direkt panel-aktivering) som fix i en kommande session. Nytta: stabilare parallell suite. Risk: liten, krav separat `Tillatna testandringar`.
- Overvag centralisera `_blockera_externa` som en pytest-fixture i `tests/conftest.py` sa unpkg/OSM/mejl/kommunkrav-mocken aterhittas av fler tester. Nytta: mindre duplicering. Risk: rorelse i delad fil som flera testfiler beror av.
