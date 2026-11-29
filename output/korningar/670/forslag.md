Fallback-stigen i `eldFasadStegAktivt()` (dynamiskt lagd `ELD_KOMMUNKRAV`-nyckel) finns kvar enbart for `tests/test_fasad_forhandsvisning.py` och `tests/test_takform_mobil.py` som sitter utanfor Tillatna testandringar. Nasta session bor fa med dem i Tillatna och rensa shimmet sa det bara ar `_eldFasadval` som styr.
Facit-byggaren forutsatter att node ligger i PATH; overvag att ocksa skriva en ren Python-variant i `output/korningar/670/gen_facit.py` for CI/repeatability.
STATUS.md / docs-commit ar inte uppdaterade - gors av Max eller nasta session.
--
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
