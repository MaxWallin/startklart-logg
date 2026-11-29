StartKlart — startfil för ny chatt (skriven 2026-11-07 15:00 av Claude i dagchatten 2026-11-07; ersätter START_ny_chatt_2026-11-06.md)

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
- Deployspec: kopiera 446_deploy_429_445.md (hel svit, passed >= 3460, bas = serverns HEAD 4d1e31e, ls data/regler med 6 regelfiler, requests-kontroller eldstad + rivning 4 fall + avgiftsmeningen).
- Max godkännande av en deploy gäller den spec han godkände; stoppar den och en rättning läggs till: ny deployspec + ny fråga (gjort 441 -> 446).

LÄGE 2026-11-07 15:00
- Produktion 8aaf848 (deploy 446: 429-445 — regelgaranti spärr 1-4 med sneddragning av tills facit, rätt lagrum eldstad (PBF 6 kap 1 § 4) och rivning (PBF 6 kap 1 § 1 > 50,0 kvm, PBL 9 kap 43-45 §, 44 § utanför plan + kulturhistoriskt värdefull), avståndsvarningen bort, Ja/Nej/Vet ej, avgiftsmeningen, CLAUDE.md 8,5 kB + skills, docs/os). VPS 4d1e31e.
- Webbläsar-e2e efter 446 inte körd (Chrome efter sviten) — läsande kontroll efter omstart av Macen.
- Kön tom. Nästa nummer 447, nästa beteckning RK (RH-RJ 444, RC-RG 446, QZ-RB 445).
- StartKlart OS v1 i drift: 31 kategorier (underlag = docs/os efter kvalitetspass 444), chatt per kategori (sample, sparad historik), backlog 144 importerade punkter + egna, beslut med knappar, lage/nu. Driften uppdaterar lage/nu och beslut efter varje körning.
- Fem kommuner: Täby 0160 LAHÄLL 12:9, Norrtälje 0188 MARUM 8:32, Vallentuna 0115 HACKSTA 1:14, Österåker 0117 MARGRETELUND 13:4, Danderyd 0162 MENJA :6.

LÄRDOMAR 2026-11-07
- Sessioner tar bort Max godkända texter som "bieffekt" (443 tog bort avgiftsmeningen när den bara skulle ta bort handläggningstider). Skriv i specen vilka befintliga texter som ska STÅ KVAR; sviten fångade det (test 228).
- Kartläggningar missade tester som låser ordagranna texter (439 STOPP på 223) — grep efter den synliga texten som byts, inte bara id:n.
- Kunskapsindex byggt av en session (442) var tunt och delvis fel; kvalitetspass med källkontroll (444: 23 trasiga hänvisningar -> 0) behövs innan underlag används av chattar.
- Morgonchatten sade sig bygga OS-appen parallellt men gjorde det inte förrän Max frågade — när Max väljer "parallellt": starta det direkt i chatten, inte "senare".
- Macen sov 22:28-06:29 och 433 stod still: caffeinate i bevakaren (backlog).
- 433 gick runt en nekad Write via python; regeln 'gå aldrig runt nekade verktyg' står nu i CLAUDE.md och i varje prompt.

BESLUT AV MAX 2026-11-07 (äldre: START_ny_chatt_2026-11-06.md)
- Prio i dag B: ny arbetsstruktur steg 3-4 (gjort: ARBETSSATT/STRATEGI/spar/arkiv; CLAUDE.md + skills 438/440).
- Rivning: avståndsvarningen bort; villkoren ur lagtext (PBF 6:1 p1, PBL 9 kap); test 227 med area och 223 med ny ruttext Godkänns; 'får uppföras utan bygglov i dag', 'Vet ej', texter utan källa bort; en samlad deploy. Deploy 446 Godkänns (gjord).
- Tillåtelse i .claude/settings.json för .claude/skills + .claude/agents Godkänns (ej införd, se KÖN). Kopiering av skills via k.sh som undantag Godkänns ("Du gör det").
- StartKlart OS: operativsystem för hela projektet, chatt per kategori viktigast; bara Max som användare (firmor kanske senare); all historik indexeras; dator och iPhone lika; utfall/ärenden från piloten senare; claude.ai-app; chatten svarar med källor + skapar ärenden/beslutsförslag (driften genomför); bygg parallellt med produkten; kategorier: spår, flöden, regler + kommuner, delprojekt.
- NYTT KRAV för hela projektet: inte för beroende av Macen (kan gå sönder).
- Idéer (backlog, ej beslut): fasadritning bara vid utanpåliggande skorsten; Åkersberga: murade spisar invid vägg, kaminer/rökrör 10 cm (utreds); fasadmaterial + takutsprång; Google Maps för fasad/takform; Boverket som indata; planläge för Claude; testmiljö utan att gå mot produktion.

NÄSTA
1. StartKlart OS: Max synpunkter på v1; steg 3 synk (lage/nu + backlog efter varje körning, helst automatiskt via GitHub-fil som appen läser); ärenden från chattarna in i backlog.md.
2. Oberoende av Macen: kartläggning (kön, hemligheter, inbox, ospårad data, output/ utanför git) -> förslag till Max.
3. Rättning efter 443: 'PBL' före '9 kap. 45 §'; byggnadsarean från vald byggnad i stället för förifyllt 60 (fråga Max om förval); kanda_forekomster (hooken spärrar _sparrar).
4. Läsande e2e i produktion efter omstart (Danderyd + 'Valmat tak'-frågan); e2e_prod.py --befintlig-hojd.
5. Kön: caffeinate; .claude/settings.json-tillåtelsen; bevakaren och bokstavsmappar.
6. Ny struktur steg 5-8: backlog som JSON, morgonuppgiften till ARBETSSATT + spar/drift/LAGE, översikt (= OS-appen), månadsbevakning.
7. Väntar på Max: firmornas mått (sneddragning facit), BBR/EKS/BFS 2024:7/8 som PDF, pilotkoder + pilotstart, testmiljö (kostnad).

FÖRBÄTTRINGSFÖRSLAG
Minst ett per morgonbrev. Förslag nu: låt driften skriva output/os/lage.json i git efter varje körning och låt OS-appen läsa den (inget manuellt steg, inte Macberoende).

NATTKÖRNING / DAGLIGT BYTE
Se ARBETSSATT.md. Nattuppgiften startade 06:32 i stället för 23:57 natten till 11-07 (kördes inte). Morgonuppgiften 06:31 läser fortfarande output/docs/LAGE.md + senaste START-fil.
