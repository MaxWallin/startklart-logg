# Kort granskning session 516

## COMMITS
c51d8c9 516: hookarna stabila efter cd (absolut sokvag + rot ur __file__)

## FALLNA KOMMANDON
(inga)

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_hook_rot_516.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ACG — kartlaggning
Status: OK.
## ACH — andring och test
Status: OK.
## ACI — avslut
Status: OK.

## FORSLAG
- Ovriga ingangar i `scripts/hooks/` (t.ex. `pre_commit_personnummer.py`) raknar inte rot ur `__file__`, men den koren bara som pre-commit och har annan cwd-kontext; ingen akut atgard.
- Spec `docs/ref/mappstruktur.md` kan uppdateras med `scripts/hooks/*.py` rot-ur-`__file__`-regeln om det blir ett generellt monster.
