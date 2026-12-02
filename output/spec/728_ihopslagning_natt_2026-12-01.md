# Session 728 — Ihopslagning: natt/2026-12-01 (722+725 skordarens pass2-precision) pa main. Ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BKF, BKG, exakt de och inga andra.

## Bakgrund
natt/2026-12-01 (e07793a) utgick fran 422daa2. main har sedan dess fatt 589e824 (docs: CLAUDE.md, STATUS.md, docs/status_arkiv.md fran deploy 726b). Fast-forward gar darfor inte; en vanlig merge (git merge --no-ff --no-edit) ska ga utan konflikt eftersom grenen bara andrar scripts/skordare_290/, tests/test_skordare_621.py och ev. output/.

## BKF — kontroll
1. git fetch origin. git merge-base origin/main origin/natt/2026-12-01 ska vara 422daa2 (forsta 7 tecken), annars STOPP. git log --oneline 422daa2..origin/main ska bara visa 'docs:'-commits, annars STOPP.
2. git log --oneline origin/main..origin/natt/2026-12-01 och git diff --stat origin/main...origin/natt/2026-12-01: redovisa. Andra sokvagar an scripts/skordare_290/, tests/ och output/: STOPP.
3. git diff origin/main...origin/natt/2026-12-01 -- tests/ far bara ha tillagda rader (0 borttagna). Annat: STOPP.
Nyckelord: merge-base.

## BKG — merge, tester och stadning
1. git checkout main (= origin/main). git merge --no-ff --no-edit origin/natt/2026-12-01. Konflikt: git merge --abort, STOPP (inget pushas).
2. bash scripts/k.sh python3 -m pytest -q tests/test_skordare_621.py (natten: 81 passed). Inte grona: STOPP, inget pushas (redovisa; ingen reset).
3. git push origin main. Radera grenen lokalt om den finns (git branch -d natt/2026-12-01) och pa origin (git push origin --delete natt/2026-12-01). git status ren.
4. Redovisa git log --oneline 589e824..HEAD med git show --stat --format='%h %s' per commit.
Nyckelord: SAMLAT.
