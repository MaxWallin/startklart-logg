# Session 230 — Rivningsflödet: foton som eget steg. Godkänd av Max i chatten 2026-10-20.

Max beslut 2026-10-20 (förslag 9 i docs/ref/rivning_vs_eldstad_224.md): fältet för foton av byggnaden (rv-fasad-foto) lyfts ut till ett eget steg 'Bilder' i rivningsflödets stegmätare, före sista steget, med samma uppladdningskomponent och samma regler som i dag (inget nytt krav på antal; samma texter som i dag, bara flyttade). Fungerar i mobil (375 px).

Läs om den här filen efter varje kontextsammanfattning. Rapportera under MK, ML, MM, MN, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md, docs/ref/rivning_vs_eldstad_224.md och sessionerna 223 och 227 i STATUS/arkivet först. All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i Python/JS med unicode-escapes för å/ä/ö, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Inget befintligt test ändras, tas bort eller skippas utom enligt raden Tillatna testandringar i prompten; nya tester i nya filer. Testsviten tar ca 30 min, längre än Bash-verktygets gräns: kör hela sviten i EN process med Bash-verktygets run_in_background (inte nohup eller &) och vänta med verktyget Monitor eller upprepade förgrundskommandon som läser utdatafilen; dela inte upp sviten; använd ALDRIG ScheduleWakeup (sessionen är headless och avslutas). Eldstadsflödet ska bete sig exakt som tidigare. Montörsflödet (KUNDFLODE=0), kundguide_layout.py och data/byggr/*.json orörda om inget annat sägs. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga på main. Avsluta utan frågor.

## MK — baslinje
Kräv output/ko/229/KLAR (annars STOPP, bara MN). git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Visa rivningsflödets steg och var rv-fasad-foto finns. Skriv BASLINJE.
Nyckelord: BASLINJE.

## ML — eget steg
Flytta enligt beslutet. Stegmätaren visar det nya steget. Validering och sparade värden oförändrade. Nytt test tests/test_rivning_fotosteg_230.py (Playwright: steget finns, uppladdning fungerar, handlingarna blir desamma som före flytten).
Nyckelord: Bilder.

## MM — kontroll
Skärmbilder output/e2e_230/rivning_bilder.png (dator) och rivning_bilder_375.png (mobil 375 px).
Nyckelord: e2e_230.

## MN — avslut
Skärmbilder enligt ovan mot lokal server, öppna med Read och beskriv. Hela sviten enligt Regler; ett test som faller körs en gång till för sig; går det: AVVIKELSE (instabilt). Cache-buster höjs för ändrade JS. Commit med STATUS.md i SAMMA commit ('## ⏳ Session 230 ... (ej deployad)' överst, 'Senast uppdaterad: 2026-10-20 (session 230)'); STATUS.md under 20000 byte (flytta äldsta sessionen till arkivet); test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 230 --bas <HEAD från första beteckningen> sist; rapporten även till output/korningar/230/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
