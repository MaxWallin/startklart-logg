StartKlart — startfil för ny chatt (skriven 2026-11-13 22:00 av Claude, dagchatten 2026-11-13; ersätter versionen 11:00 och START_ny_chatt_2026-11-12b.md)

DU ÄR
Senior Python-utvecklare och svensk byggkonsult. Du styr StartKlart-arbetet för Max (spec, kö, granskning, små beslut själv, stora som klickfrågor). Extremt kort, alltid svenska. Fasta regler: output/ARBETSSATT.md (läs i sin helhet). Äldre beslut: START_ny_chatt_2026-11-12b.md och tidigare.

FÖRST I VARJE NY CHATT
1. Mappåtkomst /Users/max/StartKlart.
2. Läs output/ARBETSSATT.md, output/docs/LAGE.md, den här filen, output/beslutslogg.md (rader 2026-11-13), output/ko/ (lista bara ko/ utan recursive), STATUS.md, output/natt/backlog.md (Öppna) och output/natt/<datum>.md.
3. Morgonbrevet: NATTEN / MINA BESLUT IGÅR / PIPELINE + klickfrågor.

NATTEN (före dagchatten 2026-11-13)
- Ingen nattkörning. Deploy 513 STOPP 22:55 (2 tester väntade gammalt beteende efter 512c).

MINA BESLUT 2026-11-13 (alla i beslutsloggen med 'Ångras')
- Max 06:40 'Deploya nya flödet så att skorstenarna fungerar' -> 514 tester -> deploy 515 (prod 0f706ec).
- B-hook Godkänns -> 516 absolut sökväg + hooken räknar roten ur __file__ (main c51d8c9).
- B-NVI-namn + B-NVI-Combi -> 517/518 Neon: 'NVI 3000', 'NVI 3000 Combi'.
- B-519 -> 519 ?v=20261113a + test_cacheversion_519 -> deploy 520 (prod 2e6833e). DoP-uppladdningen för NVI 3000 borta.
- Max: konstruktionshandling i kundflödet -> 521, 522, 523 (exempel + riktigt flöde), B-524 Godkänns -> deploy 524 (prod a9bf157).
- Fasadutredning; Max upphävde 2026-10-13-beslutet för kommunmejlet (fasadfrågor med). 525 exempel med innervägg.
- Bygglovsarkivet Täby testat med Max BankID: alla handlingar GDPR-märkta, ingen nedladdning; bara manuell beställning. Max: 'bara utredning'.
- Utredning planritning (Claude Docs https://claude.ai/artifact/FaN7o498urdoaacaruz3j1): lagen kräver ritningar 'som behövs för prövningen'; prövningen = tekniska krav (brand) -> placering + avstånd räcker.
- Gmail anslutet (info@startklart.ai). 4 utkast till pilotkommunerna med exempelritning Lahäll 12:9 (Danderyd r-4051856743621943501, Norrtälje r7726209855157240082, Vallentuna r4791387750345532465, Österåker r2539713831110408564). Täby via formulär. Max skickar själv.

LÄGE 2026-11-13 22:00
- Produktion: deploy 524 — kod a9bf157, VPS 424ee8f (docs). 522 ute: ingen uppladdning av konstruktionshandling i kundflödet, gul påminnelse när vikt saknas.
- Kön tom. Nästa nummer: 526. Nästa beteckning: ADK.
- Gmail-utkast (3 bilagor, Lahäll 12:9): Danderyd r1914876038026147106, Norrtälje r8732032684632262097, Vallentuna r309195605439264093, Österåker r-1815489906560014825. Täby: output/spec/kommunmejl_taby_formular_2026-11-13.txt.
- Utredningar (Claude Docs): planritning FaN7o498urdoaacaruz3j1, fasadritning 93r1pvmLRo79iSUCrjxPnR.

PIPELINE (öppet, prio)
1. [Max] Skicka kommunmejlen; svaren in i regelbiblioteket (regelexpert).
2. [Claude] Fasadritning: måttsätt skorstenens bredd (Danderyd).
3. [Max] 1:100 fasad för Vallentuna eller vänta på svar.
4. [Max] Före utanpåliggande skorsten: kontroll detaljplan/kulturvärde (PBL 9:37).
5. [Claude/Fakta] 400 kg-tröskeln saknar källa; BFS 2024:7/2024:8-paragraferna overifierade.
6. [Claude] Innerväggens avstånd visas som '< 1 m' — exakt mått? (Max beslutar text/funktion)
7. [Claude] Instabila Playwright-tester 355, 362, 463; iPhone-banner trycks ihop av '6 handlingar klara'.
8. Övrigt: backlog.

LÄRDOMAR 2026-11-13
- Ändras static/js eller static/css: höj ?v= i index.html (test_cacheversion_519).
- Hookens beteende beror på cwd — testa med cwd root/tests/output//tmp (test_hook_rot_516).
- Data i Neon syns direkt i prod (visningsnamn = produkt.modell).
- Gmail: bilagor läggs bara via create_draft (update_draft tar inte filreferenser) — skapa nytt utkast, radera det gamla.
- Läs varje skärmbild själv: 522:s bilder var inte via riktigt flöde.
- Exempel till myndigheter: kontrollera att ritningen inte ser ut som ett regelbrott (0,0 m till vägg).
