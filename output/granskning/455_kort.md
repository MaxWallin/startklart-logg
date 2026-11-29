# Kort granskning session 455

## COMMITS
80311b8 455: kolumnbredd eldstadens kontrollplan, kallradens punkt, tryck-text

## FALLNA KOMMANDON
- 2026-11-08T11:55:50Z exit=1 python3 -m pytest tests/test_kolumnbredd_455.py -x --no-header -q
- 2026-11-08T11:57:05Z exit=1 python3 -m pytest tests/test_kolumnbredd_455.py tests/test_kalltext_451.py tests/test_kontrollplan_layout_450.py tests/t

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_kolumnbredd_455.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## SQ — baslinje
Status: OK.
## SR — rattning
Status: OK.
## SS — tester, bilder, avslut
Status: OK.

## FORSLAG
- Testet `test_kolumnbredd_455.py:_tabell_y_grans` identifierar tabellens y-intervall genom vertikallinjer som matchar inner-kolumngranserna. Om framtida ritning av metarad/syftesruta skulle anvanda line-primitiver i samma x-position kan filtret behoval langsta vertikallinjer (radrytmen) i stallet.
- Kolumnerna Kontrollant 87 pt / Kontrollmetod 82 pt / Kontroll mot 85 pt lamnar 6-7 pt luft runt de langsta orden. Nya langre ord i kontrollpunkterna kraver nya breddmatningar.
