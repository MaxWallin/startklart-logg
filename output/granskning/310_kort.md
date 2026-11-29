# Kort granskning session 310

## COMMITS
1609807 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-10-28T14:53:22Z exit=1 lsof -nP -iTCP:8000 -sTCP:LISTEN

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_baslinje_gren_310.py (ny)
- Write tests/test_ko_specmall_310.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## YQ — baslinje
Status: OK
## YR — specmall, requirements-dev, baslinje.py
Status: OK
## YS — avslut
Status: OK

## FORSLAG
- Lagg till en kort kontroll i `scripts/baslinje.py` som skriver ut `BASLINJE grenlage: HEAD efter origin/main (behind)` nar HEAD ar forfader till origin/main — i dag ges bara generellt "origin/main ar inte lika med HEAD"-STOPP. Nyttan: tydligare felmeddelande i det kanda scenariot efter en push som gick snett. Risk: oklar — detta skulle krava noggrant utformat testspec.
- `scripts/granska.py` radar fallna kommandon inklusive `lsof -nP -iTCP:8000 ... exit=1` som ar vantat beteende (noll traffar). En vit lista for "fallet = tomt resultat forvantat" skulle minska bruset i granskningsrapporten. Risk: kraver spec och exakt matchning sa inte riktiga fel doljs.
- `tests/test_ko_specmall_310.py` kontrollerar nu bara att fyra fraser finns i docs/ref/ko.md — inte att de star i den nya "Fyra regler"-sektionen. En skarpare kontroll pa sektionsnivan skulle fanga framtida borttagningar av just den delen. Risk: starkare bindning mellan test och exakt rubrik.
