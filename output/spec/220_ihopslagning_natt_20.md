# Session 220 — Ihopslagning av grenen natt/2026-10-20 (session 216, regressionsskript) med main. Godkänd av Max i chatten 2026-10-20.

Max beslut 2026-10-20 09:40: grenen slås ihop med main om allt är grönt. Claudes granskning av 216: grön (2 commits 73ff245, 665c1dc; bara scripts/regression_kommuner.py, tests/test_regression_kommuner_216.py, STATUS.md, docs/status_arkiv.md; inga produktionskommandon; 1 instabilt test gick vid omkörning). Ingen kodändring i sessionen, ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under KS, KT, KU, exakt de och inga andra.

## KS — baslinje
Kräv output/ko/216/KLAR och output/ko/219/KLAR (annars STOPP, bara KU). git fetch. git switch main, git pull --ff-only (visa HEAD). git log --oneline main..origin/natt/2026-10-20 ska visa exakt 73ff245 och 665c1dc, annars STOPP. Arbetskatalogen ren (ospårade filer: redovisa och fortsätt). Skriv BASLINJE.

## KT — ihopslagning
git merge --no-ff origin/natt/2026-10-20 -m 'merge: natt/2026-10-20 (session 216) in i main'. Konflikter får bara lösas i STATUS.md och docs/status_arkiv.md (behåll båda sidornas sessionsrubriker, nyast överst; STATUS.md under 20000 byte, äldsta sessionen flyttas till arkivet vid behov). Konflikt i någon annan fil: git merge --abort och STOPP. STATUS.md: rubriken '## ✅ Session 220 (2026-10-20) — Ihopslagning natt/2026-10-20 (216) in i main' överst och 'Senast uppdaterad: 2026-10-20 (session 220)' i SAMMA commit som ihopslagningen (git commit --amend före push är tillåtet). Starta servern och kör hela sviten; ett test som faller körs en gång till för sig; går det: AVVIKELSE (instabilt); faller det igen: git reset --hard till HEAD från KS, ingen push, STOPP. Annars push main.
Nyckelord: merge.

## KU — avslut
git log --oneline -5, git status. spegla_docs.py. Servern stoppad. granska.py --session 220 --bas <HEAD från KS> sist; rapporten även till output/korningar/220/rapport.md. VPS: ej kontrollerad (inga serverkommandon). Skriv ordet granska.
