# Kort granskning session 538

## COMMITS
f381d46 docs: uppdatera CLAUDE.md och STATUS.md
a2bd716 538: namnruta visar em-dash nar kommun saknas (ingen Stockholm-default)

## FALLNA KOMMANDON
- 2026-11-14T15:23:28Z exit=1 ls /Users/max/StartKlart/output/exempel_538/
- 2026-11-14T15:25:09Z exit=127 python -m pytest tests/test_namnruta_kommun_538.py -x
- 2026-11-14T15:33:33Z exit=2 grep -rn r2\\\|R2\\\|StorageBackend /Users/max/StartKlart/startklart/deps.py /Users/max/StartKlart/startklart/storage/
- 2026-11-14T15:33:53Z exit=1 ls /Users/max/StartKlart/output/eldstad_taby_lahall_12_9_363e6f55/

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_namnruta_kommun_538.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AEW — rattning
## AEX — dokument
## AEY — avslut

## FORSLAG
- Hooken `scripts/hooks/sparra_kommando.py` som stannar vid `python` utan `3` skulle kunna tipsa om `python3` i stället for bara spars.
- Ett smatest som sakrar att alla exempel-skript under `output/exempel_*/bild.py` anvander kommun som matchar fastighetens faktiska kommun (t.ex. forbud mot hardkodad 'Stockholm'). Skulle fanga samma bugg tidigare.
