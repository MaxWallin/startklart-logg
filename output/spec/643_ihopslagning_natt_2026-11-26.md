# Session 643 — Ihopslagning: natt/2026-11-26 (640, skordaren) rebase pa main + fast-forward. Ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BBF, BBG, exakt de och inga andra.

## Bakgrund
natt/2026-11-26 (3d55141, session 640) utgick fran 402a4cd. main ar nu da2caef (fb740a0 docs 639d + da2caef 642b). Grenen andrar bara scripts/skordare_290/ och tests/test_skordare_621.py.

## BBF — rebase
1. git fetch origin. git log --oneline origin/main..origin/natt/2026-11-26 och git diff --stat origin/main...origin/natt/2026-11-26: redovisa. Andra sokvagar an scripts/skordare_290/, tests/test_skordare_621.py och output/kartlaggning_621/: STOPP.
2. git checkout natt/2026-11-26 (spara mot origin), git rebase origin/main. Konflikt: git rebase --abort, git checkout main, STOPP.
3. Kor bash scripts/k.sh python3 -m pytest -q tests/test_skordare_621.py tests/test_grundprofil_620.py tests/test_docs_storlek.py. Inte grona: git checkout main, STOPP (inget pushas).
4. Redovisa nya hashar: git log --oneline origin/main..HEAD och git show --stat --format='%h %s' for varje commit.
Nyckelord: rebase.

## BBG — fast-forward och stadning
git checkout main, git merge --ff-only natt/2026-11-26, git push origin main. Radera grenen lokalt (git branch -d) och pa origin (git push origin --delete natt/2026-11-26). git status ren. Redovisa git log --oneline fb740a0..HEAD med git show --stat --format= per commit (behovs till nasta deployspec).
Nyckelord: SAMLAT.
