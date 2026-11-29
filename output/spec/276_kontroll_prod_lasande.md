# Session 276 — Deploy-kontroll (bara läsning) av produktion 5bbcc53 efter deploy 275: fem kommuner + extra kontroller som 275 inte kunde köra. Ingen deploy. Godkänd av Max i chatten 2026-10-25 (val 'e2e i produktion').

Läs om den här filen efter varje kontextsammanfattning. Rapportera under TR, TS, TT, exakt de och inga andra.

## Regler
- Läs CLAUDE.md, STATUS.md, docs/ref/ko.md, docs/ref/chrome_nat_mac.md och output/korningar/275/rapport.md först. All körning via bash scripts/k.sh. Rå utdata under varje beteckning, ordagrant ur logs/k.log.
- Ingen kod ändras. Bara STATUS.md och docs/ under TT.
- INGA kommandon mot servern: ingen ssh, ingen scp, ingen docker. Tillåtet mot produktion: GET mot produktionssidan, scripts/e2e_prod.py utan --skicka (genererar handlingar som vid varje deploykontroll, skickar inget), Playwright genom webbgränssnittet och POST /api/mejl/forhandsvisa för kontrollen av montörsflödet. Inga andra direkta API-anrop. Mot Neon bara SELECT. Stäng ALDRIG av TLS-verifiering.
- Inga mejl. Hemligheter skrivs aldrig ut.
- INGEN testsvit och ingen lokal server före kontrollen: Chrome på Macen tappar nätet efter hela sviten (261, 269, 275) men fungerade före sviten i 275.
- Chrome mot produktion ALLTID med args=['--no-proxy-server'], channel='chrome', page.goto med wait_until='domcontentloaded'. e2e_prod.py via omslag output/e2e_prod_276/kor.py som output/e2e_prod_259/kor.py; ändra inte scripts/e2e_prod.py.
- Fel: redovisa och föreslå, rätta inte. Varje fallet kommando redovisas med utdata. Orsak bara när utdata visar den, annars 'orsaken är inte fastställd'. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. En skärmbild eller PDF-bild är bevis först när du öppnat den med Read och beskrivit den.
- Använd aldrig ScheduleWakeup eller Monitor; avsluta aldrig turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium.
- Commit och push utan fråga. Avsluta efter rapporten, utan frågor.

## Bakgrund
Deploy 275 (2026-10-25 10:4x) satte produktion på 5bbcc53 (265, 266, 267, 270, 272, 273, 274), serverns HEAD a455ce3. TN i 275 kunde inte köras (Chrome-timeout efter sviten). Claude kontrollerade själv från chatten: flamman på startsidan, eldstad Danderyd steg 2 utan tilluftsfält, rökrör dolt före modellval, Entreprenör bara Företagsnamn.

## TR — förkontroll
Baslinje enligt CLAUDE.md. git switch main, git pull --ff-only, HEAD = origin/main = a455ce3 (visa). output/ko/275/KLAR ska finnas. Preflight (variant a, sedan d om a faller) mot https://example.com/ och https://startklart.ai/: faller båda, STOPP och bara TT. Skriv BASLINJE.

## TS — kontroll i produktion
Som IK i output/spec/203_deploy_201.md (läs den delen där): e2e_prod.py utan --skicka mot https://startklart.ai för 0160 LAHÄLL 12:9, 0188 MARUM 8:32, 0115 HACKSTA 1:14, 0117 MARGRETELUND 13:4, 0162 MENJA :6, utdata till output/e2e_prod_276/{kod}/. Godkänt per kommun: pilotrutan finns, fasadritningen i zip, guiden 1 sida (Danderyd högst 2 sidor), forhandsvisning: ok, sista sidan visar handlingarna. Faller e2e_prod.py på ett fält som 273 tog bort (tilluftsintag, kontaktperson, telefon): redovisa ordagrant som AVVIKELSE med förslag, rätta inte.
Extra kontroller (filer i output/e2e_prod_276/extra/, dator 1280x900 + iPhone 390x844, öppna bilderna med Read och beskriv), genom webbgränssnittet:
1. Eldstad 0160: steg 2 med tomma fält → Nästa stannar med röda fält och märkesknapparna synliga (eld_tomma.png); rökrörsfältet dolt innan modell valts och för modell med uppgift; inget tilluftsfält; Entreprenör bara Företagsnamn (eld_steg2.png); detaljplanrutan bara vid utanpåliggande (eld_detaljplan.png).
2. Rivning 0162 MENJA :6: val av byggnad som rutor (komplementbyggnadens symbol mindre), 'Vald byggnad att riva' i klartext, kartan visar fastighetsgräns och byggnader på iPhone (rivning_byggnadsval.png); zip innehåller bara PDF (lista arcnames); situationsplanen ur zip (PDF → PNG) utan axlar, titel med Danderyd Menja 6, RIVES inom fastigheten (situationsplan_0162.png).
3. Eldstad 0160 zip: inga .png bland arcnames (lista). Tilluftsraden i etjanst-underlaget/guiden: visa texten ordagrant (avståndsbaserad eller utelämnad).
4. Startsidan: Eldstad-kortet visar flamman, Installationer oförändrad (startsida.png).
5. Montörsflödet stängt: GET / visar pilotrutans text; POST /api/mejl/forhandsvisa med samma giltiga body som i 158 BA och 162 BS ger 404.
Nyckelord: e2e_prod_276.

## TT — avslut
STATUS.md: '## ⏳ Session 276 ...' överst med resultatet per kommun och de extra kontrollerna, 'Senast uppdaterad: 2026-10-25 (session 276)', STATUS.md under 20000 byte, test_docs_storlek passerar. Commit 'docs: kontroll av produktion (session 276)' + push main. python3 scripts/kontrollera_integritet.py, python3 scripts/spegla_docs.py, bash scripts/server.sh status (stoppad). Sist: python3 scripts/granska.py --session 276 --bas <HEAD från TR>. Skriv därefter rapporten. VPS: ej kontrollerad.
