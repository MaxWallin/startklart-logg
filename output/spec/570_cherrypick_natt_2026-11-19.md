# 570 — Ta in natt/2026-11-19 (564: scripts/e2e_prod.py --befintlig-hojd) i main via cherry-pick. Ingen deploy.

Bakgrund: 564 KLAR, granskad av nattchatten 2026-11-19 01:45. Grenen natt/2026-11-19 har en commit 08b28f3 (scripts/e2e_prod.py --befintlig-hojd + output/kartlaggning_564/) med bas cfa28be. main har sedan gått till bc817fc (deploy 565j + docs), så fast-forward går inte. Max godkände deploy 565j 2026-11-20 08:20; sammanslagningen är Claudes beslut inom gränsen (verktyg, inte produktionskod).

## ANP — kontroll
- git fetch origin. git branch --show-current (ska vara main), git status (ska vara ren).
- git log --oneline origin/main -3 och origin/natt/2026-11-19 -3.
- origin/main maste vara bc817fc. Annars STOPP.
- git log --oneline origin/main..origin/natt/2026-11-19 ska ge exakt en commit, 08b28f3. Annars STOPP.
- git show --stat 08b28f3: bara scripts/e2e_prod.py och output/. Ror den startklart/, tests/, data/, static/ eller docs/regler: STOPP.

## ANQ — cherry-pick
- git cherry-pick 08b28f3. Konflikt: git cherry-pick --abort och STOPP (los inte konflikten).
- python3 -m py_compile scripts/e2e_prod.py.
- python3 scripts/e2e_prod.py --help ska visa --befintlig-hojd (kor inget mot produktionen).
- git push origin main. Hanger eller misslyckas: STOPP.

## ANR — avslut
- Rapport till output/korningar/570/rapport.md: HEAD lokalt main, origin/main, diff-stat for den nya commiten. Tester kors inte (ingen andring i startklart/).
- Grenen natt/2026-11-19 raderas INTE.
