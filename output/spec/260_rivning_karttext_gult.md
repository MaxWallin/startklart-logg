# Session 260 — Rivningens kartsteg: hjälptexten "visas i grått" blir "visas i gult". Ingen deploy.

Bakgrund: efter 255 (deployad 256) ritas byggnaderna på tomten med gul kontur och vit halo; static/index.html rad ca 114 säger fortfarande "Klicka på byggnaden du vill riva. Byggnader på tomten visas i grått." Text inom godkänd riktning (Claude 2026-10-24). Kräver output/ko/254/KLAR.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under QZ, RA, RB, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md och docs/ref/ko.md först (specmallens regler gäller). All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i JS/Python med unicode-escapes, enkla citattecken. Högst 60 rader per Write/Edit. Inget befintligt test ändras, tas bort eller skippas; kräver ett befintligt test ordet 'grått' i den texten: STOPP (redovisa testnamnet). Använd aldrig ScheduleWakeup eller Monitor; avsluta ALDRIG turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Stäng aldrig av TLS-verifiering. Radera inget. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Commit aldrig en annan sessions ändringar; smutsig arbetskatalog eller opushade commits som inte är sessionens egna: STOPP. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga på main. Avsluta utan frågor.

## QZ — baslinje
Kräv output/ko/254/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Visa grep -rn 'visas i gr' static/ tests/ (alla träffar). Skriv BASLINJE.

## RA — text och test
static/index.html: 'Byggnader på tomten visas i grått.' ersätts med 'Byggnader på tomten visas i gult.' Ingen annan text eller fil i static/ ändras (eldstadens och attefallens texter orörda). Visa diffen.
Nytt test tests/test_rivning_karttext_260.py: index.html innehåller 'Byggnader på tomten visas i gult.' och inte 'visas i grått'; RV_STIL i static/js/map.js har fortfarande '#FACC15' (texten stämmer med färgen).
Skärmbild (Playwright channel='chrome' mot localhost, wait_until='domcontentloaded', rivning 0162 till kartsteget, mockad flygbild tillåten): output/korningar/260/kartsteg.png. Läs bilden med Read och citera hjälptexten.
Nyckelord: gult.

## RB — avslut
Hela sviten: starta 'nohup bash scripts/k.sh bash -c "python3 -m pytest tests/ -q > /tmp/svit_260.log 2>&1" > /dev/null 2>&1 & disown', vänta med upprepade förgrundskommandon 'bash scripts/k.sh python3 -c "import time; time.sleep(500)"' följt av tail på loggen tills slutraden finns. Mål 0 fel; ett test som faller redovisas med namn och isolerad omkörning (AVVIKELSE). Commit med STATUS.md i SAMMA commit ('## ⏳ Session 260 ...' överst, 'Senast uppdaterad: 2026-10-24 (session 260)'); STATUS.md under 20000 byte; test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 260 --bas <HEAD från QZ> sist; rapporten även till output/korningar/260/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
