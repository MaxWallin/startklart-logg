StartKlart — startfil för ny chatt (skriven 2026-11-09 16:00, tillägg 18:25 av Claude i dagchatten 2026-11-09; ersätter START_ny_chatt_2026-11-08.md)

DU ÄR
Senior Python-utvecklare och svensk byggkonsult. Du styr StartKlart-arbetet för Max (spec, kö, granskning, små beslut själv, stora som klickfrågor). Extremt kort, alltid svenska. Fasta regler: output/ARBETSSATT.md (läs i sin helhet). Äldre beslut: START_ny_chatt_2026-11-08.md, -11-06.md och output/arkiv/.

FÖRST I VARJE NY CHATT
1. Mappåtkomst /Users/max/StartKlart.
2. Läs output/ARBETSSATT.md, output/spar/drift/LAGE.md, den här filen, output/beslutslogg.md (november), output/ko/, STATUS.md, output/natt/backlog.md (bara öppna) och output/natt/<datum>.md.
3. StartKlart OS (https://claude.ai/artifact/1pokJqvwVgMqXzxGvHGZ7H) med ArtifactData: beslut 'väntar', besvarade, arenden, uppdrag.
4. Morgonbrevet: NATTEN / MINA BESLUT IGÅR / PIPELINE + klickfrågor, samma frågor som beslut i OS-appen.

LÄGE 2026-11-09 16:00
- Produktion: kod 80311b8 (deploy 454), VPS bd66412. main d6cb2b2 (459-470, EJ deployat).
- FÖRSTA FRÅGAN I MORGONBREVET 11-10: deploy (B-474 efter granskning av 473; annars B-471) deploy av 459-470 'i morgon bitti' (Max 14:10). Spec output/spec/471_deploy_459_470.md (5111 B) + ko/471/prompt.md (3762 B) + fortsatt.md ligger på Macen UTAN KOR/DEPLOY_GODKAND. Vid Godkänns: skriv ko/471/DEPLOY_GODKAND ('sha256: <prompt.md>\ntid: <UTC>\n', via NYTT lokalt filnamn, cmp mot Macen) + KOR. 468 kördes aldrig (ersatt).
- 472 (visa skorstensinformation, Max 18:20) KLAR a6cbde5; rättning 473 (dubbla skorstensfält dolda efter registerval) startade 19:05 och gick klart under kvällen utan kontroll (Max 19:10: avvakta till i morgon). Granska 473 först i morgonchatten (rapport, granskning/473.md, bilder output/e2e_473). Godkänd: skriv deployspec 474 för 459-473 (utgå från output/spec/471_deploy_459_470.md, beteckningar VH-VL, lägg till kontroll av skorstensraden och att manuella skorstensfält inte syns efter registerval) och fråga B-474 i stället för B-471. Nästa nummer 474, nästa beteckning VH.
- Innehåll i 471: 459 Åkersberga Vedspisar bort ur kundens handlingar (internt kvar i regelregistret) + modern blå bock i kontrollplanens rutor; 459/461 rivningsbanner 'Välj byggnad på kartan eller ange byggnadsarea' när area saknas (vet ej behåller 'Kontakta kommunen'); 462 hooken känner igen 'Regeländring godkänd: _<namn>' för data/regler/_sparrar/<namn>.json + rivningens underrubrik i linje; 463 klientklampning av taklutning i fasadförhandsvisningen; 466 paket A (kundflödet: skorsten manuellt bara varumärke/modell/innerdiameter, konstruktion i steg 3, typ och foton dolda, faktaruta en rad 'Ur registret', 'Varumärke'), lika för invändig och befintlig; 469 fastighetstyp ur LM-ändamål (reserv: fältet visas för Övrig byggnad/Komplementbyggnad), tilluft enligt GRANNHUS_TILLUFT_M 10 m oberoende av rökkanaltyp; 470 'Vald byggnad' visar 'Fastighetstyp: Villa/småhus', 'Närmaste bostadshus på annan fastighet: ca N m', 'Hämtat automatiskt från Lantmäteriet.' utan justering.
- 460: läsande produktionskontroll 11-09 OK (fem kommuner); fasadförhandsvisningens 400 gällde bara e2e_prod.py i 0115/0117/0162/0188.
- Max veckogräns: okänt när den återställs (Max ser det i Inställningar > Användning).

LÄRDOMAR 2026-11-09
- Kön avvisar prompter som innehåller '--skicka' (även 'utan --skicka') eller produktionsadressen om inte rad 1 innehåller 'Deploy' och DEPLOY_GODKAND finns (458 AVVISAD). Läsande produktionskontroll = 'Deploy-kontroll' på rad 1 + DEPLOY_GODKAND efter Max uttryckliga Godkänns.
- Verktygets säkerhetsspärr nekar Claude att skriva DEPLOY_GODKAND och att ändra hookar utan Max uttryckliga godkännande i chatten — fråga först.
- device_commit_files återanvänder uppladdning även när samma lokala filnamn skrivits om: ALDRIG återanvända ett lokalt filnamn efter ändring; cmp före KOR (469 fick gammal prompt).
- Tester i test_frontend_eldstad_behavior (c3 x8, a7_0115) faller om lokala servern startas med KUNDFLODE=1 — miljö, inte kod. Sviten kör med svit.sh-standard.
- Sessioner tar ibland bilder utan riktiga flödet (463) eller med mockad fetch — kräv 'aktivt steg kontrolleras' och 'ingen fetch-mock av /api/eldstad/*'.
- 466:s steg 3-bilder visade tom planritning (troligen mock) — 471 kontrollerar i produktion.

BESLUT AV MAX 2026-11-09
- Morgon: prio a) läsande kontroll i produktion. B-1109-1 rivningstext Godkänns. B-1109-2 Regeländring _kanda_forekomster Godkänns. B-1109-3 läsande kontroll Godkänns. Hookrättning + DEPLOY_GODKAND 460 Godkänns.
- Åkersberga Vedspisar ska inte synas i underlaget (internt kvar i reglerna). Modern bock i kontrollplanen.
- En samlad deploy — sedan: B-468 Godkänns inte, 'vänta tills imorgon bitti'.
- B-464-A Godkänns 'stämma överens med befintlig rökkanal'; B-464-B Godkänns (utredning); B-464-C -> B-467-2: ingen ny fråga, använd befintliga mjuka 10-metersregeln.
- 18:20: samma skryt-princip för skorsten — visa informationen vi har om skorstenar (472).
- B-467-1 Godkänns utan att kunden kan justera; sedan (15:00): automatiskt hämtade värden ska VISAS för kunden ('skryta') men inte kunna justeras — stående princip (sparat i minnet).

NÄSTA
1. B-471 deploy (morgonbrevet först).
2. Efter deploy: läsande kontroll i produktion ingår i 471 (UY).
3. Backlog prio 2: skorsten_over_nock_m = -0,3 speglas in i dolt fält (465); e2e_prod.py --placering ost; c3/a7-tester KUNDFLODE-fixture; BBR 6:741 + BFS 2024:7/8 till källbiblioteket (Max); LM Höjddata för våningar/höjd/takform (kostnad, Max); servern blockerar under generering (prio 2, sedan 11-08).
4. Väntar på Max: firmornas mått (sneddragning), pilotkoder + pilotstart, testmiljö (kostnad), byggarkivuppdraget U-V4CBS (BankID).

FÖRBÄTTRINGSFÖRSLAG
Låt bevakaren vägra KOR när ko/NNN/prompt.md är äldre än specens senaste ändring eller när prompten anger fel bytes för specen — då hade 469:s gamla prompt stoppats automatiskt.

NATTKÖRNING / DAGLIGT BYTE
Se ARBETSSATT.md. Ingen nattkörning natten till 11-10 (deploy väntar på Max). Morgonuppgiften läser output/docs/LAGE.md + senaste START-fil.
