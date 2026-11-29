# Session 229 — Rivningsflödet: handlingarna som zip och nedladdningssida som i eldstadsflödet. Godkänd av Max i chatten 2026-10-20.

Max beslut 2026-10-20 (förslag 7 i docs/ref/rivning_vs_eldstad_224.md): rivningsflödets sista sida ger samma upplevelse som eldstadsflödets: alla handlingar som en zip med filnamn efter innehåll, och samma nedladdningssida/nedladdningslänk-mönster som eldstad (/api/eldstad/nedladdning_data eller motsvarande). Återanvänd eldstadens kod (gemensam funktion), kopiera inte. Inget mejl skickas. Kunden får alltid PDF. Kundens namn och e-post lagras inte.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under MG, MH, MI, MJ, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md, docs/ref/rivning_vs_eldstad_224.md och sessionerna 223 och 227 i STATUS/arkivet först. All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i Python/JS med unicode-escapes för å/ä/ö, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Inget befintligt test ändras, tas bort eller skippas utom enligt raden Tillatna testandringar i prompten; nya tester i nya filer. Testsviten tar ca 30 min, längre än Bash-verktygets gräns: kör hela sviten i EN process med Bash-verktygets run_in_background (inte nohup eller &) och vänta med verktyget Monitor eller upprepade förgrundskommandon som läser utdatafilen; dela inte upp sviten; använd ALDRIG ScheduleWakeup (sessionen är headless och avslutas). Eldstadsflödet ska bete sig exakt som tidigare. Montörsflödet (KUNDFLODE=0), kundguide_layout.py och data/byggr/*.json orörda om inget annat sägs. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga på main. Avsluta utan frågor.

## MG — baslinje
Kräv output/ko/228/KLAR (annars STOPP, bara MJ). git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Visa hur eldstad bygger zip och nedladdningssida (funktioner, routes, JS) och hur rivning gör i dag. Skriv BASLINJE.
Nyckelord: BASLINJE.

## MH — zip och nedladdning
Bygg rivningens zip och nedladdningssida med eldstadens gemensamma funktioner (bryt ut till delad modul vid behov; eldstad oförändrat beteende, eldstadens tester gröna). Filnamn efter innehåll (som eldstad). Nya tester tests/test_rivning_zip_229.py (zip-medlemmar = listan på sista sidan, PDF, filnamn) och tests/test_rivning_nedladdning_229.py.
Nyckelord: zip.

## MI — kontroll
Kör rivningsflödet hela vägen mot lokal server för 0160 LAHÄLL 12:9 (lovpliktig och anmälningspliktig variant). Spara zip och skärmbild av sista sidan till output/e2e_229/; visa zip-listan (unzip -l). Kör även eldstadens e2e mot lokal server för 0160 och visa att zip-listan är oförändrad mot output/regression/2026-10-20/ (regression_kommuner.py, bara 0160 räcker).
Nyckelord: e2e_229.

## MJ — avslut
Skärmbilder enligt ovan mot lokal server, öppna med Read och beskriv. Hela sviten enligt Regler; ett test som faller körs en gång till för sig; går det: AVVIKELSE (instabilt). Cache-buster höjs för ändrade JS. Commit med STATUS.md i SAMMA commit ('## ⏳ Session 229 ... (ej deployad)' överst, 'Senast uppdaterad: 2026-10-20 (session 229)'); STATUS.md under 20000 byte (flytta äldsta sessionen till arkivet); test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 229 --bas <HEAD från första beteckningen> sist; rapporten även till output/korningar/229/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
