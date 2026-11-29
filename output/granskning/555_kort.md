# Kort granskning session 555

## COMMITS
9046912 docs: uppdatera CLAUDE.md och STATUS.md
8a221f6 555: mejlvakt och testadresser example.com

## FALLNA KOMMANDON
- 2026-11-16T12:37:43Z exit=1 ls /Users/max/StartKlart/tests/test_amne_548.py /Users/max/StartKlart/tests/test_amne_555.py
- 2026-11-16T12:42:38Z exit=1 ps -E -ww -o pid\,command
- 2026-11-16T12:42:57Z exit=1 env KUNDFLODE=1 MEJL_TRANSPORT=mock python3 -m pytest tests/test_mejl_d1.py tests/test_mejl_d2.py tests/test_mejl_d3.py 
- 2026-11-16T12:49:19Z exit=1 env KUNDFLODE=1 MEJL_TRANSPORT=mock python3 -m pytest tests/test_mejl_d1.py tests/test_mejl_d2.py tests/test_mejl_d3.py 

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_mejl_vakt_555.py (ny)
- Write tests/test_mejl_vakt_555.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AIC - testadresser
Status: OK.
## AID - vakt
Status: AVVIKELSE (forvantat 0 failed vid hel k\u00f6rning, fick 13 failed; alla 13 ar f\u00f6rbefintliga under `KUNDFLODE=1` och orsakas inte av andringarna).
### VPS har MEJL_TRANSPORT=rest uttryckligen
## AIE - avslut
Status: OK.

## FORSLAG
- 13 forbefintliga fel i `tests/test_mejl_d4.py`, `tests/test_mejl_d5.py`, `tests/test_mejl_g4.py`, `tests/test_mejl_j3.py`, `tests/test_mejl_text_plain.py` nar sviten kors med `KUNDFLODE=1` (prompten anger den miljon). Testerna anvander `TestClient` mot `/api/mejl/skicka` respektive `/api/mejl/forhandsvisa` som returnerar 404 `Mejlsteget ar ej aktivt i kundflodet` nar `KUNDFLODE=1`. Vag fram\u00e5t: monkeypatcha `mejl_mod.KUNDFLODE = False` i fixturerna for dessa tester eller satt `KUNDFLODE=0` i `tests/conftest.py`. Inte en del av spec 555; fors\u00e4mrar inte produktionen.
- Hela testsviten kors inte (spec forbjuder). Forslag: en liten "mejl+amne"-svit som markeras i CI och hamnar i STATUS.md:s Nasta om test-fel som dessa ska fangas automatiskt.
