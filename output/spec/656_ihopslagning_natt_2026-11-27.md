# Session 656 — Ihopslagning: natt/2026-11-27 (653 skordaren, 655 vakt-regex) fast-forward pa main. Ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BCG, BCH, exakt de och inga andra.

## Bakgrund
natt/2026-11-27 (3b1769e) utgick fran aefb0ac = origin/main. Grenen andrar scripts/skordare_290/ (653), scripts/ko/vakt.py (655, en rad) och tester. Fast-forward ska ga utan rebase.

## BCG — kontroll
1. git fetch origin. git merge-base --is-ancestor origin/main origin/natt/2026-11-27 maste lyckas, annars STOPP (ingen rebase i denna session).
2. git log --oneline origin/main..origin/natt/2026-11-27 och git diff --stat origin/main...origin/natt/2026-11-27: redovisa. Andra sokvagar an scripts/skordare_290/, scripts/sok_*.py, scripts/ko/vakt.py, tests/ och output/: STOPP.
3. git diff origin/main...origin/natt/2026-11-27 -- scripts/ko/vakt.py ska vara exakt en andrad rad (regex r'\d+' -> r'\d+[b-z]?'). Annat: STOPP.
Nyckelord: ancestor.

## BCH — fast-forward, tester och stadning
1. git checkout natt/2026-11-27 (spara mot origin). Kor bash scripts/k.sh python3 -m pytest -q pa tests/test_skordare_621.py, tests/test_vakt_sessionsnamn_655.py och alla filer i tests/ vars namn innehaller vakt, bevakare eller _ko_ (lista dem forst; natten: 82 passed). Inte grona: git checkout main, STOPP (inget pushas).
2. git checkout main, git merge --ff-only origin/natt/2026-11-27. Misslyckas: STOPP.
3. git push origin main. Radera grenen lokalt (git branch -d natt/2026-11-27) och pa origin (git push origin --delete natt/2026-11-27). git status ren.
4. Redovisa git log --oneline aefb0ac..HEAD med git show --stat --format='%h %s' per commit (till nasta deployspec).
Nyckelord: SAMLAT.
