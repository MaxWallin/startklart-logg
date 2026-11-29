# Session 235 — Rivningsflödet: Materialinventering som egen handling (PDF). Ingen deploy.

Max beslut 2026-10-21 08:25: materialinventering blir en handling i rivningsflödet (Godkänns). Underlag: docs/ref/rivning_etjanst_231.md — Österåker kräver 'Ifylld materialinventering', Danderyd 'Miljö- och materialinventering som dokumenterar farliga ämnen och material', Norrtälje 'Rivningsplan och miljöinventering'. I dag finns relaterad text bara inuti Rivningsplan-PDF:en. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT, ingen webbhämtning. Inget befintligt test ändras, tas bort eller skippas. Kommunernas krav (data/byggr/*.json) ändras inte. Eldstadsflödet och montörsflödet oförändrade.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under NE, NF, NG, NH, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md, docs/ref/rivning_etjanst_231.md och docs/ref/rivning_vs_eldstad_224.md först. All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII-Python/JS med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Inget namn, fält-id eller alternativ lånas från en kommuns e-tjänst eller mall (Österåkers PDF-mall används inte). VÄNTA PÅ SVITEN SÅ HÄR (Monitor och ScheduleWakeup avslutar den headless sessionen): starta 'bash scripts/k.sh bash -c "python3 -m pytest tests/ -q > /tmp/svit_235.log 2>&1"' via run_in_background, vänta sedan med upprepade förgrundskommandon 'bash scripts/k.sh python3 -c "import time; time.sleep(500)"' följt av tail på loggen tills slutraden finns. Avsluta ALDRIG turen medan något kör. Commit aldrig en annan sessions ändringar; smutsig arbetskatalog eller opushade commits som inte är sessionens egna: STOPP. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga på main. Avsluta utan frågor.

## NE — baslinje och kartläggning i koden
Kräv output/ko/233/KLAR (annars STOPP, bara NH). git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Visa i generators/rivningsplan.py, routes/rivning.py och static/js/rivning.js vilka uppgifter om farliga ämnen/material, avfall och återbruk som kunden redan anger (fält-id, alternativ, var de hamnar i PDF:en). Skriv BASLINJE.

## NF — PDF Materialinventering
- Ny generator generators/materialinventering.py som bygger PDF:en ur de uppgifter kunden REDAN anger (inga nya obligatoriska fält). Innehåll: rubrik 'Materialinventering', fastighetsbeteckning, kommun, byggnad som rivs, datum; tabell per materialkategori (asbest, PCB, bly, kvicksilver, köldmedier/freoner, impregnerat trä, tjärpapp/kreosot, elektronik och ljuskällor, oljetank/cistern, övrigt) med kolumnerna Förekommer (Ja/Nej/Ej angivet), Var i byggnaden, Hantering; ett avsnitt Återbruk om kunden angett det. Kategori som kunden inte kan ange i dag skrivs 'Ej angivet' — lägg INTE till nya fält i formuläret; lista i rapporten vilka kategorier som saknar fält (Max beslutar om nya fält).
- Filnamn efter innehåll: 'N_Materialinventering.pdf' med nästa nummer efter Rivningsplan i båda varianterna (lov och anmälan). Kunden får alltid PDF.
- Handlingen ska följa samma gemensamma funktioner som övriga rivningshandlingar: zip (startklart/zip_handlingar.py), nedladdningssidan och listan över handlingar (saknade_handlingar/upload.py om de används i rivning). Zip-medlemmar = listan på sidan.
- Gäller alla fem pilotkommuner (inte villkorat per kommun).
- Nya tester tests/test_materialinventering_235.py: PDF skapas och innehåller rubriken och alla tio kategorier; 'Ej angivet' när uppgift saknas; filen finns i zip och i listan på nedladdningssidan för lov och anmälan; befintliga rivningshandlingars nummer/namn i övrigt oförändrade utom att den nya läggs sist.
Nyckelord: Materialinventering.

## NG — kontroll i webbläsaren
Starta servern, gå igenom rivningsflödet för Österåker 0117 MARGRETELUND 13:4 och Danderyd 0162 MENJA 6 (lov resp. anmälan som flödet ger), ladda ner zip, lista medlemmarna och visa sidan 1 av Materialinventering som PNG (PyMuPDF) i output/korningar/235/. Läs PNG:n och beskriv innehållet. Stoppa servern.
Nyckelord: zip.

## NH — avslut
Hela sviten enligt Regler; mål 0 fel, eller endast fel som också faller på HEAD från NE (visa). Commit med STATUS.md i SAMMA commit ('## ⏳ Session 235 ...' överst, 'Senast uppdaterad: 2026-10-21 (session 235)'); STATUS.md under 20000 byte; test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 235 --bas <HEAD från NE> sist; rapporten även till output/korningar/235/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
