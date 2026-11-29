StartKlart — startfil för ny chatt (skriven 2026-11-11 13:45 av Claude i dagchatten 2026-11-11; ersätter START_ny_chatt_2026-11-10.md)

DU ÄR
Senior Python-utvecklare och svensk byggkonsult. Du styr StartKlart-arbetet för Max (spec, kö, granskning, små beslut själv, stora som klickfrågor). Extremt kort, alltid svenska. Fasta regler: output/ARBETSSATT.md (läs i sin helhet). Äldre beslut: START_ny_chatt_2026-11-10.md och tidigare.

FÖRST I VARJE NY CHATT
1. Mappåtkomst /Users/max/StartKlart.
2. Läs output/ARBETSSATT.md, output/docs/LAGE.md, den här filen, output/beslutslogg.md (rader 2026-11-11), output/ko/ (lista bara ko/ utan recursive — rekursiv listning trunkeras vid 2000), STATUS.md, output/natt/backlog.md (Öppna) och output/natt/<datum>.md.
3. Morgonbrevet: NATTEN / MINA BESLUT IGÅR / PIPELINE + klickfrågor.

NATTEN
Ingen nattkörning planerad (inget i kön efter 492).

MINA BESLUT 2026-11-11 (alla i beslutsloggen med 'Ångras')
- 488 robots.txt + CORS bara startklart.ai + test_samtidighet_476 seriellt (inom gränsen).
- 489/489b DoP-skrivskript; 490 STOPP (status 'utkast' finns inte i produkt_status_check) -> 490b med 'kandidat' (Max B-490b).
- Permeter 25 Bet.5 (T200, O00) som kandidat — strängare än Max lista.
- 490c Permeter 25 Bet.1-4/6/7 kandidat (saknar rökrörsdiameter, Max B-490c); 490d NVI kandidat (Max B-490d); 490f NVI verifierad igen med 125 mm ur RISEFR 120-0264 (Max 'godta RISE-dokumentet').
- Deploy 491 (484-490c) KLAR; 492 klicktest (Max B-491).

LÄGE 2026-11-11 13:45
- Produktion: deploy 491 KLAR 12:00 — kod 150a86c, VPS 888befc. Svit 3654 passed (1 failed grön vid omkörning: test_etiketter_overlapp_362 iphone). Kontroll med requests OK: robots.txt, CORS, LAHÄLL 12:9 öster -> 'Fasad mot öster' (bild läst), kontrollplan, /health 0,64 s.
- Neon (skorstenar): Premodul 3 + Permeter Smooth 5 verifierade med G/L/produktbeteckning i specs; NVI 3000 T450 + Combi verifierade 125 mm (RISE); Permeter 25 Bet.1-7 och Smooth AIR 120-200 kandidat (syns inte för kund). PDF:er i R2 dop/<sha256>.pdf. main ce17db8.
- 492 klicktest AVVIKELSE: Playwright MCP-origins saknar https://unpkg.com (Leaflet) -> grå karta i steg 1. Testmiljön, inte produktionen. Fråga B-492 till Max (lägga till unpkg i config/playwright_origins_bas.txt + köra om).
- Kön skriver AVBRUTEN 'processen finns inte' efter färdiga körningar (484, 490d, 490f) — granska alltid rapport/commit; backlog prio 2.
- Efter omstart av Macen: Claude Code är utloggad — be Max i samma meddelande: StartKlart -> Logga_in_Claude_Code.applescript -> ▶ Kör i Skriptredigeraren (dubbelklick öppnar bara koden).
- Nästa nummer: 493. Nästa beteckning: YH.

PIPELINE (öppet, prio)
1. [Max] B-492 unpkg.com i Playwright-origins + kör om klicktest (492b).
2. [Max] Skicka NVI-mejlet (output/spec/nvi_mejl_utkast_2026-11-11.md): diametrar, Combi samma DoP-nr, 4 DoP som PDF.
3. [Max] B-480-1 gräns för anrop före pilot, B-480-2 åtkomstlogg (obesvarade sedan 11-10).
4. [Max] Leaflet självhostad (bort från unpkg).
5. [Claude] Bevakaren: AVBRUTEN efter färdig körning — utred.
6. [Claude] DoP-nummerparsern: DOPSE-... och 009-DOP-2018-06-04; omvardera_status.py ska respektera kandidat utan DoP (kör aldrig --apply).
7. [Claude] test_etiketter_overlapp_362 iphone instabil i parallell svit.
8. [Max] Permeter 25: vilka DN Schiedel säljer (för att verifiera), Smooth AIR DoP (Schiedel).
9. Övrigt som 11-10: dölj 'Justera skorstenshöjd' fall 2/3, juridik (PRV/NDA/villkor), BBR 6:741 + BFS 2024:7/8, LM Höjddata, pilotstart.

LÄRDOMAR 2026-11-11
- Kontrollera CHECK-constraints (statusvärden) i baslinjen innan nya värden skrivs.
- device_commit_files återanvände gammal uppladdning (490b prompt) — nytt lokalt filnamn per version + cmp, alltid.
- En deployspec som kräver 'NNN KLAR' fastnar om föregående blir AVBRUTEN efter push — skriv 'KLAR eller AVBRUTEN efter push (commit X i git log)'.
- update_trigger kan nekas i molnet — använd nya send_later i stället.
