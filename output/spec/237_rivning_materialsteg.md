# Session 237 — Rivningsflödet: steget 'Material i byggnaden' som fyller Materialinventeringen. Ingen deploy.

Max beslut 2026-10-21 12:35 (Godkänns): nytt kort steg i rivningsflödet, 'Material i byggnaden'. 10 rader (Asbest, PCB, Bly, Kvicksilver, Köldmedier/freoner, Impregnerat trä, Tjärpapp/kreosot, Elektronik och ljuskällor, Oljetank/cistern, Övrigt), var och en med valen Ja / Nej / Vet ej, obligatoriskt (inget förval). Vid Ja: fält 'Var i byggnaden' (kort fritext, obligatoriskt) och 'Hantering' förifyllt med 'Lämnas till godkänd mottagare' som kunden kan ändra. 'Återbruk' är valfri fritext. Grundprincip (Max 2026-10-21): återanvänd så mycket som möjligt mellan flödena — steget byggs med eldstadsflödets stegmall, stegmätare, validering och knappar; ingen egen variant. Svaren fyller Materialinventering-PDF:en från 235 (Vet ej skrivs 'Vet ej — kontrolleras före rivningsstart'). Kundens namn och e-post lagras inte. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Inget befintligt test ändras, tas bort eller skippas; montörsflödet och eldstadsflödet oförändrade.

Rättning inom gränsen: fastighetsbeteckningen visas som 'MENJA 6:' (kolon när enhet saknas) i Materialinventering — använd samma formateringsfunktion som eldstadsflödets handlingar i alla rivningshandlingar.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under NM, NN, NO, NP, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md, output/korningar/235/rapport.md och output/korningar/236/rapport.md först. All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII-Python/JS med unicode-escapes, enkla citattecken, inga kommentarer i try/except. HTML med riktig UTF-8. Högst 60 rader per Write/Edit. kundguide_layout.py ändras inte. VÄNTA PÅ SVITEN SÅ HÄR: starta 'bash scripts/k.sh bash -c "python3 -m pytest tests/ -q > /tmp/svit_237.log 2>&1"' med Bash-verktygets run_in_background, vänta sedan med upprepade förgrundskommandon 'bash scripts/k.sh python3 -c "import time; time.sleep(500)"' följt av tail på loggen tills slutraden finns. Använd aldrig ScheduleWakeup eller Monitor; avsluta ALDRIG turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Commit aldrig en annan sessions ändringar; smutsig arbetskatalog eller opushade commits som inte är sessionens egna: STOPP. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga på main. Avsluta utan frågor.

## NM — baslinje
Kräv output/ko/236/KLAR (annars STOPP, bara NP). git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Visa eldstadsflödets stegmall/validering som ska återanvändas (filer, funktioner) och var rivningens steg definieras. Visa var 'MENJA 6:' uppstår och eldstadens formateringsfunktion. Skriv BASLINJE.

## NN — steget och PDF:en
- Steget 'Material i byggnaden' placeras före steget där handlingarna skapas. Stegmätaren räknar med det. Mobil (390x844) ska fungera: raderna staplas.
- Validering: alla 10 rader besvarade; vid Ja krävs 'Var i byggnaden'. Felmeddelande på samma sätt som eldstadens.
- Backend: RivningRequest får fälten (lista per kategori: svar, plats, hantering; aterbruk) med validering (422 vid saknat svar). Materialinventering-PDF:en fylls med svaren. Rivningsplan-PDF:ens farligt-avfall-del: ändra inte innehållet i den här sessionen (lista i rapporten hur den skulle kunna använda svaren).
- Kolonrättningen enligt ovan.
- Nya tester tests/test_rivning_materialsteg_237.py: 422 utan svar; PDF visar Ja/Nej/Vet ej och plats; 'Vet ej'-texten; Hantering förifylld; formatering utan avslutande kolon; Playwright: steget visas, går inte vidare utan svar, går vidare med svar, desktop och mobil.
Nyckelord: Material i byggnaden.

## NO — kontroll i webbläsaren
Starta servern. Gå igenom rivningsflödet för Danderyd 0162 MENJA 6 med svaren Asbest Ja ('Eternitplattor på fasad'), Bly Vet ej, övriga Nej, återbruk 'Takpannor säljs'. Skärmbilder av steget (desktop och mobil) och sida 1 av Materialinventering som PNG (PyMuPDF) i output/korningar/237/. Ladda ner zip och lista medlemmarna. Läs bilderna och beskriv dem. Stoppa servern.
Nyckelord: skärmbild.

## NP — avslut
Hela sviten enligt Regler; mål 0 fel, eller endast fel som också faller på HEAD från NM (visa). Commit med STATUS.md i SAMMA commit ('## ⏳ Session 237 ...' överst, 'Senast uppdaterad: 2026-10-21 (session 237)'); STATUS.md under 20000 byte; test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 237 --bas <HEAD från NM> sist; rapporten även till output/korningar/237/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
