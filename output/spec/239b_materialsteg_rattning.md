# Session 239 — Rivningsflödet: rättningar i materialsteget och Materialinventering efter 237. Ingen deploy. (Version b: ersätter 239_materialsteg_rattning.md; punkt 3 ändrad.)

Claudes granskning av 237:s skärmbilder (output/korningar/237/material_desktop.png, material_mobil.png, materialinventering_sida1.png) — inom gränsen: rättning av fel och återanvändning enligt Max grundprincip 2026-10-21 (återanvänd så mycket som möjligt mellan flödena):
1. Valen Ja / Nej / Vet ej är webbläsarens standardradioknappar. Eldstadsflödet använder valrutor (t.ex. 'Nyinstallation av eldstad' / 'Väsentlig ändring av befintlig eldstad', 'Villa/småhus' …). Använd samma valrutekomponent och CSS som eldstaden — inga egna stilar.
2. Mobil (390x844): radioknappen och texten hamnar på olika rader (texten förskjuten under knappen). Löses av punkt 1; kontrollera ändå.
3. Fastighetsbeteckningen: 237 använder nu eldstadens full_beteckning ('Danderyd Menja 6' = Lantmäteriets registerformat) — behåll den. Rätta bara zip-namnet 'rivning_menja_6_.zip' (avslutande understreck när enhet saknas) med samma hjälpfunktion som eldstadens filnamn.
4. PDF: texten 'Vet ej — kontrolleras före rivningsstart' i kolumnen Förekommer flyter in i kolumnen Var i byggnaden. Radbryt i cellen (eller skriv 'Vet ej' i Förekommer och 'Kontrolleras före rivningsstart' i Var i byggnaden) — ingen text får överlappa.
Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Inget befintligt test ändras, tas bort eller skippas; montörsflödet och eldstadsflödet oförändrade.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under NU, NV, NW, NX, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md och output/korningar/237/rapport.md och 238/rapport.md först. All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII-Python/JS med unicode-escapes, enkla citattecken, inga kommentarer i try/except. HTML med riktig UTF-8. Högst 60 rader per Write/Edit. kundguide_layout.py ändras inte. VÄNTA PÅ SVITEN SÅ HÄR: starta 'bash scripts/k.sh bash -c "python3 -m pytest tests/ -q > /tmp/svit_239.log 2>&1"' med Bash-verktygets run_in_background, vänta sedan med upprepade förgrundskommandon 'bash scripts/k.sh python3 -c "import time; time.sleep(500)"' följt av tail på loggen tills slutraden finns. Använd aldrig ScheduleWakeup eller Monitor; avsluta ALDRIG turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Commit aldrig en annan sessions ändringar; smutsig arbetskatalog eller opushade commits som inte är sessionens egna: STOPP. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga på main. Avsluta utan frågor.

## NU — baslinje
Kräv output/ko/238/KLAR (annars STOPP, bara NX). git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Visa eldstadens valrutekomponent (fil, klass/funktion), eldstadens formatering av filnamn, och var rivningen avviker. Skriv BASLINJE.

## NV — rättning
Punkterna 1-4 ovan. Nya tester tests/test_rivning_materialsteg_239.py: materialstegets val använder eldstadens valruteklass (samma CSS-klass/komponent); PDF-text innehåller 'Menja 6' och inte 'Menja 6:'; zip-namnet slutar inte med '_'; i PDF:en överlappar inga textrader (PyMuPDF: inga textrutor i samma rad som skär varandra); Playwright mobil 390x844: varje vals text ligger på samma rad som dess markering (bounding boxes).
Nyckelord: valruta.

## NW — kontroll i webbläsaren
Starta servern. Samma genomgång som 237 NO (Danderyd 0162 MENJA 6; Asbest Ja 'Eternitplattor på fasad', Bly Vet ej, övriga Nej, återbruk 'Takpannor säljs') + Österåker 0117 MARGRETELUND 13:4. Skärmbilder av steget desktop och mobil och sida 1 av Materialinventering (PyMuPDF) i output/korningar/239/; jämför med eldstadens steg 2 (skärmbild). Läs bilderna och beskriv dem. Lista zip-medlemmar och zip-namn. Stoppa servern.
Nyckelord: skärmbild.

## NX — avslut
Hela sviten enligt Regler; mål 0 fel, eller endast fel som också faller på HEAD från NU (visa). Commit med STATUS.md i SAMMA commit ('## ⏳ Session 239 ...' överst, 'Senast uppdaterad: 2026-10-21 (session 239)'); STATUS.md under 20000 byte; test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 239 --bas <HEAD från NU> sist; rapporten även till output/korningar/239/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
