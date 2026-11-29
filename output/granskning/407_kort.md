# Kort granskning session 407

## COMMITS
26f04e8 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
(inga)

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_nvi3000_407.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## LH — baslinje
Status: OK
## LI — regeln
Status: OK
## LJ — avslut
Status: OK

## FORSLAG
1. Bygg vidare med Session B (405): låt `startklart/generators/fasadritning.py` läsa minsta mynningshöjd ur `startklart.rules.nvi3000.krav(...)` när `skorsten_over_nock_m` är `None`. Nytta: enhetlig skorstenshöjd per kommun/takform. Risk: måste uppdatera 14 fixturer.
2. Komplettera registret med `A-punkten` (sneddragning) som egen parameter i data/regler/, så att nvi3000-modulen kan läsa standardoffset och testerna fångar den innan UI-ändring. Nytta: skiljer "går rakt upp" från "sned skorsten". Risk: ingen förrän UI ändras.
3. Lägg till en registertest som misslyckas om `fall[*].berakning` saknas eller om `kalla` ändras (strängtest), så att framtida regler aldrig smyger in beräkningsfall utan källa. Nytta: försvarar registrets kontrakt. Risk: ingen.
