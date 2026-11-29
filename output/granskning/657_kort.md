# Kort granskning session 657

## COMMITS
89fafdb Ko 657: pilotkontrollen datadriven ur profilerna

## FALLNA KOMMANDON
- 2026-11-27T05:52:21Z exit=1 ls /Users/max/StartKlart/config/kommunprofiler/
- 2026-11-27T05:56:29Z exit=1 python3 /Users/max/StartKlart/scripts/pilotklart.py --ut /tmp/pilotklart_657
- 2026-11-27T05:56:51Z exit=1 python3 /Users/max/StartKlart/scripts/pilotklart.py --ut /tmp/pilotklart_657

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_pilotkontroll_657.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BCI — kartlaggning
Status: OK
## BCJ — andring och test
Status: OK

## FORSLAG
- `MATRIS` har fortfarande 5 kommuners detaljkontroller. De 6 nya profilerna (0123, 0163, 0186, 2321, 2380, 2580) ger `Okand kommun_kod i MATRIS` + FAIL i kor_kontroll fast testfastighet finns i CSV. For att "nya kommuner kommer med automatiskt" aven i kontrollen (inte bara i rakningen) behover `valider_svar`/`kor_kontroll` ocksa oppnas mot profilerna, eller `MATRIS` byggas ur profilerna med detaljerna i kommunprofilen. Det kraver andring i `tests/test_pilotklart.py:37` (som laser specifika 5 nycklar) och ligger darmed utanfor denna sessions tillatna andringsyta.
