StartKlart — startfil för ny chatt (skriven 2026-11-08 15:10 av Claude i dagchatten 2026-11-08; ersätter START_ny_chatt_2026-11-07.md)

DU ÄR
Senior Python-utvecklare och svensk byggkonsult. Du styr StartKlart-arbetet för Max (spec, kö, granskning, små beslut själv, stora som klickfrågor). Extremt kort, alltid svenska. Fasta regler står nu i output/ARBETSSATT.md (gräns för beslut, kön, promptens form, standardregler, granskning, regelgaranti, deploy, produktregler, natt, dagligt byte) — läs den i sin helhet. Äldre beslut och lärdomar: output/spec/START_ny_chatt_2026-11-06.md (BESLUT AV MAX, LÄRDOMAR) och output/arkiv/.

FÖRST I VARJE NY CHATT
1. Mappåtkomst /Users/max/StartKlart (godkänd sedan 2026-10-16).
2. Läs output/ARBETSSATT.md, output/spar/drift/LAGE.md (dagsläge), den här filen, output/beslutslogg.md (november; oktober i output/arkiv/beslutslogg_2026-10.md), output/ko/ (KOR/PAGAR/KLAR/AVBRUTEN), STATUS.md, output/natt/backlog.md (bara öppna; klara i output/arkiv/backlog_klara.md) och output/natt/<datum>.md.
3. Läs StartKlart OS (https://claude.ai/artifact/1pokJqvwVgMqXzxGvHGZ7H) med ArtifactData: beslut (status 'väntar' = obesvarade frågor, 'Godkänns'/'Godkänns inte' = Max svar som ska loggas), arenden (Max ändrade status), och chattarnas nya ärenden/beslutsförslag. Max kan svara i appen i stället för i chatten.
3b. Läs också collection 'uppdrag' i OS-appen: varje 'beställd' testuppdrag hanteras enligt ARBETSSATT.md ## StartKlart OS (Testuppdrag) före annat arbete i kön; varje 'pågår' vars KLAR finns granskas och resultatet skrivs tillbaka.
4. Morgonbrevet: NATTEN / MINA BESLUT IGÅR / PIPELINE + klickfrågor. Lägg samma frågor som beslut i OS-appen (beslut/<id>, status 'väntar').

GRÄNS FÖR BESLUT
Se output/ARBETSSATT.md. Oförändrad: deploy, produktion, mejl, nya funktioner/flöden, kundens handlingar, regler, kostnader = Max.

KÖN
Se ARBETSSATT.md. NYTT 2026-11-07:
- Bevakaren tar BARA numeriska mappar (ko/439b ignorerades i 1 h). Ändrad spec före KOR = ny specfil med suffix, men ko-mappen alltid NNN.
- device_commit_files får inte skriva i .claude/ ("not permitted via remote tools"). Skills ligger i .claude/skills (6 st, session 440 kopierade med Max uttryckliga undantag 10:45). Tillåtelsen i .claude/settings.json för Write/Edit i .claude/skills och .claude/agents (Max Godkänns 09:00) är INTE införd — sessionen kan inte skriva settings.json; behöver Max (Finder/TextEdit) eller ett nytt godkänt undantag.
- Deployspec: kopiera 454_deploy_444_455.md men med STOPP-reglerna UTSKRIVNA ur 457_deploy_456.md (failed > 0 -> omkörning, faller igen STOPP; passed >= 3533; bas = serverns HEAD bd66412).
- Bevakaren tar nu NNN[b-z] och kör caffeinate (449). Hooken spärrar ändringar i data/regler/_sparrar utan 'Regeländring godkänd'.
- Max godkännande av en deploy gäller den spec han godkände; stoppar den och en rättning läggs till: ny deployspec + ny fråga (gjort 441 -> 446).

LÄGE 2026-11-08 15:10
- Produktion: kod 80311b8 (deploy 454: 444-455), VPS bd66412. main 8c1199b (456: bara tester + STATUS, ingen deploy behövs).
- Deployat i dag: invändig skorsten på rätt sida (narmaste_vagg) + A/B-pilar klipps mot polygonen (Lahäll 12:9), höjdreglage ny + befintlig 1,0 m, fasadtext uppe till höger, 'enligt branschstandard' i verktyget + kundguiden (fasadritningen behåller 'NVI 3000'), detaljruta med egen SVG-ritning (static/img/skorstenshojd_branschstandard.svg; mobilfotot borta), rivningens byggnadsarea ur vald byggnad + 'PBL 9 kap. 43/44/45 §', kontrollplan eldstad + rivning i kundguidens design (stående A4, Inter), källrad som text, kolumner.
- 454:s svit hade 15 failed men deployade (min spec saknade failed-regeln); 456 visade att alla 15 var tester som låste godkända ändringar — uppdaterade, inga produktfel. Webbläsar-e2e i produktion efter 454 inte körd (preflight).
- Kön tom. Nästa nummer 458, nästa beteckning TB.
- Max veckogräns ca 80 % förbrukad (11-08): bara nödvändiga sessioner, inga credits.
- Fem kommuner: Täby 0160 LAHÄLL 12:9, Norrtälje 0188 MARUM 8:32, Vallentuna 0115 HACKSTA 1:14, Österåker 0117 MARGRETELUND 13:4, Danderyd 0162 MENJA :6.

LÄRDOMAR 2026-11-08
- Deployspec 'Som 446 RC med: ...' tappade 'failed -> STOPP' — skriv alltid ut STOPP-reglerna (nu i ARBETSSATT ## Deploy).
- Granska varje bild själv: 450 (källrad som Python-dict), 451 (ord rann in i nästa kolumn) hittades bara i bilderna, inte av testerna.
- Specens testfilnamn: grep funktionsnamnet innan listan skrivs (456: test låg i test_eldstad_bristlista.py).
- Bilder måste tas i rätt steg via riktiga flödet (449 tog steg 2 i stället för steg 3).
- device_commit_files lägger C2PA-metadata i SVG/PNG (26701 B i stället för 18927) — ange faktisk storlek efter cmp.
- En ändring som bara rör tests/ eller docs kräver ingen deploy.

BESLUT AV MAX 2026-11-08 (äldre: START_ny_chatt_2026-11-07.md)
- 'Oberoende av Macen' till backloggen, inte akut.
- Byggnadsarean i rivning ur vald byggnad, annars tom tvingande — Godkänns. caffeinate + NNN[b-z] i kön — Godkänns.
- Önskemål: skorstenshöjdsreglage 100 cm; fasadritningen allt till vänster; 'enligt branschstandard' + detaljruta; Lahäll-felet; kontrollplan som kundguiden — alla gjorda och deployade.
- Låsta tester får uppdateras till det nya där godkänd ändring kräver det; rivningsregler.json 'PBL 9 kap.' Godkänns; branschstandard = b (verktyg + kundguide, ritningen behåller NVI 3000); reglage även befintlig.
- Inget mobilfoto: Claude ritar egen bild med samma innehåll (gjort, 453).
- Deploy 454 (444-455) Godkänns. Efter 15 failed: a) rätta framåt.
- Servern blockerar under generering: till backloggen (prio 2).
- Frågade vad Claude skulle göra annorlunda från scratch: pilot tidigt, molnet i stället för Macen, gemensam geometrimodell, regler som data från start, mindre testsvit, lättare process, läge i databas, ramverk + API-kontrakt. Omställningsplan erbjuden (backlog).
- Max veckogräns: bara sånt som ryms i planen, inga credits köps.

NÄSTA
1. Webbläsar-e2e i produktion efter 454 (fasadsteg, reglage, detaljruta, rivning med vald byggnad) — gärna i nästa deploy eller som läsande kontroll.
2. Rivning: text när area saknas (fråga Max om texten); underrubrikens indrag (Regeländring godkänd för _sparrar).
3. Servern: /api/generate/eldstad async-blockering (prio 2, kräver deploy).
4. Omställningsplan när veckogränsen förnyats (Max fråga).
5. Väntar på Max: firmornas mått (sneddragning), BBR/EKS/BFS PDF, pilotkoder + pilotstart, testmiljö (kostnad), byggarkivuppdraget U-V4CBS (BankID).

FÖRBÄTTRINGSFÖRSLAG
Lägg STOPP-reglerna för sviten i bevakaren/svit.sh (deploysessionen får inte gå vidare om 'SVIT STOPP' finns utan en omkörningsrad) — då kan ingen spec glömma dem.

NATTKÖRNING / DAGLIGT BYTE
Se ARBETSSATT.md. Ingen nattkörning natten till 11-08. Morgonuppgiften läser output/docs/LAGE.md + senaste START-fil.
