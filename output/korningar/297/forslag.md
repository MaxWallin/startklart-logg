`scripts/baslinje.py` tar `--head <sha>`, men det ar latt att skriva bara `python3 scripts/baslinje.py <sha>` som faller med exit 2. En positional + alias till `--head` skulle undvika ett falla kommando per session (nytta hog, risk minimal).
Datafilen `startklart/data/rokror_alternativ.json` lagger uppgifter om alternativa rokrorsdiametrar i repot. Nar den vaxer till > ~10 modeller bor den flyttas in i produktspecsen (`specs.rokror_alternativ_mm`) och exponeras samma vag — tills vidare duger JSON-filen.
Playwright-skarmbildsskripten i `output/korningar/<NNN>/skarmbilder.py` duplicerar `_ny_ctx`, `_goto`, `_logga_in` och viewport-paren. En gemensam `scripts/skarmbild_hjalp.py` skulle korta nya skript och minska risken for sma skillnader mellan sessioner.
--
HEAD lokalt: `331d4fe7d22454a09ccf1a834d8114e1c2dc64a5`
origin/main: `331d4fe7d22454a09ccf1a834d8114e1c2dc64a5`
VPS: ej kontrollerad.
