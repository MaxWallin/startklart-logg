# Session 198 — Ihopslagning natt/2026-10-19b med main + startsidan ('Riva' bort, ny Eldstad-text), i en session

Session 196 stoppade korrekt: specen satte 'Senast uppdaterad: session 196' i merge-commiten men lade rubriken '## ... Session 196' först efter sviten, så test_docs_storlek::test_senast_uppdaterad_session_har_egen_rubrik föll; allt backades (main = 98e3a1a). Session 197 stoppade därför i baslinjen. Felet låg i Claudes spec, inte i koden. Den här sessionen gör båda sakerna med STATUS.md hel i varje commit.

Max beslut 2026-10-19 (gäller fortfarande): (1) natt/2026-10-19b (661eef9, session 194) slås ihop med main, (2) rutan 'Riva' tas bort ur 'Kommer snart' på startsidan, (3) Eldstad-kortets undertext blir exakt 'Anmälan — alla handlingar och guide till kommunens e-tjänst' (tankstreck U+2014; i JS som unicode-escape). Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under HN, HO, HP, HQ, exakt de och inga andra.

## HN — baslinje
git switch main, git pull --ff-only, arbetskatalogen ren. HEAD = origin/main = 98e3a1a och origin/natt/2026-10-19b = 661eef9, annars STOPP. python3 scripts/baslinje.py --head 98e3a1a. Skriv BASLINJE.

## HO — merge med hel STATUS.md
- git merge --no-ff --no-commit natt/2026-10-19b. Konflikter får bara lösas i STATUS.md och docs/status_arkiv.md (behåll allt innehåll från båda sidor); konflikt i annan fil: git merge --abort och STOPP.
- Innan merge-commiten: STATUS.md får överst rubriken '## ⏳ Session 198 (2026-10-19) — natt/2026-10-19b (194) ihopslagen med main; startsidan utan Riva, ny Eldstad-text (ej deployad)' med 2-4 rader innehåll, 'Senast uppdaterad: 2026-10-19 (session 198)', Session 194-rubriken markeras ihopslagen i session 198. Kör python3 -m pytest tests/test_docs_storlek.py -q, ska passera, annars rätta bara STATUS.md/status_arkiv.md (flytta äldsta session till arkivet vid behov).
- git commit -m 'merge: natt/2026-10-19b (session 194) in i main'. Ingen push ännu.
Nyckelord: merge.

## HP — startsidan
- Rutan för kategorin 'Riva' renderas inte under 'Kommer snart' (filtrera bort just den i buildCats i static/js/ui.js; CATS-data, WIZARDS och andra vyer orörda). Fem blurrade rutor kvar.
- Eldstad-kortets undertext (PILOT_CARDS i ui.js) exakt enligt ovan. Rivning-kortet oförändrat. Cache-busting (?v=) uppdateras.
- Ny testfil tests/test_startsida_198.py: exakt fem blurrade rutor, ingen med texten 'Riva', Eldstad-kortets undertext exakt. tests/test_startsida_195.py oförändrat; faller det: STOPP och rapportera vilken assert (ändra inte testet).
- Skärmbilder output/e2e_198/start_dator.png (1280) och start_mobil.png (390); öppna med Read och beskriv.
- Commit 'feat(session198): startsidan utan Riva, ny text pa Eldstad-kortet'. Ingen push ännu.
Nyckelord: Kommer snart.

## HQ — svit, push och avslut
- Hela sviten (standardserver, utan KUNDFLODE/MEJL_AKTIV satta): 2283 + 8 (194) + nya från HP passed, 1 skipped, inga ändrade befintliga tester. Faller något: rätta inte, git reset --hard 98e3a1a (ingenting är pushat) och STOPP med rapport.
- Grön: git push origin main. Grenen tas inte bort.
- spegla_docs.py. Servern stoppad. granska.py --session 198 --bas 98e3a1a sist, rapporten efter. VPS: ej kontrollerad (inga serverkommandon). Skriv ordet granska.
