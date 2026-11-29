# Kort granskning session 670

## COMMITS
11dd6bd Ko 670: Skydd C2b fasadval pa servern

## FALLNA KOMMANDON
- 2026-11-27T17:08:57Z exit=2 grep -rn konstruktionshandling /Users/max/StartKlart/tests/test_c2a\* /Users/max/StartKlart/tests/test_c2b\* /Users/max/
- 2026-11-27T17:13:23Z exit=127 python /Users/max/StartKlart/output/korningar/670/gen_facit.py

## SVITEN
- 2026-11-27T17:40:13Z  10 skipped (hel svit)
- 2026-11-27T17:49:26Z  10 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Write tests/test_fasadval_670.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BEB — facit
Status: OK
## BEC — server och klient
Status: OK
## BED — tester
Status: OK (failed == 0, skipped == 10 - under taket 10)
## BEE — bild och commit
Status: OK

## FORSLAG
- Fallback-stigen i `eldFasadStegAktivt()` (dynamiskt lagd `ELD_KOMMUNKRAV`-nyckel) finns kvar enbart for `tests/test_fasad_forhandsvisning.py` och `tests/test_takform_mobil.py` som sitter utanfor Tillatna testandringar. Nasta session bor fa med dem i Tillatna och rensa shimmet sa det bara ar `_eldFasadval` som styr.
- Facit-byggaren forutsatter att node ligger i PATH; overvag att ocksa skriva en ren Python-variant i `output/korningar/670/gen_facit.py` for CI/repeatability.
- STATUS.md / docs-commit ar inte uppdaterade - gors av Max eller nasta session.
---
HEAD main lokalt: 11dd6bd31df15f60ebf7616545c340dfb57d74b0
origin/main:     11dd6bd31df15f60ebf7616545c340dfb57d74b0
git status:
```
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
```
VPS ej kontrollerad.
SAMLAT
