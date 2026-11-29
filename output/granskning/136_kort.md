# Kort granskning session 136

## COMMITS
(KLAR saknar head_fore/head_efter)

## FALLNA KOMMANDON
- 2026-10-13T10:19:23Z exit=1 ls /Users/max/StartKlart/static/img/takform/ /Users/max/StartKlart/static/static/img/takform/
- 2026-10-13T10:19:51Z exit=1 grep -rn href=\"/ /Users/max/StartKlart/static/index.html
- 2026-10-13T10:22:36Z exit=1 grep -rn \' kommun\\\|kommunnamn /Users/max/StartKlart/startklart/generators/kundguide_layout.py
- 2026-10-13T10:33:34Z exit=1 python3 -m pytest tests/test_ad_fasad_136.py -q
- 2026-10-13T10:33:54Z exit=1 python3 -m pytest tests/test_ad_fasad_136.py tests/test_fasad_steg2.py tests/test_fasad_api134.py tests/test_fasadritnin
- 2026-10-13T10:35:58Z exit=127 wait %+
- 2026-10-13T10:38:33Z exit=1 python3 -c import pypdfium2\; print\(pypdfium2.__version__\)
- 2026-10-13T10:40:56Z exit=1 sleep 60
- 2026-10-13T10:50:22Z exit=1 grep -c \^## .Session /Users/max/StartKlart/STATUS.md
- 2026-10-13T10:56:39Z exit=1 grep -c ANVAND INTE PRODUKTIONS-DB UNDER TESTER /Users/max/StartKlart/logs/k.log

## SVITEN
- 2026-10-13T10:52:11Z  2076 passed, 1 skipped, 38 warnings in 584.49s (0:09:44)
- 2026-10-13T10:56:30Z  2076 passed, 1 skipped, 38 warnings in 584.49s (0:09:44)

## TESTANDRINGAR
- Write tests/test_ad_fasad_136.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
(inga)

## FORSLAG
- 0160_horn:s skorsten hamnar vid `(10.27, 8.36)` som ar precis vid takkanten; i gavelvyn ser skorsten-foten ut att skara takfallet nara ytterkanten. Overvag att klippa `sk_bot` nar skorstenen hamnar <0,3 m fran takkanten (sadeltak/valmat).
- `pypdfium2`-renderingen av fasadritning.pdf till PNG ger ~90 kB bilder. Overvag att alltid spara en PNG av fasadritningen i projektmappen (inte bara i e2e) sa att resultatsidan kan visa en forhandsvisning utan att kunden maste ladda ned PDF:en.
- `_KOMMUN_FULLT_NAMN` tacker idag bara de fem pilotkommunerna. Nar listan vaxer, overvag att generera den fran `data/byggr/<kod>.json` sa att en ny kommun inte missas.
