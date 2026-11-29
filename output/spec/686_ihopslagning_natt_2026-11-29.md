# Session 686 — Ihopslagning: natt/2026-11-29 (685 regel 0117 + niva 1-skord for alla 290) fast-forward pa main. Ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BGA, BGB, exakt de och inga andra.

## Bakgrund
natt/2026-11-29 (aab4184) utgick fran da6f0af = origin/main. Grenen andrar scripts/skordare_290/ (kalibrera.py, kor_290.py, rapport_290.py + hjalpfiler) och tests/test_skordare_621.py (bara tillagg), ev. output/. Fast-forward ska ga utan rebase.

## BGA — kontroll
1. git fetch origin. git merge-base --is-ancestor origin/main origin/natt/2026-11-29 maste lyckas, annars STOPP (ingen rebase i denna session).
2. git log --oneline origin/main..origin/natt/2026-11-29 och git diff --stat origin/main...origin/natt/2026-11-29: redovisa. Andra sokvagar an scripts/skordare_290/, tests/ och output/: STOPP.
3. git diff origin/main...origin/natt/2026-11-29 -- tests/ far bara ha tillagda rader (0 borttagna). Annat: STOPP.
Nyckelord: ancestor.

## BGB — fast-forward, tester och stadning
1. git checkout natt/2026-11-29 (spara mot origin). Kor bash scripts/k.sh python3 -m pytest -q tests/test_skordare_621.py (natten: 68 passed i 685-korningen). Inte grona: git checkout main, STOPP (inget pushas).
2. git checkout main, git merge --ff-only origin/natt/2026-11-29. Misslyckas: STOPP.
3. git push origin main. Radera grenen lokalt (git branch -d natt/2026-11-29) och pa origin (git push origin --delete natt/2026-11-29). git status ren.
4. Redovisa git log --oneline da6f0af..HEAD med git show --stat --format='%h %s' per commit.
Nyckelord: SAMLAT.
