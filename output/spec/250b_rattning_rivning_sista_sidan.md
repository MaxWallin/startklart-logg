# Session 250 — Rättningar efter deploy 249: rivningens sista sida och guidens rubrikrad. Ingen deploy.

Claudes granskning av output/e2e_prod_249/extra/ (inom gränsen: rättning av fel; GRUNDPRINCIP: återanvänd eldstadens lösning). Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande), mot Neon bara SELECT. Inget befintligt test ändras, tas bort eller skippas. kundguide_layout.py ändras inte. Eldstadsflödet och montörsflödet oförändrade.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under PM, PN, PO, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md och output/korningar/249/rapport.md först. All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII-Python/JS med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Använd aldrig ScheduleWakeup eller Monitor; avsluta ALDRIG turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Stäng aldrig av TLS-verifiering. Commit aldrig en annan sessions ändringar; smutsig arbetskatalog eller opushade commits som inte är sessionens egna: STOPP. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga på main. Avsluta utan frågor.

## PM — baslinje
Kräv output/ko/251/KLAR (ihopslagningen av natt/2026-10-22). git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Skriv BASLINJE. Visa hur eldstadens sista sida formulerar nästa steg och hur den visar zip-storleken, och var rivningens motsvarigheter finns.

## PN — rättningar
1. Rivningens sista sida, rutan 'Nästa steg', säger i dag 'Ladda ner zip-filen och lämna in handlingarna till kommunens byggnadsnämndskontor. Komplettera gärna med foton på byggnaden (in- och utsida).' Det motsäger guiden (e-tjänsten). Ny text i samma form som eldstadens: 'Nästa steg: Ladda ner zip-filen och följ guiden (Guide_rivning.pdf) för att lämna in handlingarna i kommunens e-tjänst.' Inget om foton (guiden påminner där kommunen kräver det).
2. Zip-storleken under knappen visar '4 filer • 0,0 MB' för en zip på 46 kB. Använd samma formatering som eldstaden om den klarar små filer; annars: under 0,1 MB visas kB i heltal ('46 kB'). Gäller båda flödena bara om eldstadens formatering har samma fel — rätta då i den gemensamma funktionen.
3. Guidens rubrikrad i produktion: 'Rivningsanmälan · Danderyd kommun · Danderyd Menja 6' (kommunnamnet två gånger, eftersom webbgränssnittet skickar beteckningen med kommunnamn). Rubrikraden ska visa fastigheten utan kommunnamn, som eldstadens guide ('Margretelund 13:4' / 'MENJA 6' enligt samma regel som eldstaden). Rätta där beteckningen byggs eller tas emot, inte genom att ändra 246:s tester.
4. Nya tester tests/test_rivning_sista_sidan_250.py: texten i Nästa steg (ingen 'byggnadsnämndskontor'); storleken för 46 000 byte; rubrikraden för beteckningen 'Danderyd Menja 6' från webbgränssnittet innehåller 'Danderyd' bara en gång. Skärmbild av rivningens sista sida lokalt (0162 anmälan) och sida 1 av guiden som PNG i output/korningar/250/ (läs och beskriv).
Nyckelord: e-tjänst.

## PO — avslut
Hela sviten: starta 'bash scripts/k.sh bash -c "python3 -m pytest tests/ -q > /tmp/svit_250.log 2>&1"' med Bash-verktygets run_in_background, vänta med upprepade förgrundskommandon 'bash scripts/k.sh python3 -c "import time; time.sleep(500)"' följt av tail på loggen tills slutraden finns. Mål 0 fel; ett test som faller och går vid isolerad omkörning redovisas som AVVIKELSE (instabilt) med namnet. Commit med STATUS.md i SAMMA commit ('## ⏳ Session 250 ...' överst, 'Senast uppdaterad: 2026-10-22 (session 250)'); STATUS.md under 20000 byte; test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 250 --bas <HEAD från PM> sist; rapporten även till output/korningar/250/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
