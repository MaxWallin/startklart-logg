# Kort granskning session 513

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-12T21:49:21Z exit=1 python3 -m pytest tests/test_dold_produkt.py -q -rs
- 2026-11-12T21:49:46Z exit=1 python3 -m pytest tests/test_skorsten_ren_473.py -q -rs
- 2026-11-12T21:51:12Z exit=1 python3 scripts/kontrollera_integritet.py

## SVITEN
- 2026-11-12T21:48:19Z  9 skipped (hel svit)
- 2026-11-12T21:48:31Z  9 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ABU — forkontroll
Status: STOPP (STOPP-regel 4: bada fallna testfiler foll igen vid omkorning med lokal server)
## ABV — deploy
Status: EJ KORD (STOPP i ABU).
## ABW — kontroll efter deploy
Status: EJ KORD (STOPP i ABU).
## ABX — dokumenten
Status: EJ KORD (STOPP i ABU).
## ABY — avslut
Status: OK.

## FORSLAG
1. tests/test_dold_produkt.py rad 76: assert soker efter 'NOT (specs ? dold)', men 512c:s SQL-byte till tabell-alias `p.` ger `NOT (p.specs ? dold)`. Testet maste uppdateras till den nya strangen eller harstamma substrangen fore 512c kor igen. Nytta: slapper igenom 512c. Risk: ingen produktrisk.
2. tests/test_skorsten_ren_473.py::test_efter_registerval_inga_manuella_falt rad 138: testet forvantar sk-dop-sec synlig efter registerval (gammalt beteende), men 512c doljer sk-dop-sec nar has_dop finns i registret (nytt onskat beteende). Testet bor spegla det nya beteendet: forvanta `dop_sec == dold` nar modellen har DoP. Nytta: slapper igenom 512c, bevisar att DoP-registret anvands. Risk: ingen produktrisk.
3. Lagga till en sparr som pekar ut ovanstaende tester fore push: en liten preflight (bash scripts/svit.sh --diff <bas>..HEAD) som pa .py-filer under startklart/routes/produkter.py och .../eldstad.py korar relevanta fil-par fore push till main. Nytta: bada ovanstaende hade fastnat i 512c-kon, inte vid 513-deploy. Risk: ingen.
