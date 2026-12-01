# Kort granskning session 720c

## COMMITS
(inga)

## FALLNA KOMMANDON
(inga)

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BJQ - hela sviten
Status: STOPP (SVIT STOPP utlost av scripts/svit.sh pga failed=6 errors=9)

## FORSLAG
- 282-felen (4 st) och 425-felet forekom i senaste sviten ocksa som instabila — overvag att lagga till 282 och 425 i listan over kanda instabila Playwright-tester (eller utreda varfor `ELD_VARUMARKEN`-laddningen inte hinner klart inom 30 s under xdist).
- test_admin.py-felet berodde pa att Neon-poolen inte kunde na servern under korningen (natverksproblem fran denna klient). Kan ha varit tillfalligt; en seriell omkorning av tests/test_admin.py skulle visa om det ar en flaky-kategori eller strukturell.
- Nio live_server-fel i test_rivning_ui_439.py pekar pa att module-scope `live_server`-fixtures konkurrerar om portar/startresurser under xdist; samma monster som i tidigare rapporter. Overvag session-scope eller en seriell markering i filen.
