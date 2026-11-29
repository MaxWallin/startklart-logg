# Kort granskning session 445

## COMMITS
8aaf848 445: rivningens avgiftsmening tillbaka

## FALLNA KOMMANDON
- 2026-11-07T11:16:05Z exit=127 python -m pytest tests/test_rivning_avgift_228.py tests/test_rivning_ui_439.py tests/test_rivning_bedomning_227.py tests

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## QZ — baslinje och kartlaggning: OK
Status: OK.
## RA — rattning: OK
Status: OK.
## RB — prov och avslut: OK
Status: OK.

## FORSLAG
- Under RB-testerna var min forsta pytest-korning med `python` (inte `python3`) som gav exit 127. k.sh har ingen fallback — en rad `command -v python3 && alias python=python3` skulle gora Claudes typos oskadliga, men ar inget krav.
- Nuvarande fyrradsmonster (183/185/251/253) med asymmetrisk avgiftsmening i tre av fyra lager pa att hallningstalet ar 3. En renare losning: fora upp meningen till en const `var AVGIFT_TXT = 'Avgift tas ut enligt kommunens taxa.';` och slappa testets strikta == 3 (t.ex. >= 1 unika forekomst och alltid med i post-API-texterna for lov och anm). Det kraver dock en testandring och ligger darfor utanfor spec.
