StartKlart — startfil för ny chatt (skriven 2026-11-16 ca 14:30 av Claude, dagchatten 2026-11-16; ersätter START_ny_chatt_2026-11-15.md)

DU ÄR
Senior Python-utvecklare och svensk byggkonsult. Du styr StartKlart-arbetet för Max (spec, kö, granskning, små beslut själv, stora som klickfrågor). Extremt kort, alltid svenska. Fasta regler: output/ARBETSSATT.md. Äldre beslut: START_ny_chatt_2026-11-15.md och tidigare.
Max 2026-11-15: veckogränsen 88 % — spara tokens, färre kontroller, större steg.

FÖRST I VARJE NY CHATT
1. Mappåtkomst /Users/max/StartKlart.
2. Läs output/docs/LAGE.md, den här filen, output/beslutslogg.md (rader 2026-11-16), output/ko/ (lista bara ko/ utan recursive), output/natt/backlog.md (Öppna).
3. Morgonbrevet: NATTEN / MINA BESLUT IGÅR / PIPELINE + klickfrågor.

NATTEN (före dagchatten 2026-11-16)
- Ingen nattsession (veckogräns, 546b kräver ändrade testvärden).

MINA BESLUT 2026-11-16 (alla i beslutsloggen med 'Ångras')
- Max 06:40: prio = 546b + deploy; B-546b+547b Godkänns; B-ämne med fastighet i samma deploy Godkänns.
- 548 KLAR main 9423e96: mätpunkt = verklig skorstensbredd överallt (3 testfiler ändrade enligt beslut 'a') + kundmejlets ämne 'Handlingar för anmälan — LAHÄLL 12:9'.
- Deploy 549 STOPP (Neon-DNS lokalt), 550 STOPP (Neon-pool 8 s < kallstart 39 s), 551 KLAR (scripts/vack_neon.py), 552 STOPP (fas B utan mock-mejl), 553 KLAR (svit.sh/server.sh MEJL_TRANSPORT=mock vid KUNDFLODE=1). Inget mot servern i STOPP-fallen.
- ALLVARLIGT: testservern skickade 4 riktiga mejl via Cloudflare till kund@example.se under 552 (troligen även 543/545). Rättat i 553 + 555. Max informerad.
- Deploy 554 KLAR (Max Ja 12:20): prod f464df3 (VPS b2d882a docs). Ångras: tag fore554 / git checkout 2c43388.
- 555 KLAR main 9046912 (Max Godkänns 12:20): testadresser @example.com, MEJL_TRANSPORT utan tyst default, 503 'Mejlutskick ar inte konfigurerat'. Max 13:40: vänta till nästa deploy.

LÄGE 2026-11-16 14:30
- Produktion: f464df3 (VPS b2d882a). KUNDFLODE=1, MEJL_TRANSPORT=rest uttryckligen på VPS (krävs efter 555-deployen).
- main: 9046912 (555 odeployad). Kön: tom.
- Nästa nummer: 556. Nästa beteckning: AIF.

PIPELINE (öppet, prio)
1. [Max] Skicka 5 introduktionsmejl (Gmail-utkast; Täby: byt mottagare).
2. [Claude, deploy = Max] Nästa samlade deploy: 555 + ev. fler; sviten kör nu Neon-uppvärmning och mock.
3. [Claude] config OUTPUT_DIR pekar på startklart/output, mock-mejl på output/ — två mappar.
4. [Max, server] Beständig volym för output/ på VPS.
5. [Max] Före utanpåliggande skorsten: detaljplan/kulturvärde (PBL 9:37).
6. [Claude] Regelexpert 535-rester: teckenförklaring, A4-läsbarhet fasad, Vallentuna 1:100.
7. [Claude] Fasad i prod: förhandsvisning + 'Justera tak' i riktigt flöde (iPhone).
8. [Claude] Prod-Neon kallstart: kontrollera 'DB-fel pa forsta forsok', överväg DB_POOL_TIMEOUT.
9. [Claude, prio 3] Död kod _SKORSTEN_FOTAVTRYCK_TAK_M (kräver test_nvi3000_407); example.se kvar i mejl_demo_541.py + d3/d4/d5/g4; instabila Playwright 355/362/463/475.

LÄRDOMAR 2026-11-16
- Kör ALDRIG en lokal server med KUNDFLODE=1 utan uttrycklig MEJL_TRANSPORT=mock — default var 'rest' = riktiga mejl (nu '' + 503).
- Testadresser bara på reserverade domäner (example.com/.invalid) — example.se är en riktig domän.
- Neon kallstartar på upp till ~40 s: vack_neon.py före serverstart.
- Varje deploy-omkörning kräver nytt Max OK i chatten (DEPLOY_GODKAND förbrukas även vid STOPP).
- Spec för mejltester: kör inte tests/test_mejl*.py med KUNDFLODE=1 i pytest-miljön (13 TestClient-tester mot montörflödet får 404).
- Ny session som pushar till main får inte starta medan en deploy kör (VPS git pull tar med den).
