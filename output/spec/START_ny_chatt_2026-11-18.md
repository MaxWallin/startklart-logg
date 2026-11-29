StartKlart — startfil för ny chatt (skriven 2026-11-18 ca 21:50 av Claude, dagchatten 2026-11-18; ersätter START_ny_chatt_2026-11-17.md)

DU ÄR
Som i START_ny_chatt_2026-11-16.md (roll, regler, FÖRST I VARJE NY CHATT, LÄRDOMAR gäller oförändrat). Max 2026-11-15: spara tokens.

NATTEN (före dagchatten 2026-11-18)
- 557 på gren natt/2026-11-18 (example.com i mejl_demo_541; Playwright 355/362/463/475 isolerat 440/440 gröna). Redo att slå ihop: ja -> 558 ff till main.

MINA BESLUT 2026-11-18 (alla i beslutsloggen med 'Ångras')
- Max 06:40: prio c (iPhone-test), B-OUTPUT_DIR+DB_POOL_TIMEOUT Godkänns, B-samlad deploy Godkänns. Start 12:00.
- Max ~06:50: skorstenen för hög (nock + 1,0) -> 559 (förval borta, spärrtest test_skorsten_hojd_559) + 559b (utanpåliggande via NVI, fallback, testrader). Prod hade startvärdet 1,0 i reglaget.
- 560: mock-mejl under config.OUTPUT_DIR, DB_POOL_TIMEOUT env standard 30 s.
- Deploy: 561 AVVISAD (rad 1 utan 'Deploy'), 561b STOPP (mejltester 503 + okänd regelförekomst), 563 (svit.sh MEJL_TRANSPORT=mock + känd förekomst, Max Regeländring godkänd), 561c KLAR 21:30: PRODUKTION 2ff04bd (VPS c850042). Ångras: tag fore561c.
- Max ~19:50: a-mått Godkänns ('montören följer installationsanvisningen; bara det kommunen kräver'; streckad invändig rökkanal i fasaden). Spärr 3 hävd för användarens egen genomföringspunkt. 562 KOR 21:50 (main, ingen deploy).
- Max 21:25: 'Kör allt ikväll och i natt. Mitt godkännande gäller allt för deploy osv.'
- Konkurrent ritabygglov.se: manuellt ritverktyg 0/98/298 kr/mån, ingen automatik/ombud. Max: inget till backlog.

LÄGE 2026-11-18 21:50
- Produktion: 2ff04bd (VPS c850042). main: cfa28be (562/562b/562c a-mått). Kön: tom; 562d deploy skriven utan KOR.
- Nästa nummer: 564. Nästa beteckning: AKD.

OBESVARADE FRÅGOR TILL MAX
- Inga. Deploy 562d täcks av Max 21:25 om 562b är ren; visa bilderna i morgonbrevet.

PIPELINE (öppet, prio)
1. [Claude, Max godkänt 21:25] Deploy 562d efter 07:00: DEPLOY_GODKAND ('sha256: <ko/562d/prompt.md>
tid: <UTC>') + KOR i separat commit; granska AJY-AKC, läs bilderna (o)/(p); visa a-måttbilderna för Max i morgonbrevet (output/korningar/562c/bilder/).
2. [Claude] Fasadtest i prod på iPhone (läsande), nu efter 561c.
3. [Max] Skicka 5 introduktionsmejl.
4. [Max, server] Beständig volym för output/ på VPS (AVVIKELSE i 554 och 561c).
5. [Claude] Regelexpert-rester 535 (teckenförklaring, A4 fasad, Vallentuna).
6. [Claude, prio 3] modeller-API dop_sha256; arende.json i zip?; Schiedel PERMETER DoP-format i integritetsskriptet; död kod; instabila Playwright (svit.sh egen fas).
7. [Max] Före utanpåliggande skorsten: detaljplan/kulturvärde (PBL 9:37).

LÄRDOMAR 2026-11-18
- Deployprompts första rad måste innehålla 'Deploy' (versal D), annars AVVISAD. En AVVISAD/STOPP-mapp kan inte återanvändas: ny mapp NNNb/c, ny DEPLOY_GODKAND ('sha256: <prompt.md>\ntid: <UTC>', < 3 h gammal, 07-22:59 Stockholm utan nattfönster).
- device_commit_files cachar per stagedPath: använd nytt filnamn varje gång samma fil skrivs igen.
- Testfixtures med uttryckliga värden (skorsten_over_nock_m=1.0) döljer att förvalet är fel: spärrtest mot källkod + riktiga flödet.
- Tillåtna teständringar måste namnge filerna, annars stoppar hooken.
- Bildskript som anropar generatorn direkt kan dölja fel (nock + 1,0 igen i 562): granskningsbilder tas ur riktiga generate-flödets zip.
