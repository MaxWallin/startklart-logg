# Session 197 — Startsidan: 'Riva' bort ur Kommer snart, ny undertext på Eldstad-kortet

Max beslut 2026-10-19 efter skärmbilderna från 195: (1) rutan 'Riva' under 'Kommer snart' tas bort helt (Rivning-kortet ovanför räcker), (2) Eldstad-kortets undertext blir exakt 'Anmälan — alla handlingar och guide till kommunens e-tjänst'. Inget annat ändras. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under HK, HL, HM, exakt de och inga andra.

## HK — baslinje
git switch main, git pull --ff-only, arbetskatalogen ren. origin/main ska innehålla merge-commiten från session 196 ('merge: natt/2026-10-19b') och output/ko/196/KLAR ska finnas; annars STOPP. Baslinje enligt CLAUDE.md. Visa med grep var startsidans kort och den blurrade listan byggs (195). Skriv BASLINJE.

## HL — ändringarna
- Rutan för kategorin 'Riva' renderas inte i 'Kommer snart' (filtrera bort just den i startsidans rendering; kategoridata och andra vyer orörda). Övriga fem blurrade rutor oförändrade.
- Eldstad-kortets undertext exakt: 'Anmälan — alla handlingar och guide till kommunens e-tjänst' (tankstreck U+2014; i JS/Python som unicode-escape). Rivning-kortets text oförändrad.
- Cache-busting (?v=) uppdateras.
- Ny testfil tests/test_startsida_197.py: ingen ruta med texten 'Riva' under 'Kommer snart' (exakt fem blurrade rutor), Eldstad-kortets undertext exakt enligt ovan. tests/test_startsida_195.py oförändrat; faller det på antalet rutor: STOPP och rapportera vilken assert (ändra inte testet).
- Skärmbilder output/e2e_197/start_dator.png (1280) och start_mobil.png (390); öppna med Read och beskriv.
Nyckelord: Kommer snart.

## HM — svit och avslut
- Hela sviten: alla befintliga gröna + nya, 1 skipped, inga ändrade tester.
- Commit 'feat(session197): startsidan utan Riva, ny text pa Eldstad-kortet' och push av main; sedan 'docs: uppdatera STATUS.md' ('## ⏳ Session 197 (2026-10-19) — ... (ej deployad)' överst, 'Senast uppdaterad: 2026-10-19 (session 197)', test_docs_storlek passerar) och push.
- spegla_docs.py. Servern stoppad. granska.py --session 197 --bas <main före sessionen> sist, rapporten efter. VPS: ej kontrollerad (inga serverkommandon). Skriv ordet granska.
