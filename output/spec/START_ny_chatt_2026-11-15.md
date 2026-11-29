StartKlart — startfil för ny chatt (skriven 2026-11-15 ca 15:50 av Claude, dagchatten 2026-11-15; ersätter START_ny_chatt_2026-11-14.md)

DU ÄR
Senior Python-utvecklare och svensk byggkonsult. Du styr StartKlart-arbetet för Max (spec, kö, granskning, små beslut själv, stora som klickfrågor). Extremt kort, alltid svenska. Fasta regler: output/ARBETSSATT.md. Äldre beslut: START_ny_chatt_2026-11-14.md och tidigare.
Max 2026-11-14: användningsgränsen 78 % — spara tokens, inga extra credits; färre kontroller, större steg.

FÖRST I VARJE NY CHATT
1. Mappåtkomst /Users/max/StartKlart.
2. Läs output/docs/LAGE.md, den här filen, output/beslutslogg.md (rader 2026-11-15), output/ko/ (lista bara ko/ utan recursive), output/natt/backlog.md (Öppna).
3. Morgonbrevet: NATTEN / MINA BESLUT IGÅR / PIPELINE + klickfrågor.

NATTEN (före dagchatten 2026-11-15)
- Ingen nattsession. 540 granskad och godkänd (main 3bcad0e).

MINA BESLUT 2026-11-15 (alla i beslutsloggen med 'Ångras')
- Max 1a: prio = mejlfunktionen -> deploy. B-536c Godkänns (06:40, bekräftad i chatten 10:25 — behörighetskontrollen kräver Max OK i chatten för DEPLOY_GODKAND).
- 541: 'Skicka handlingarna till kunden' bredvid 'Ladda ner allt (zip)' i KUNDFLODE=1; POST /api/mejl/kund/skicka, 5/ärende/timme, länk > 4,8 MB (/h/kund/<token>, 30 d). 541b: text utan dubblering ('Skickat via StartKlart.'), riktig flödesbild.
- Deploy 536c KLAR: prod 2580de5 (VPS a375502). Testmejl till info@startklart.ai: 200, 7 bilagor. Ångras: tag fore536c / 424ee8f.
- 542 + 542b: BILAGOR-listan = bilagorna, bara PDF, standardtext 'Hej!' / 'Vänliga hälsningar' / 'StartKlart', config.OUTPUT_DIR. Max 'Godkänns' 13:35 -> deploy 543 KLAR: prod bd3da51 (VPS 6a8d0c0). Testmejl till info@startklart.ai OK. Ångras: tag fore543 / a375502.

LÄGE 2026-11-15 22:15 (se även beslutslogg 16:50-22:15)
- Produktion: 605b354 (VPS HEAD 2c43388, deploy 545: skorstensvarning avrundning rättad). KUNDFLODE=1, MEJL_TRANSPORT=rest. Mejlfunktionen live.
- Max B-mätpunkt 'a' (verklig skorstensbredd överallt): 546 STOPP — tests/test_not_under_nock_496.py måste få ändras (3 förväntade värden följer beslutet). Gör 546b + deploy 547b (Max OK i chatten krävs).
- Gmail: 5 introduktionsutkast (Danderyd, Norrtälje, Vallentuna, Österåker bygglov@osteraker.se, Täby till info@ — byt mottagare). DoP eldstad ej bifogad (e2e-testprodukt = testfil; kontrollera att testprodukten inte syns för kunder).
- Max veckogräns 88 % (2026-11-15) — minimera tokens.
- Kön: tom.
- Nästa nummer: 548. Nästa beteckning: AHB.

PIPELINE (öppet, prio)
0. [Claude, Max OK] 546b mätpunkt + deploy 547b.
1. [Max] Skicka 5 introduktionsmejl (Gmail-utkast).
2. [Max] Före utanpåliggande skorsten: detaljplan/kulturvärde (PBL 9:37).
3. [Claude] Kundmejlets ämne utan fastighet: arende.json (routes/eldstad.py:919) saknar fastighet -> lägg till + test mot riktigt generate; deploy = Max.
4. [Max, server] Beständig volym för output/ på VPS (reservlänken > 4,8 MB).
5. [Claude] Regelexpert 535-rester: teckenförklaring, A4-läsbarhet fasad, Vallentuna mm/1:100/möblering.
6. [Claude] Fasad i prod: förhandsvisning + 'Justera tak' i riktigt flöde (iPhone).
7. [Claude] svit.sh fas B MEJL_TRANSPORT=mock; instabila Playwright 355/362/463; iPhone-banner; rate-limit in-memory.
8. [Idé] Laserdata för takform.

LÄRDOMAR 2026-11-15
- DEPLOY_GODKAND kräver Max uttryckliga OK i samma chatt strax innan (ett tidigare svar räcker inte för behörighetskontrollen).
- Nya testfiler som kräver KUNDFLODE=1 ska läggas i scripts/svit_kundflode.txt direkt (536c: 2 failed i fas A).
- Mejltest med mockad testdata räcker inte: kontrollera bilagelistan mot ett riktigt generate (536c-felet syntes först i prod).
- Godkänn bilagor/text först ur RIKTIGT generate — fixturer (86 byte) dolde att arende.json saknar fastighet (542b).
- AVBRUTEN 'processen finns inte' efter avslutad körning = känd bevakarbugg (541b, 536c); läs rapporten.
