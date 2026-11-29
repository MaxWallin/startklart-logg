# Kort granskning session 651

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-26T20:26:09Z exit=2 grep -il konstruktionshandling\\\|tung_eldstad\\\|TUNG_ELDSTAD /Users/max/StartKlart/tests/
- 2026-11-26T20:33:00Z exit=1 python3 -m pytest tests/test_konstruktionshandling_651.py tests/test_rivning_klass_638.py tests/test_skydd_631.py tests/
- 2026-11-26T20:33:24Z exit=1 python3 -m pytest tests/test_frontend_sektioner.py -q -rs --no-header

## SVITEN
- 2026-11-26T21:01:49Z  10 skipped (hel svit)
- 2026-11-26T21:01:56Z  10 skipped (hel svit)
- 2026-11-26T21:04:56Z  10 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Write tests/test_konstruktionshandling_651.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BBV - facit
Status: OK
## BBW - server och klient
Status: OK
## BBX - tester
Status: STOPP
## BBY - avslut
Status: STOPP

## FORSLAG
1. Maxs beslut behovs: de tio befintliga testerna (test_frontend_sektioner 2st, test_frontend_eldstad_behavior 7st, test_kh_kundflode_522 1st) ar konstruerade for synkron klientregel. Antingen (a) Max godkanner uppdatering av dessa till att vanta pa fetch-svaret/kontrollera serverdata, eller (b) C2a-flytten rullas tillbaka. Utan beslutet lagger vi en saknad commit.
2. Om nyckeln `tung_eldstad_kg` i `/api/produkter/eldstad/varumarken` plockas bort (spec BBW.2 villkorligt), faller 3 tester i test_produkter_api.py — bor hanteras i samma beslut.
3. `output/korningar/651/gen_facit.js` dokumenterar klientlogiken fore flytten och kan sparas som referens till facit.
