# Session 228 — Rivningsflödet: avgiftstexten, "rr" och "skälläge". Godkänd av Max i chatten 2026-10-20.

Max beslut 2026-10-20 (Godkänner alla förslag i docs/ref/rivning_vs_eldstad_224.md): (1) texterna i rivningsflödet som säger att rivningsanmälan normalt är avgiftsfri ('Normalt ingen avgift' m.fl.) ändras till 'Avgift tas ut enligt kommunens taxa.' — samma mening överallt där rivningsflödet nämner avgift för lov eller anmälan; (2) rivningsplan.py 'Bly (målning, rr)' blir 'Bly (målning, rör)'; (3) 'ursprungligt skälläge' i rivningsplan.py: visa hela meningen och omgivande rader i rapporten, och ändra till 'ursprungligt skick' endast om meningen handlar om att återställa platsen/marken efter rivning; annars lämna den och skriv 'Osäkert — Max'.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under MC, MD, ME, MF, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md, docs/ref/rivning_vs_eldstad_224.md och sessionerna 223 och 227 i STATUS/arkivet först. All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i Python/JS med unicode-escapes för å/ä/ö, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Inget befintligt test ändras, tas bort eller skippas utom enligt raden Tillatna testandringar i prompten; nya tester i nya filer. Testsviten tar ca 30 min, längre än Bash-verktygets gräns: kör hela sviten i EN process med Bash-verktygets run_in_background (inte nohup eller &) och vänta med verktyget Monitor eller upprepade förgrundskommandon som läser utdatafilen; dela inte upp sviten; använd ALDRIG ScheduleWakeup (sessionen är headless och avslutas). Eldstadsflödet ska bete sig exakt som tidigare. Montörsflödet (KUNDFLODE=0), kundguide_layout.py och data/byggr/*.json orörda om inget annat sägs. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga på main. Avsluta utan frågor.

## MC — baslinje
Kräv output/ko/227/KLAR (annars STOPP, bara MF). git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. grep -rn i static/js/rivning.js, static/index.html, startklart/ efter 'avgift' (skiftlägesokänsligt) i rivningsflödets filer och visa träffarna. Skriv BASLINJE.
Nyckelord: BASLINJE.

## MD — avgiftstexten
Ändra enligt (1). Tabell: fil, rad, före, efter. Nytt test tests/test_rivning_avgift_228.py: ingen text i rivningsflödets filer innehåller 'ingen avgift' (skiftlägesokänsligt) och varje avgiftsmening är 'Avgift tas ut enligt kommunens taxa.'
Nyckelord: taxa.

## ME — rivningsplanens ord
Enligt (2) och (3). Generera en rivningsplan-PDF lokalt för 0160 LAHÄLL 12:9 och visa med pypdf att 'rör' står där 'rr' stod. Nytt test tests/test_rivningsplan_ord_228.py.
Nyckelord: rivningsplan.

## MF — avslut
Skärmbild output/e2e_228/rivning_resultat.png (resultatsidan med avgiftstexten), öppna med Read och beskriv. Hela sviten enligt Regler; ett test som faller körs en gång till för sig; går det: AVVIKELSE (instabilt). Cache-buster höjs för ändrade JS. Commit med STATUS.md i SAMMA commit ('## ⏳ Session 228 ... (ej deployad)' överst, 'Senast uppdaterad: 2026-10-20 (session 228)'); STATUS.md under 20000 byte (flytta äldsta sessionen till arkivet); test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 228 --bas <HEAD från första beteckningen> sist; rapporten även till output/korningar/228/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
