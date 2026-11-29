Ovriga ingangar i `scripts/hooks/` (t.ex. `pre_commit_personnummer.py`) raknar inte rot ur `__file__`, men den koren bara som pre-commit och har annan cwd-kontext; ingen akut atgard.
Spec `docs/ref/mappstruktur.md` kan uppdateras med `scripts/hooks/*.py` rot-ur-`__file__`-regeln om det blir ett generellt monster.
