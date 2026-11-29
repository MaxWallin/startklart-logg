# Kort granskning session 297

## COMMITS
331d4fe feat(session297): Jotul F 100 ECO.2 forifyll 150 mm med 125 mm alternativ-text

## FALLNA KOMMANDON
- 2026-10-27T13:35:26Z exit=2 python3 scripts/baslinje.py 2f51d5bb
- 2026-10-27T13:38:00Z exit=1 python3 output/korningar/297/skarmbilder.py
- 2026-10-27T13:39:23Z exit=1 python3 output/korningar/297/skarmbilder.py
- 2026-10-27T13:40:32Z exit=1 python3 output/korningar/297/skarmbilder.py
- 2026-10-27T13:42:45Z exit=1 python3 output/korningar/297/skarmbilder.py
- 2026-10-27T13:44:30Z exit=1 python3 output/korningar/297/skarmbilder.py

## SVITEN
- 2026-10-27T14:33:31Z  2762 passed, 5 skipped, 57 warnings in 2333.78s (0:38:53)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Write tests/test_rokror_alternativ_297.py (ny)

## BORTTAGNA ELLER SKIPPADE
- tests/test_rokror_alternativ_297.py: pytest.skip('kravs: localhost:8000')
- tests/test_rokror_alternativ_297.py: pytest.skip('kravs: localhost:8000')
- tests/test_rokror_alternativ_297.py: pytest.skip('kravs: localhost:8000')

## STATUS PER BETECKNING
## WU — baslinje
Status: OK.
## WV — alternativet i steg 2
Status: OK.
## WW — tester och avslut
Status: OK.

## FORSLAG
- `scripts/baslinje.py` tar `--head <sha>`, men det ar latt att skriva bara `python3 scripts/baslinje.py <sha>` som faller med exit 2. En positional + alias till `--head` skulle undvika ett falla kommando per session (nytta hog, risk minimal).
- Datafilen `startklart/data/rokror_alternativ.json` lagger uppgifter om alternativa rokrorsdiametrar i repot. Nar den vaxer till > ~10 modeller bor den flyttas in i produktspecsen (`specs.rokror_alternativ_mm`) och exponeras samma vag — tills vidare duger JSON-filen.
- Playwright-skarmbildsskripten i `output/korningar/<NNN>/skarmbilder.py` duplicerar `_ny_ctx`, `_goto`, `_logga_in` och viewport-paren. En gemensam `scripts/skarmbild_hjalp.py` skulle korta nya skript och minska risken for sma skillnader mellan sessioner.
---
HEAD lokalt: `331d4fe7d22454a09ccf1a834d8114e1c2dc64a5`
origin/main: `331d4fe7d22454a09ccf1a834d8114e1c2dc64a5`
VPS: ej kontrollerad.
