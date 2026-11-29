# Kort granskning session 196

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-19T09:26:30Z exit=2 python3 scripts/baslinje.py 98e3a1a
- 2026-10-19T09:26:48Z exit=1 git merge --no-ff natt/2026-10-19b -m merge: natt/2026-10-19b \(session 194\) in i main
- 2026-10-19T09:27:35Z exit=1 grep -n \<\<\<\<\<\<\<\\\|=======\\\|\>\>\>\>\>\>\> STATUS.md
- 2026-10-19T09:29:11Z exit=1 grep -rn \<\<\<\<\<\<\<\\\|=======\\\|\>\>\>\>\>\>\> STATUS.md docs/status_arkiv.md
- 2026-10-19T09:29:42Z exit=1 python3 -m pytest tests/ -q
- 2026-10-19T09:51:16Z exit=1 lsof -i:8000
- 2026-10-19T09:51:35Z exit=1 lsof -nP -iTCP:8000 -sTCP:LISTEN

## SVITEN
- 2026-10-19T09:29:42Z  1 skipped (hel svit)
- 2026-10-19T09:49:56Z  1 skipped (hel svit)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## HH — kontroll före (BASLINJE)
Status: OK. Nyckelord: BASLINJE.
## HI — merge
Status: OK (merge genomfördes, konflikter löstes bara i STATUS.md och docs/status_arkiv.md). Nyckelord: merge. Alla ändringar senare rullade tillbaka i HJ (git reset --hard ORIG_HEAD).
## HJ — svit och avslut
Status: STOPP (test_senast_uppdaterad_session_har_egen_rubrik föll; git reset --hard ORIG_HEAD gjord före push; ingen push; ingen STATUS.md-rubrikuppdatering; ingen docs-commit). Nyckelord: granska.

## FORSLAG
1. Spec HJ:s ordning skapar en inbyggd motsägelse: `Senast uppdaterad: session 196` ska stå i STATUS.md från HI, men `## Session 196`-rubriken läggs först in efter sviten i HJ. Testet `test_senast_uppdaterad_session_har_egen_rubrik` (tillkom session 192) ser den trasiga tillstånden under HJ och gör sviten rödskriv. En nästa spec kan antingen lägga till rubriken samtidigt som `Senast uppdaterad` i HI, eller låta `Senast uppdaterad` referera till session 195 tills Session 196-rubriken är på plats.
2. Vid ihopslagningar som denna (ingen kodändring, bara integration + docs-rubrik) kan sviten köras utan `test_docs_storlek.py` eller med en `--skip` på just det testet; dagens spec gör merge-sessioner spröda och tvingar en full rollback för ett docs-sync-fel.
3. `scripts/baslinje.py` kräver `--head <sha>` (flaggan) och faller tyst med exit 2 om man råkar skicka SHA:n direkt (`python3 scripts/baslinje.py 98e3a1a`). En kort felrad som visar sättet att anropa skulle kunna ersätta `argparse`-standardutskriften.
