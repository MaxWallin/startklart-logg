# Kort granskning session 357

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-01T14:27:12Z exit=1 python3 -m pytest tests/test_nummerfalt_347.py tests/test_frontend_klick.py -q -rs
- 2026-11-01T14:35:50Z exit=1 lsof -ti :8000

## SVITEN
- 2026-11-01T14:19:04Z  5 skipped (hel svit)
- 2026-11-01T14:26:42Z  5 skipped (hel svit)
- 2026-11-01T14:26:49Z  5 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## EP — forkontroll
STOPP: hela sviten gav 4 failed; de fallna testfilerna kordes om med lokal server och foll igen.
## EQ — deploy
EJ KÖRD: EP STOPP (SVIT STOPP med failed=4). Inget kommando mot servern utfordes. Ingen taggning, inget bygge, inget migrations-anrop.
## ER — kontroll efter deploy
EJ KÖRD: EP STOPP, ingen deploy. Inga requests mot startklart.ai, inga e2e-korningar, inga bilder i output/e2e_prod_357/.
## ES — dokumenten
EJ KÖRD: ingen deploy utford, inga docs uppdaterade. Ingen commit, ingen push, inget ssh git pull.
## ET — avslut
Status: OK

## FORSLAG
- test_sok_lahall_12_9_hittar_fastighet och test_sok_menja_6_hittar_fastighet (test_nummerfalt_347.py) + test_max_handlingar_tom_localstorage och test_handlingar_med_prefilled_localstorage (test_frontend_klick.py) foll bade i sviten och vid omkorning per fil med lokal server. Fyra tester som verkar vanta pa #eldp2 (visibility) efter klick pa #eld-btn-sok. Mojligen regression i steg 1-flodet (session 354 byggval-kartan) eller flaky under Playwright-last. Utred fore nytt deploy.
- Overvag retry-logik i svit.sh for Playwright/Chrome-tester (max 2 forsok per fil) sa flaky-trafiken inte stoppar hela deploys.
- Lagg till en snabb Chrome-smoketest pa eldp1->eldp2-overgangen som kors forst sa fel i steg 1-flodet syns tidigt.
