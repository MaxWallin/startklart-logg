# Session 247 — Deploy-kontroll (bara läsning) av produktion e0f876e: Österåkers rivningshandlingar och fem kommuner. Ingen deploy. Godkänd av Max i chatten 2026-10-22 09:00 (fråga 3 'Godkänns').

Läs om den här filen efter varje kontextsammanfattning. Rapportera under PA, PB, PC, exakt de och inga andra.

## Regler
- Läs CLAUDE.md, STATUS.md, docs/ref/ko.md och output/korningar/242/rapport.md först. All körning via bash scripts/k.sh. Rå utdata under varje beteckning, ordagrant ur logs/k.log.
- Ingen kod ändras. Bara STATUS.md och docs/ under PC.
- INGA kommandon mot servern: ingen ssh, ingen scp, ingen docker. Tillåtet mot produktion: GET mot produktionssidan, scripts/e2e_prod.py utan --skicka (genererar handlingar som vid varje deploykontroll, skickar inget) och POST /api/mejl/forhandsvisa för kontrollen av montörsflödet. Mot Neon bara SELECT.
- Inga mejl. Hemligheter skrivs aldrig ut.
- Fel: redovisa och föreslå, rätta inte. Varje fallet kommando redovisas med utdata. Orsak bara när utdata visar den, annars 'orsaken är inte fastställd'. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. En skärmbild eller PDF-bild är bevis först när du öppnat den med Read och beskrivit den.
- Använd aldrig ScheduleWakeup eller Monitor; avsluta aldrig turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Playwright mot produktion: channel='chrome', page.goto med wait_until='domcontentloaded'.
- Commit och push utan fråga. Avsluta efter rapporten, utan frågor.

## Bakgrund
Deploy 242 (2026-10-21) kunde inte kontrollera produktionen eftersom Playwright-Chrome inte nådde nätet; session 243 visade att Chrome når nätet igen. Produktion kör e0f876e (serverns HEAD c988658). Main har sedan dess 244 och 246 som INTE är deployade — kontrollen gäller produktionen, inte main.

## PA — förkontroll
Baslinje enligt CLAUDE.md. git switch main, git pull --ff-only, HEAD = origin/main (visa). output/ko/246/KLAR ska finnas. Kör en Playwright-prob mot https://example.com/ (channel='chrome', domcontentloaded): faller den, STOPP och bara PC. Ingen testsvit (ingen kod ändras).

## PB — kontroll i produktion
Som IK i output/spec/203_deploy_201.md (läs den delen där): scripts/e2e_prod.py utan --skicka mot https://startklart.ai för 0160 LAHÄLL 12:9, 0188 MARUM 8:32, 0115 HACKSTA 1:14, 0117 MARGRETELUND 13:4, 0162 MENJA 6, utdata till output/e2e_prod_247/{kod}/. Ändra inte e2e_prod.py; faller det, redovisa och rätta inte. Godkänt per kommun: pilotrutan finns, fasadritningen i zip, guiden 1 sida (Danderyd högst 2 sidor), forhandsvisning: ok, sista sidan visar handlingarna.
Extra kontroller (filer i output/e2e_prod_247/extra/, öppna bilderna med Read och beskriv):
1. Rivning 0117 MARGRETELUND 13:4 i produktion (lov eller anmälan som flödet ger): ladda ner zip, lista medlemmarna, gör sida 1 av Materialinventering, Rivningsplan och Kontrollplan till PNG (PyMuPDF eller pypdfium2): alla tre visar 'Österåker' som kommun och fastigheten som 'Österåker Margretelund 13:4', aldrig 'Ej angivet'.
2. Samma för 0162 MENJA 6 (Danderyd) — oförändrat rätt.
3. Eldstad 0117: handlingarna visar Österåker.
4. Rivningens kartsteg 0117: skärmbild när kartan laddat (vänta tills flygbilden syns, högst 20 s); redovisa sekunder till flygbild.
5. Montörsflödet stängt: GET / visar pilotrutans text; POST /api/mejl/forhandsvisa med samma giltiga body som i 158 BA och 162 BS ger 404.
Nyckelord: e2e_prod_247.

## PC — avslut
STATUS.md: '## ⏳ Session 247 ...' överst med resultatet per kommun och de fem extra kontrollerna, 'Senast uppdaterad: 2026-10-22 (session 247)', STATUS.md under 20000 byte, test_docs_storlek passerar. Commit 'docs: kontroll av produktion (session 247)' + push main. python3 scripts/kontrollera_integritet.py, python3 scripts/spegla_docs.py, bash scripts/server.sh status (stoppad). Sist: python3 scripts/granska.py --session 247 --bas <HEAD från PA>. Skriv därefter rapporten. VPS: ej kontrollerad.
