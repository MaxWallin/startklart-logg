# Session 231 — Utredning: kommunernas e-tjänster för rivning (fält och bilagor) i de fem pilotkommunerna. Godkänd av Max i chatten 2026-10-20.

Max beslut 2026-10-20 (förslag 8 i docs/ref/rivning_vs_eldstad_224.md, förutsättning för förslag 6 kundguide och 5 startsidekort): kartlägg för Täby 0160, Norrtälje 0188, Vallentuna 0115, Österåker 0117 och Danderyd 0162 vilka e-tjänster som används för rivningslov och rivningsanmälan, vilka sidor och fält de har, och vilka bilagor kommunerna kräver. Bara offentliga sidor (kommunernas webbplatser och e-tjänsternas offentliga beskrivningar); ingen inloggning, inget BankID, inga formulär skickas. Ingen kodändring. Lägg inget nytt i data/byggr/*.json (Max beslutar efter utredningen).

Läs om den här filen efter varje kontextsammanfattning. Rapportera under MO, MP, MQ, MR, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md, docs/ref/rivning_vs_eldstad_224.md och sessionerna 223 och 227 i STATUS/arkivet först. All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i Python/JS med unicode-escapes för å/ä/ö, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Inget befintligt test ändras, tas bort eller skippas utom enligt raden Tillatna testandringar i prompten; nya tester i nya filer. Testsviten tar ca 30 min, längre än Bash-verktygets gräns: kör hela sviten i EN process med Bash-verktygets run_in_background (inte nohup eller &) och vänta med verktyget Monitor eller upprepade förgrundskommandon som läser utdatafilen; dela inte upp sviten; använd ALDRIG ScheduleWakeup (sessionen är headless och avslutas). Eldstadsflödet ska bete sig exakt som tidigare. Montörsflödet (KUNDFLODE=0), kundguide_layout.py och data/byggr/*.json orörda om inget annat sägs. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga på main. Avsluta utan frågor.

## MO — baslinje
git switch main, git pull --ff-only, HEAD = origin/main (visa). Visa hur eldstadens kartläggning ser ut (data/byggr/<kod>.json, output/spec/kartlaggning_*_2026-10-15.md) som mall. Skriv BASLINJE.
Nyckelord: BASLINJE.

## MP — kartläggning
Per kommun: e-tjänstens namn och URL, om rivningslov och rivningsanmälan är samma eller olika e-tjänster, kraven på handlingar (situationsplan, rivningsplan/kontrollplan, foton, fasadritning m.m.) ordagrant med källa och datum, avgift enligt taxa om den står på sidan. Hämtning med 2 s mellan anrop, robots respekteras. Skriv docs/ref/rivning_etjanst_231.md med en tabell per kommun och en jämförelse mot vad rivningsflödet producerar i dag.
Nyckelord: rivning_etjanst.

## MQ — förslag
Sist i dokumentet: vad som krävs för att bygga kundguide för rivning (förslag 6) per kommun, och vilka uppgifter som bara går att få genom inloggning i e-tjänsten (då behövs Max BankID, som i kartläggningen 2026-10-15). Högst 8 punkter.
Nyckelord: kundguide.

## MR — avslut
Ingen kodändring, sviten körs inte; bara test_docs_storlek. Commit med STATUS.md i SAMMA commit ('## ⏳ Session 231 ... (utredning)' överst, 'Senast uppdaterad: 2026-10-20 (session 231)'); STATUS.md under 20000 byte (flytta äldsta sessionen till arkivet); test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 231 --bas <HEAD från första beteckningen> sist; rapporten även till output/korningar/231/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
