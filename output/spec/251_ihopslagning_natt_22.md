# Session 251 — Ihopslagning av grenen natt/2026-10-22 (session 245) med main. Ingen deploy.

Max 2026-10-22 07:05: nattens prio 1 körs dagtid på gren och slås ihop (Godkänns). Claude har granskat 245 (output/granskning/245_kort.md) och godkänt ihopslagningen. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Ingen kod ändras utöver ihopslagningen. Bevakaren och vakten startas INTE om i sessionen (Claude lägger OMSTART efter KLAR).

Läs om den här filen efter varje kontextsammanfattning. Rapportera under PP, PQ, PR, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md och output/korningar/245/rapport.md först. All körning via bash scripts/k.sh. Använd aldrig ScheduleWakeup eller Monitor; avsluta ALDRIG turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Smutsig arbetskatalog eller opushade commits som inte är sessionens egna: STOPP. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga. Avsluta utan frågor.

## PP — förkontroll
Kräv output/ko/245/KLAR. git fetch. Visa git log --oneline -5 för main, origin/main och origin/natt/2026-10-22, samt git merge-base main origin/natt/2026-10-22. Är main inte förfader till grenen (fast-forward omöjlig): STOPP, inget mer än PR. Baslinje enligt CLAUDE.md. Skriv BASLINJE.

## PQ — ihopslagning
git switch main, git merge --ff-only origin/natt/2026-10-22. Undantag från regeln om andra sessioners commits: 245:s commits på grenen får föras till main med fast-forward och pushas. Hela sviten: starta 'bash scripts/k.sh bash -c "python3 -m pytest tests/ -q > /tmp/svit_251.log 2>&1"' med Bash-verktygets run_in_background, vänta med upprepade förgrundskommandon 'bash scripts/k.sh python3 -c "import time; time.sleep(500)"' följt av tail på loggen tills slutraden finns. Mål 0 fel; ett test som faller och går vid isolerad omkörning redovisas som AVVIKELSE (instabilt) med namnet; faller det igen: STOPP, ingen push. git push origin main. Visa HEAD = origin/main.
Nyckelord: fast-forward.

## PR — avslut
STATUS.md: '## ⏳ Session 251 ...' överst (ihopslagning av 245), 'Senast uppdaterad: 2026-10-22 (session 251)', under 20000 byte, test_docs_storlek passerar; commit 'docs: ihopslagning natt/2026-10-22 (session 251)' + push main. spegla_docs.py. Servern stoppad. granska.py --session 251 --bas <main-HEAD från PP> sist; rapporten även till output/korningar/251/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
