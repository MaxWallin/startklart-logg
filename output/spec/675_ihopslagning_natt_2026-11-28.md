# Session 675 — Ihopslagning: natt/2026-11-28 (673 skordaren PDF-filnamn + 2380 BAST/CITAT) fast-forward pa main. Ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BES, BET, exakt de och inga andra.

## Bakgrund
natt/2026-11-28 (4f4bf8c) utgick fran 80f71c6 = origin/main. Grenen andrar scripts/skordare_290/ (sok.py, kor.py, sok_kommun.py) och tests/test_skordare_621.py (bara tillagg). Fast-forward ska ga utan rebase.

## BES — kontroll
1. git fetch origin. git merge-base --is-ancestor origin/main origin/natt/2026-11-28 maste lyckas, annars STOPP (ingen rebase i denna session).
2. git log --oneline origin/main..origin/natt/2026-11-28 och git diff --stat origin/main...origin/natt/2026-11-28: redovisa. Andra sokvagar an scripts/skordare_290/, tests/ och output/: STOPP.
3. git diff origin/main...origin/natt/2026-11-28 -- tests/ far bara ha tillagda rader (0 borttagna). Annat: STOPP.
Nyckelord: ancestor.

## BET — fast-forward, tester och stadning
1. git checkout natt/2026-11-28 (spara mot origin). Kor bash scripts/k.sh python3 -m pytest -q tests/test_skordare_621.py (natten: 64 passed). Inte grona: git checkout main, STOPP (inget pushas).
2. git checkout main, git merge --ff-only origin/natt/2026-11-28. Misslyckas: STOPP.
3. git push origin main. Radera grenen lokalt (git branch -d natt/2026-11-28) och pa origin (git push origin --delete natt/2026-11-28). git status ren.
4. Redovisa git log --oneline 80f71c6..HEAD med git show --stat --format='%h %s' per commit.
Nyckelord: SAMLAT.
