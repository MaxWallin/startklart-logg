# Kort granskning session 346

## COMMITS
2786cc0 docs(session346): kartlaggning nummerfalt

## FALLNA KOMMANDON
- 2026-10-31T12:52:46Z exit=2 grep -lE page\\.\(fill\|type\|press\|locator\).\*#\(eld\|rv\|kb\|sol\)-\(block\|enhet\)\|page\\.\(fill\|type\|press\).\*
- 2026-10-31T12:53:30Z exit=1 ls startklart/guide
- 2026-10-31T12:57:41Z exit=1 git add STATUS.md docs/status_arkiv.md output/spec/346_kartlaggning_resultat.md
- 2026-10-31T12:58:01Z exit=1 lsof -ti:8000

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## DE — kartlaggning
Status: OK.
## DF — avslut
Status: OK.

## FORSLAG
- `tests/test_faltordning_341.py` kraver `MENJA`-rad i `config/testfastigheter.csv` for att den sista testen inte ska skippas. 345 lade till `MENJA :6` — kontrollera att 342-fallet med `1 skipped` i proven forsvinner nasta hela svit.
- Innan 347 implementerar nummerfaltet, kor `scripts/k.sh grep -rnE "eld-nummer|rv-nummer|kb-nummer|sol-nummer" static/` for att sakra att inget ID-namn redan ar upptaget.
- 347 bor halla `type='hidden'`-inputs *med samma name* `block`/`enhet` sa att `fd.append`-raderna i eldstad/rivning/attefall/solceller js inte behover an­dras — bara deras `value` fylls av JS fran det nya fastighetsfaltet.
