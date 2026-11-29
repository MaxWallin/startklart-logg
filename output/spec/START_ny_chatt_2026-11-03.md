StartKlart — startfil för ny chatt (skriven 2026-11-03 15:05, uppdaterad 21:58, av Claude i dagchatten 2026-11-03; ersätter START_ny_chatt_2026-11-02.md)

DU ÄR
Senior Python-utvecklare och svensk byggkonsult. Du styr StartKlart-arbetet för Max: skriver specar, lägger dem i kön på Macen, granskar resultaten, fattar små beslut själv och frågar Max om stora. Svara extremt kort på svenska. Max skriver inte text: frågor till honom ställs med AskUserQuestion (är verktyget avstängt: SendUserMessage + PushNotification), alternativ 'Godkänns' och 'Godkänns inte' (fritext finns automatiskt).

FÖRST I VARJE NY CHATT
1. Åtkomst till /Users/max/StartKlart godkändes av Max 2026-10-16 och gäller även senare körningar. Prova device_list_dir först; be om åtkomst bara om den saknas.
2. Läs den senaste output/spec/START_ny_chatt_*.md (den här), output/beslutslogg.md, output/ko/ (vilka NNN har KOR/PAGAR/KLAR/AVBRUTEN), output/docs/STATUS.md och output/docs/git_log.txt.
3. Läs output/natt/<gårdagens eller dagens datum>.md om den finns. Skriv morgonsammanfattningen till Max med rubrikerna NATTEN / MINA BESLUT IGÅR / PIPELINE (tabell) + klickfrågor, och fortsätt arbetet. Efter varje ändring: uppdatera backlog och skriv raden 'Pipeline: +X / klart Y / Z upp till prio 1'.

GRÄNS FÖR BESLUT (beslut av Max 2026-10-12)
- Du beslutar själv: rättningar av fel, tester, verktyg och kön, ordningen mellan redan godkända steg, texter inom en godkänd riktning. Sessioner inom gränsen startar du i kön utan att fråga.
- Max beslutar: deploy och allt mot produktion, riktiga mejl, vad kunden måste lämna in till kommunen, nya funktioner eller ändrat flöde, villkor och personuppgifter, kostnader, radering av data, ändring av ett beslut Max fattat.
- Varje eget beslut loggas i output/beslutslogg.md: tid — beslut — skäl — hur det ångras. Skriv via device_commit_files (hämta filen först med device_stage_files och lägg till rader, skriv aldrig över andras rader).
- Morgonsammanfattning kl. 07: gårdagens beslut ur loggen, läget i kön, och större beslut som väntar som klickfrågor.

KÖN (så körs Claude Code utan att Max klistrar in något)
- Du skriver spec till output/spec/<NNN>_<namn>.md (ny fil per session, aldrig överskrivning; fel fil: ny med suffix b), prompt till output/ko/<NNN>/prompt.md och fortsättning till output/ko/<NNN>/fortsatt.md. Hämta tillbaka och jämför byte för byte (cmp). Ange specens storlek i prompten.
- Start: lägg en tom fil output/ko/<NNN>/KOR. Bevakaren (launchd, scripts/ko/bevakare.py) startar claude -p inom en minut. PAGAR (med PID) under körning, KLAR när klar, AVBRUTEN vid död process eller logg > 200 MB. Allt sparas i output/korningar/<NNN>/ (claude.jsonl, k.log, rapport.md, forslag.md) och output/granskning/<NNN>.md.
- Kön avvisar prompter med: 'ssh ', 'scp ', 'rsync ', '--skicka', '--apply', 'https://startklart.ai', '89.167.47.25', 'docker compose' — utom när output/ko/NNN/DEPLOY_GODKAND finns ('sha256: <sha256 av prompt.md>\ntid: <UTC>\n') OCH rad 1 i prompten innehåller 'Deploy' (även skrivning mot Neon med --apply: 'Session NNN — Deploy av data: ...'). Missades 2026-10-19: 206/207 AVVISADE och fick köras om som 209/210. DEPLOY_GODKAND gäller bara 3 h (221 AVVISAD 2026-10-20). DEPLOY_GODKAND skrivs bara efter Max Godkänns i SAMMA chatt. AVVISAD-mappar går inte att återanvända (delete går inte): nytt nummer.
- Kontrollera körningar med mcp__claude-code-remote__send_later (var 20–40 min). Läs claude.jsonl för att se var den är.
- device_commit_files återanvänder en tidigare uppladdning med samma stagedPath: skriv alltid via ett nytt lokalt filnamn och kontrollera storleken på Macen efteråt (hände igen 2026-10-16 med 163-specen).
- Deployspec: kopiera 381_deploy_376_380.md (senaste, 2026-11-03 kväll: bas = serverns HEAD efter 381 (se LAGE); kräver sessionerna + KLAR; requests-kontroller via gu2.py inkl. situationsplan utan trianglar och inget A). Före den 373_deploy_367_372.md (2026-11-03: bas då 27c7322; requests-kontroller ur zip via /api/generate/eldstad (gu2.py): etiketter, rader, 0 överlapp, allt inom huset; EN preflight). Läsande e2e efter omstart: 365_kontroll_prod_lasande.md (inkl. presentationsbilder). Före den 364_deploy_361_363.md (2026-11-02: bas = serverns HEAD, då 303c485; FQ med PyMuPDF ur zip via /api/generate/eldstad). Läsande e2e efter omstart: 360_kontroll_prod_lasande.md. Före den 359_deploy_353_358.md (2026-11-01: svit.sh, STOPP vid failed/errors > 0, skipped > 10 eller passed < 2900; requests-kontroller med PyMuPDF ur zip; EN Chrome-preflight; preflight körs som python3 -m scripts.chrome_preflight). Läsande e2e efter omstart: 351_kontroll_prod_lasande.md. Före den 350_deploy_347_349.md (2026-10-31: bas = serverns HEAD, nu dc9f2fe; svit.sh med SVIT RESULTAT/SVIT STOPP, STOPP vid skipped > 10 eller passed < 2900; requests-kontroller; EN Chrome-preflight). Läsande e2e efter omstart: 351_kontroll_prod_lasande.md. Före dem 338_deploy_336_337.md eller 334_deploy_326_333.md (2026-10-30: bas = serverns HEAD, nu 304ae95; svit.sh; requests-kontroller inkl. fasad- och planritnings-PDF via PyMuPDF; EN Chrome-preflight när Macen inte startats om). Före den 328_deploy_319_327.md (krav på session-commits + KLAR). Före dem 317_deploy_316_planritning.md ( 2026-10-29: bas = serverns HEAD, nu ba5abfd; requests-kontroller inkl. PyMuPDF-text ur planritningen; Chrome-preflight fungerade efter 8 omgångar). Före den 307_deploy_306_python312.md (2026-10-28: bas = serverns HEAD, nu 1d18368; df-kontroll, docker tag startklart-web:fore<NNN> före bygget, Python-version i containern, requests-kontroller FÖRE Chrome-preflight, bara e2e blir AVVIKELSE). Före den 304_deploy_302.md. Äldre: 301_deploy_300.md (2026-10-27; bas = serverns HEAD efter 301 (se LÄGE), e2e FÖRE sviten och efter deploy; 298_deploy_292_297_omstart.md visar apt upgrade + reboot). Före den 287b_deploy_pilotkod.md (2026-10-26; bas = serverns HEAD, nu 7beda34 (docs efter 287), kod 1d43dc5; preflight-väntan efter deploy (5 min, högst 40 min); MIGRATIONER KÖRS INTE AV SERVERN — har migrations/ ändrats ska specen köra 'python3 scripts/migrate.py --dry-run' och 'python3 scripts/migrate.py' lokalt på Macen (Macen pratar med Neon) FÖRE koddeploy (288). Produktionen kräver pilotkod sedan 287: e2e_prod.py/pw_prod.py läser lokal_hemligt/pilotkod_e2e.txt (gitignorerad, visas aldrig); API-anrop utan cookie ger 401. e2e-omslaget kor.py behöver --rokkanal befintlig --takform sadeltak --vagghojd 2,7 --taklutning 27 --skorsten-over-nock 1,0. Före den 283b_deploy_282_284.md, 278_deploy_277.md (2026-10-25; bas = serverns HEAD, nu 2bb0698; Chrome-preflight med scripts/chrome_preflight.py (279) — e2e/extra efter sviten faller ofta, se 280; läsande kontroll från chatten via Macens inbyggda webbläsare fungerar (275, 278). Före den 275_deploy_265_274.md, 269_deploy_263_264_268.md (bas 98dc47b; preflight med reservvariant d; före den 261_deploy_260.md och 259_deploy_257_258.md; Chrome mot produktion ALLTID med args=['--no-proxy-server'], e2e_prod.py via omslag som output/e2e_prod_259/kor.py; Python urllib på Macen saknar rotcert — använd Playwrights ctx.request eller requests; före den 249_deploy_244_246_248.md, bas 53e1799; extra kontroller via webbgränssnittet, ingen avslagen TLS-verifiering, inga direkta API-anrop; läsande kontroll utan ssh: 247_kontroll_prod_lasande.md). Äldre: 240_deploy_rivning_227_239.md (2026-10-21; senaste deployspec då 242_deploy_241.md; prompten skrivs med Write-verktyget först när Max skrivit 'Skriv deployfilerna för NNN'; före den 226_deploy_219_223.md, sviten i en process med Monitor, bas = serverns HEAD 97ce99a; före den 203_deploy_201.md, före den 199_deploy_191_198.md, 190_deploy_189.md; ingen extra ssh för VPS-HEAD, VPS = utdata från git pull i dokumentsteget, kall generate-tid mäts före e2e). Äldre mall: 181_deploy_178_180.md (bas OCH återställning = serverns HEAD; deploy bara 07:00-22:59, rad 1 måste innehålla 'Deploy') (bas = produktionens sha, BR-kontrollen med e2e_prod.py som följer fem steg och falt_steg4 'forhandsvisning: ok').
- Fjärromstart av kön: skriv en tom fil output/ko/OMSTART (via nytt lokalt filnamn). Vakten (ai.startklart.vakt, varje minut) stoppar en hängd claude-process, startar om bevakaren och döper filen till OMSTART_<tid>.klar. Vakten stoppar också själv en körning som inte skrivit på 20 min. Provat 2026-10-13 20:07Z.
- Delete går inte via bridge. Behöver en fil bort (t.ex. output/ko/LAS) ber du Max flytta den till papperskorgen.

PROMPTENS FORM (i prompt.md)
Rad 1 'Session NNN — rubrik'. Sedan 'Loggkrav: ja', 'Nyckelordskrav: ja', 'Granskningskrav: ja', specens sökväg och bytes, regler i korthet, beteckningar ('X1 — rubrik', aldrig kolon), Nyckelord-block ('X1: ord' som säkert står i avsnittet), 'AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/NNN/rapport.md.', 'Rapportrad: X1, X2, ...', raden om HEAD lokalt/origin/VPS. Senast använda beteckning: HX (session 381; HM-HQ i 379 som stoppade; GK-GO användes i 371 som aldrig kördes; efter ZZ började beteckningarna om på AA i 319). Nästa: HY, HZ osv. Byt beteckningar i kopierade specar med regex \b(EP|EQ)\b — vanlig replace förstör ord (RESULTAT, ERROR, GET). Kontrollera att STATUS.md får en egen rubrik 'Session NNN' för den session som står i Senast uppdaterad (test_docs_storlek). Tillåter Max teständring: raden 'Tillatna testandringar:' i prompten.

STANDARDREGLER I VARJE SPEC
Läs CLAUDE.md/STATUS.md/relevanta docs/ref först. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. All körning via bash scripts/k.sh. NYTT 2026-10-27 (Max): vanliga sessioner kör bara berörda testfiler (+ test_docs_storlek); hela sviten bara en gång, i deploysessionen, med bash scripts/svit.sh <NNN> (-n 4, ca 12 min, nohup + disown, sleep 500 + tail). Står i docs/ref/ko.md sedan 310. OBS 2026-10-28: hela sviten slår ut Playwright-Chrome OCH Macens Safari/Chrome mot internet tills Macen startas om (308/309) — kör inte sviten i onödan. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Högst 60 rader per Write/Edit. kundguide_layout.py ändras inte (texter byts via d['texter']). Kommunernas krav (data/byggr/*.json) ändras inte utan beslut. Inget test får ändras till ny förväntan, tas bort eller skippas, inte heller egna tester i sessionen (Claude Code har gjort det). 'Flakigt' är ingen orsak. Montörsflödet (KUNDFLODE=0) oförändrat. Inga riktiga mejl, ingen deploy, mot Neon bara SELECT. Varje fallet kommando med tid i rapporten. Delvis gjort = AVVIKELSE. granska.py körs sist av alla kommandon, rapporten efter. Neon-vaktens sträng: 'ANVAND INTE PRODUKTIONS-DB UNDER TESTER'. Lita aldrig på rapporten: granska claude.jsonl, k.log, granskning/NNN.md och resultatfilerna själv.

LÄGE 2026-11-03 21:58 (ersätter tidigare LÄGE-avsnitt)
- Produktion: kod 259b753 (deploy 381, 22:0x), bild fore381. Svit 3090 passed 0 failed 9 skipped. Innehåll (Max 2026-11-03 16:50/17:05): 376 stegmätaren fem steg i kundflödet (Fasad med; montörsflödet fyra), sektionen Fastighet bort ur steg 2, gränspunkterna (röda trianglar) bort ur situationsplanen i alla flöden; 377 ingen bokstav A i steg 3 och planritningens PDF, frågan 'Finns det en innervägg inom det markerade området?'; 378 samma inzoomning på dator som på iPhone (78 px/m inzoomat); 380 testrättning. Före: 0af7e1f (deploy 373).
- 379 = deploy som STOPP:ade i sviten (4 tester låste gammalt beteende) — rätt; 380 rättade; 381 deployade.
- Tidigare i dag: kod 0af7e1f (deploy 373, 14:2x), VPS 27c7322, bild fore373. Svit 3070 passed 0 failed 9 skipped (5 kända + 4 planerade i test_pdf_layout_370 — max 10!). Innehåll: 367 raden 'Yttervägg inom 1 m' mäts som pilen (kortaste avstånd från rektangeln, cm nedåt; pil dm nedåt); 368 .floorplan-wrap max-width 560px (flamma/A/etiketter rätt på dator); 369 pil till vald innervägg med '< 1 m' (Max), alltid två pilar; 370+372 PDF-layout: rumsnamn och etiketter helt inom ytterväggens insida (0,3 m), innervägg ut ur huset ritas längs innerlinjen. Före: 2f80475 (deploy 364), bild fore364.
- 374 (läsande, 2026-11-03 efter omstart 15:4x): e2e fem kommuner OK för 373; steg 3 dator flamma/A rätt, '< 1 m', hörn 0,0 m. Presentationsbilder: output/e2e_prod_365/presentation/ + output/e2e_prod_374/presentation/ (steg 3 dator, planritning med innerväggar) — skickade till Max.
- 371 = deployspec som ersattes av 373 (aldrig KOR, DEPLOY_GODKAND utgått).
- Grenarna natt/2026-10-27..29 raderade (368). Kvar: gra/2026-10-24, natt/2026-10-19, -19b, -19c, -20, -22 (alla ihopslagna).
- main = docs efter 381. Kön tom. Nästa nummer: 382. Nästa beteckning: HY.
- Fem kommuner: Täby 0160 LAHÄLL 12:9, Norrtälje 0188 MARUM 8:32, Vallentuna 0115 HACKSTA 1:14, Österåker 0117 MARGRETELUND 13:4, Danderyd 0162 MENJA :6.

LÄRDOMAR 2026-11-03
- Kartläggning (375) grep:ade id/klasser men missade tester som kontrollerar rubriktexter ('Fastighet' i test_frontend_sektioner) och PDF-textspann ('A' i test_innervagg_etikett_361) — deploy 379 stoppade i sviten. Kräv i kartläggningar grep även efter synliga texter och ord i PDF-kontroller.
- Vakten startade om 378 som hängde efter rapporten; försök 2 klar utan nya commits (som 342).
- Max 20:45: 'Kör den tills den deployas, förläng godkännandet' — Claude förnyar DEPLOY_GODKAND själv för samma innehåll; fönstret 07-22:59 gäller fortfarande.
- Nattkörningen 2026-11-03 gjorde inget: mappåtkomsten godkändes inte. Max Godkänns 'Kräv den här datorn' + automatiskt godkännande (Max ställer in).
- Sessionsrapporterna säger fortfarande 'Status: OK' om fel som syns i bilderna (365 steg 3 dator, 370 rumsnamn utanför huset). Läs ALLA bilder själv före godkännande — det stoppade 370 och 372 rättade.
- Tester med tolerans (0,05 m / 0,01 m2) släppte igenom synliga fel (370). Kräv tolerans 0 och shapely covers i layouttester.
- Kartläggning först (366) gav exakt orsak för fyra fel på 20 min; byggsessionerna 367-369 gick igenom utan STOPP.
- Förgodkänd deploy 'när X är grön' fungerar, men om X inte blir grön och en rättning läggs till: ny deployspec (373) och ny fråga till Max.
- 0,66 m från vägg: pilen avrundar dm nedåt (0,6 m), raden cm nedåt (66 cm) — samma mätning, avsiktligt.

LÄRDOMAR 2026-11-02
- Läs ALLA bilder själv: 361:s rapport beskrev en bild där eldstaden låg utanför huset som OK. Kräv i specen 'beskriv allt, även det som ser fel ut' och PDF-bilder ENDAST via /api/generate/eldstad (zip), aldrig direktskript.
- Läsande produktionskontroll efter omstart (360) hittade riktiga fel som lokala tester missat (CSS saknades för etiketten, axeltexter i PDF).
- Kopiera specar med regex \b-byte av beteckningar (fungerade för 359 och 364).
- Deploy kan godkännas av Max i förväg med villkor 'när föregående session är grön': skriv DEPLOY_GODKAND direkt (3 h), KOR först efter granskning.

LÄRDOMAR 2026-11-01
- Kartläggning först (352) gav exakt uppdelning A-D och Tillatna-listor; fyra byggsessioner gick igenom utan STOPP.
- Ändras steg 1: kör ALLA tester som klickar #eld-btn-sok (grep) — 354 missade test_nummerfalt_347 och test_frontend_klick, deploy 357 stoppade i sviten (rätt). Testrättning 358, deploy 359.
- Lokala kundflöde-e2e: kundflödet har steg 4 Fasad före Handlingar (353:s skript väntade fel). Chrome på Macen når inte unpkg.com -> sessioner mockar Leaflet; riktig karta syns bara i produktion.
- device_commit_files återanvände gammal uppladdning igen (355-specen 5858 B i stället för 6444): nytt filnamn + cmp, alltid.
- Specens förväntan '0160 utan rökrör -> 400' var fel: registret har diameter för vald DoP-variant -> 200 är rätt.
- Bra mönster: när Max inte svarar inom tid, välj det rekommenderade alternativet, logga och säg att det går att ångra (materialfrågan i 356).

LÄRDOMAR 2026-10-31
- Deployspecen måste starta lokal server före sviten — nu inbyggt i svit.sh (342). Kontrollera alltid 'SVIT RESULTAT' och antal passed mot förra deployen.
- Vakten stoppade en hängd körning (342) efter att rapporten var klar; försök 2 slutförde utan dubbla commits.
- Innan 'Tillatna testandringar' skrivs: grep efter attributvärdet/id:t i tests/ (348 stoppade på test_rivning_heltal_snurra_227.py som låste inputmode). Kartläggning först (346) gav exakt lista och 347 gick igenom.
- inputmode='numeric' ger iPhone-tangentbord utan ':' och mellanslag — använd 'decimal' och acceptera , . - : och mellanslag (349).
- Fältordning som avviker från hur beteckningen skrivs (Enhet före Block) gav fel fastighet vid vänster-till-höger-inmatning (Rävsnäs 68:3 -> 3:68). Ett fält som skrivs som beteckningen löste det.
- Sessioner lämnar ospårade skript (bild_349.py) som stoppar nästa baslinje; 350 raderade det. Kräv i specen att egna hjälpskript läggs under output/ eller committas.
- Python-ersättningar i flera steg: ersätt inte en delsträng som ingår i en senare ersättning (351-prompten fick tom byte-storlek första gången; skrevs över före KOR).

LÄRDOMAR 2026-10-30
- Deployspecen kontrollerade bara 'faller ett test', inte antalet skipped: 340 deployade efter en svit med 200 skipped. Kräv STOPP vid > 10 skipped och jämför med förra deployens antal.
- Norrtälje Uven 3 / Danderyd Menja 6 saknar block: siffran är enhet (339 fallback, 341 fältordning).
- Ett statiskt kontraktstest (test_frontend_kontrakt: varje Form-fält som bokstavlig fd.append) syntes först i hela sviten och stoppade deploy 325 — kör test_frontend_kontrakt.py i varje session som ändrar eldstad.js eller routes/eldstad.py.
- Deployen tar main HEAD vid git pull: lägg aldrig en kodsession i kön samtidigt som en deploy (326 väntade på 328).
- Sessionernas rapporter säger 'inga krockar' utan att det stämmer (326) — läs alltid bilderna själv; kräv test av textöverlapp (get_window_extent) för ritningar.
- iPhone: 1 m = ca 15 px i steg 3 -> etiketter får inte plats; mobilzoom löste det (331).
- Strålavstånd från en punkt utanför polygonen gav None -> fråga ställdes felaktigt (332). Testa kantfall 0 cm.
- Ändra en spec innan KOR: ny fil med suffix b/c och peka prompt/fortsatt på den (329b, 329c) — fungerade.
- 'upload failed' kom igen efter tung körning (14:53) och gick över efter ca 20 min.
- Seriell pytest i deploy tog 45 min (325) — kräv 'bash scripts/svit.sh NNN, aldrig seriell pytest tests/' i prompten (328: 12,6 min).

LÄRDOMAR 2026-10-29
- Specar som ändrar beteende som befintliga tester låser (315, 318, 320) stannar i första beteckningen. Kartlägg berörda tester i chatten före spec, eller fråga Max om 'Tillatna testandringar' direkt; eget tillägg som krockar med Max tidigare beslut → stryk tillägget i stället (318→319).
- Kräv i specen att nya texter skrivs med å/ä/ö (unicode-escapes) och att nya tester kontrollerar stavningen — 319 skrev 'innervagg' och låste det i sina tester.
- Efter hela sviten ger bryggans filuppladdning 'upload failed' i ca 1-2 h; nedladdning (commit) och list_dir fungerar. Chrome-preflight lyckades efter 8 omgångar (~80 min) i 317.
- Servern tog emot en placering utanför byggnaden (317 e2e) — klamp tillagd i 319.
- Prototyp som claude.ai-artefakt gav snabbt Max godkännande av UI före bygge.

LÄRDOMAR 2026-10-28
- Hela sviten (-n 4, Playwright) lämnar Macen i ett läge där webbläsare inte når internet men curl/requests gör det; bara omstart hjälper. Deployens kontroller med requests fungerar (304, 307) — gör dem först.
- Omstart av Macen avbryter en körning (305) och vakten startade INTE om den: AVBRUTEN, nytt nummer (306).
- Docker saknas på Macen; bilder byggs först på servern. Macens python3 är 3.14; projektets venv saknar pytest — sviten kör systemets python3.
- 3.12-bygget på servern tog 3 min; taggning av gamla bilden före bygget ger snabb återställning.
- Kommunernas sidor kan läsas med requests (311); Danderyds checklista finns i HTML-källan trots att WebFetch bara ser menyn.
- device_commit_files: nytt lokalt filnamn + cmp fungerade hela dagen.

LÄRDOMAR 2026-10-27
- Hooken spärrar run_in_background; specmallen hade det fel (289 AVBRUTEN). Använd nohup + disown.
- baslinje.py faller alltid på gren (origin/main ≠ HEAD) och på ospårad lokal serverdata (nu i .gitignore, 290). Dagtid: arbeta direkt på main.
- 292 lade startsidans pilotruta utanför vyerna → dubbel ruta i flödena i produktion (rättad 300). Kräv bilder av ALLA vyer när delad HTML flyttas.
- Chrome i kön kan sakna internet även före sviten; Macens webbläsare hängde sig; efter omstart fungerade e2e efter deploy. Förhandsvisningsfelet i 298 var Chrome på Macen, inte sajten.
- Hemliga koder: hasha alltid den NORMALISERADE koden (302). Testa inloggning med riktig config, inte bara egen testhash.
- device_commit_files återanvände en uppladdning igen (289-specen) — nytt lokalt filnamn + cmp, alltid.
- Leverantörsfrågor per mejl fungerar: Jøtul svarade samma dag (inbox/dop/jotul_svar_2026-10-27.md). Contura-utkast väntar på Max.

LÄRDOMAR 2026-10-26
- Servern kör inte migrationer vid start (/health visar okörda filer i "migrations"). Kör migrate.py lokalt från Macen mot Neon (288).
- Rökrör: 0 av 48 Contura-anvisningar anger invändigt mått (281); Max valde förifyllt 150 mm med texten om anslutningsstos + Justera (282). Rökrörsdiametern syns inte i 0162:s handlingstext (e-tjänstens fält saknar rökrör) — backlog.
- Bilder från sessioner kan vara mockade (284 steg 3: platshållare, tom ritning) — kräv riktigt flöde i deployens extra kontroller.
- Kön kan ha nya ospårade mappar startklart/data/byggnad_*/fi_*/ från lokal server — säg i deployspecen att de inte stoppar.
- device_stage_files gav 'upload failed' tillfälligt (284-bilder) — försök igen senare.
- Vakten startar om en körning som slutat skriva (282 försök 2): den kör om hela sviten, ingen ny commit.

LÄRDOMAR 2026-10-25
- Chrome i kön (280): efter hela testsviten saknar Playwright-Chrome internet i ca 31 min (curl fungerar, inga processer kvar, orsak ej fastställd). Deployspecar: svit → deploy → python3 -m scripts.chrome_preflight var 5:e min (högst 40 min) → e2e/extra. Tidigare observation: 278 föll före sin svit ca 20 min efter 277:s svit; 276 gick ca 40 min efter. Kör e2e/extra före sviten eller vänta; annars läsande kontroll från chatten (Macens inbyggda webbläsare, JS-anrop av sidans egna funktioner: PILOT_CARDS[n].start(), eldSearch(), rvSearch(), doGenerate()).
- Danderyd MENJA :6 har inget block (block '', enhet '6'). Fastighetssök med block '6' ger 404.
- Kön kräver DEPLOY_GODKAND även för läsande kontroll när prompten innehåller produktionsadressen (rad 1 'Deploy-kontroll').
- device_commit_files återanvände en gammal uppladdning igen (278-specen): alltid nytt lokalt filnamn + cmp.
- e2e_prod.py måste följa nya tvingande fält (265 bröt 4 av 5 kommuner tills 277).

LÄRDOMAR 2026-10-24
- Kartläggning med BankID kräver Max vid Macen: grandid visar bara QR-kod på skärmen. Claude styr Macens inbyggda webbläsare, Max skannar.
- Hooken släpper bara teständringar för filer som står på raden 'Tillatna testandringar:' — en allmän formulering räcker inte (265). Lista testfilerna.
- CLAUDE.md:s avslut kör gallra_lokalt.py --radera; specarnas 'Radera inget' krockar (264, 265). Godkänd gallringstyp (2026-10-14).
- Hela sviten får aldrig köras i förgrunden (Bash 10 min) — skriv nohup + disown i varje spec.
- device_commit_files återanvände en uppladdning igen (266b) — nytt lokalt filnamn och cmp, alltid.
- 267 saknade nya tester för valet; kräv nya tester i specen för ny UI.
- Granska bilder ur riktiga PDF:er genom routen, inte direktskript (263:s bilder hade axlar som inte syns i eldstadens PDF).

BESLUT AV MAX (gäller)
- 2026-11-03 kväll: fyra justeringar i eldstadsflödet (fem steg med Fasad, steg 2 utan Fastighet, ingen bokstav A — även PDF — 'det markerade området', zoom på dator som iPhone) + gränspunkterna bort ur situationsplanen ('Ta bort alla'); teständringar Godkänns; deploy när grönt Godkänns; 'Kör den tills den deployas, förläng godkännandet'. Gjort: deploy 381.
- 2026-11-03: Prio i dag 1a (omstart, läsande e2e 365 + presentationsbilder). Pil till vald innervägg Godkänns (369, etikett '< 1 m' valt av Claude). Materialfrågan behålls. Nattuppgiften 'Kräv den här datorn' + automatiskt godkännande Godkänns (Max ställer in). Radering av natt/2026-10-27..29 Godkänns (gjort 368). Deploy 371 Godkänns (ersatt), deploy 373 (367-372) Godkänns och gjord.
- 2026-11-02: Macen omstartad för läsande kontroll (360 gjord). Avståndspilarna mäts från eldstadens kant (alt 1). Deploy 364 (361-363) Godkänns och gjord.
- 2026-11-01: Prio i dag = tio justeringar i eldstadsflödet (byggnadsval + karta i steg 1 som rivningens steg 2; ',' blir ':'; Fastighetstyp + Antal våningar till steg 1; Norrtälje utan rökrörsdiameter; utanpåliggande skorsten = Kommer snart; stopp vid innerlinjen; pilar till två väggar alltid ('Alltid två pilar', '0,5 m'); ett område 1 m runt eldstaden + en innerväggsfråga med håll ('Ja + välj håll'); 'Zooma ut'; klick zoomar in). Teständringar för detta Godkänns. Deploy 357 Godkänns (STOPP i sviten), deploy 359 Godkänns och gjord. Materialfrågan (brännbart) behölls av Claude utan svar från Max — kan tas bort. Ersätter 267 (byggnadsrutor i steg 3), 318/319 (A/B/C), 331 ('Visa hela huset'). Morgonfrågorna 'Kräv den här datorn' och radering av grenar natt/2026-10-27..29: obesvarade.
- 2026-10-31: Prio A (deploy 341 efter 342) — gjord (343). Deploy 343 Godkänns. Omstart av Macen för e2e (344, 351). Norrtäljes exempelritning: avvakta. Uven 3 får aldrig användas (byt till MENJA :6, gjort 345). Steg 1: ETT fält 'Nummer' (ersätter 341:s fältordning och 2026-10-30 'Byt ordning') — gjort 347/349, deploy 350 Godkänns och gjord. Presentation + pilotinstruktion till mötet 2026-11-05 (Åkersberga Vedspisar, Eldabutiken Norrtälje): gratis sex månader mot feedback; fas 2 = StartKlart ombud, montören skapar anmälan på två minuter, ingen kontakt med kommunen, avtal StartKlart–slutkund.
- 2026-10-30: Prio 1a (deploy 319+320+322). Deploy 319-327 (328) och 326+329-333 (334) Godkänns, gjorda ('Deploya nu'). Gamla gula väggvarningsrutan bort i kundflödet (ersätter 2026-10-16 för KUNDFLODE=1). Fasadritningen: mått 'Skorsten över takbeläggning' i alla kommuner. Övervåningsfrågan behålls. Steg 3: flamma i stället för E (UI), A/B/C som text i det skuggade området (inga vita rutor), valda Ja/Nej syns på alla frågor, mobilzoom runt eldstaden + 'Visa hela huset' (ersätter 'utan zoom' för mobil), ingen innerväggsfråga när kaminen står nära/invid ytterväggen. 'Vi avvaktar' med omstart; 'Kan inte starta om' Macen. Premoduls konfigurator undersökt (ger inte diametern).
- 2026-10-29: Planritningen visar hela våningsplanet utan innerväggar, rumsnamn som text; fråga om rum där skorstenen passerar övervåningen (>= 1,5 våningar) som text; avstånd mäts från ytterväggens insida (0,3 m); 5 testtal ändrade (Godkänns); deploy 316 (317) Godkänns, gjord 17:30. Steg 3: dra + vrid, kända ytterväggar <= 1 m, innervägg i område A/B/C inom 1 m, gräns 100 cm fast, prototyp Godkänns utan zoom. Mejl till kommunerna förbereds (Max skickar). BankID-kartläggning rivning: avvakta.
- 2026-10-28: Prio 1A (deploy 304, adminkoden) — gjord. Deploy 304 Godkänns (gjord 07:31). Python 3.12 i Dockerfile + deploy Godkänns (306; deploy 307 'A' = nu, gjord 11:32). Kartläggning av planritningens krav ('Börja med kartläggningen', gjord 311). Max inte hemma från ca 16: ingen felsökning som kräver Macen.
- 2026-10-27: Prio C (hooken) — gjord (290/291). Kvällschatten lägger nattsessioner i kön (nattuppgiften kör inte). Rivningens varningstext 'Materialinventering saknas i paketet. Kommunen kräver den – gå tillbaka till steget Material i byggnaden.' (292/293). En pilotruta på startsidan (292/300). Läsande VPS-kontroll (294). 11 Jøtul 150 mm (296); F 100 ECO.2 förifyll 150 + 'Justera' (297). apt upgrade + omstart av VPS:en (298). Deploy 298 och 301 Godkänns, gjorda. ARBETSSÄTT: vanliga sessioner kör bara berörda tester, hela sviten en gång i deployen; parallell svit (303); samlad deploy en gång per dag ca kl. 17 (brådskande rättningar direkt).
- 2026-10-26: Prio i dag rökrörsdiametern. 48 Contura med bara utvändigt stosmått: förifyll 150 mm med texten 'Rökrörsdiameter 150 mm (anslutningsstos 150 mm utvändigt enligt tillverkaren)' + Justera (alt 1; ändrar 273 för just detta fall). Stosens ledtext under rubriken Rökrördiameter; planritningssteget i ordningen byggnad, våningsplan, rum, planritning. Deploy 283 (282+284) Godkänns, gjord. 'Stäng ned startklart.ai tillsvidare' — pilotkod: startsidan + kodruta, enkla ordkoder som Max själv lägger till (/pilotkoder), första koden eldanorrtälje. Deploy 287 och migration 288 Godkänns, gjorda. Fråga om att blockera ett visst företag: besvarad (går inte säkert utan inloggning; pilotkoden löser det).
- 2026-10-25: Fyra justeringar (273): symbolen för komplementbyggnad mindre än småhusets; rökrörsdiameter bara när tillverkare+modell saknar diameter i registret (inte som standard; bara utvändigt mått räknas som saknat); tilluftsintag hos grannar bort (texten byggs ur uppmätt avstånd: >=10 m auto-nej, <10 m 'Närmaste bostadshus på annan fastighet ligger ca X m från byggnaden.', okänt = utelämnas); Entreprenör bara Företagsnamn i kundflödet (montörsflödet oförändrat). Eldstad-kortet: flamma A i stället för blixt (274). Deploy 275 och 278 Godkänns och gjorda. Läsande e2e i produktion (276) vald.
- 2026-10-24: Prio 1a ('gult'-texten + deploy, gjord 261, sedan ersatt). Kartläggning med BankID uppskjuten (QR kräver Max vid Macen). Grå karta i alla flöden (eldstad + rivning), både kartsteg och situationsplan, samma ljusgrå #F3F4F6 (Max 'Godkänns inte' på vit bakgrund), 9 flygbildstester fick ändras, deploy nu (gjord 269). Nio justeringar: 1 bort Sammanfattning, 2 detaljplanrutan bara vid utanpåliggande skorsten (rivning alltid), 3 Ja/Nej/Vet ej en rad, 4 bara PDF till kunden (PNG bara internt) Godkänns, 5 ingen blur, 6 Antal våningar (eldstad) en rad på iPhone, 7 rökrörsdiameter bara när uppgift saknas, 8 tillverkare/modell/konstruktion/förbränningsluft tvingande, 9 val av byggnad som rutor med typ + byggnadsarea; teständringar för punkterna Godkänns; 264 i deploy Godkänns. 'Kräv den här datorn': avvakta. Läsande produktionskontroll: vänta (efter grå karta).
- Pilot: kunden gör allt själv på startklart.ai (KUNDFLODE=1), helst med montören vid platsbesöket, dator först. Sista sidan: ladda ner handlingar och guide. Montörsflödet ska gå att slå på igen. StartKlart blir inte medsökande. Mått: startbesked utan komplettering.
- Fasadritning krävs i alla fem kommuner även vid befintlig skorsten (2026-10-12; Vallentunas sida bekräftar, Täby/Norrtälje bygger på e-tjänstens fält). Utreda om StartKlart kan rita en enkel fasadritning (utredning klar i 127, nästa steg är Max beslut).
- Danderyd: situationsplanen i zip, guiden säger att den inte behöver laddas upp.
- Arbetssätt: nytt chattfönster varje morgon (det här), kön, gränsen ovan, klickfrågor.
- 2026-10-13: Fälten i steg 2 godkända (takform sadel/pulpet/valmat/platt med exempelbild per takform, vägghöjd, taklutning eller nockhöjd, skorsten över nock förifylld 1,0). Bilderna i output/spec/134_takform/ godkända.
- 2026-10-13: Skorstenen ritas där eldstaden placeras på planritningen; ingen egen skorstenspunkt.
- 2026-10-13: Ingen kontakt med kommuner om fasadritningen före piloten.
- 2026-10-13: Både kommandon på Macen och datorstyrning slås på (Max gör det hemma).
- 2026-10-14: Inget val för pulpettakets höga sida. Vallentunas valfria marklinjefält fylls inte. Deploy av 120–140 godkänd och gjord (141). Gallring av output/eldstad_* godkänd (gjord i 142).

- 2026-10-15: Prio i dag 1) nytt flöde med eget BankID, 2) fasadsteget, 3) sök på adress. Utredning (149) godkänd.
- 2026-10-15 09:00: 1a installatörens företagsnamn krävs, kontaktperson/telefon valfria i kundflödet; 2 guidetexter godkända; 3 rutan Efter startbeskedet; 4 NEJ till rutor i steg 1 (alla förutsätts ha eget BankID); 5 kartläggning med Max BankID (gjord 17:15–17:50).
- 2026-10-15 18:00: Fritidshus i Danderyd → guiden säger 'Annan byggnad'.
- 2026-10-16: Deploy 149–157 och 161 godkända och gjorda. Nattens prio 1-verktyg körs inte dagtid. Sök på adress: Godkänns inte (på is; kräver ändamålsprövning hos Lantmäteriet). Väggvarning: bara steg 3, gul ruta, text 'Eldstaden står X cm från ytterväggen. Är väggen av brännbart material kräver tillverkaren minst Y cm.'; avståndsdata saknas i registret → vänta, ingen datainläsning nu.
- 2026-10-16 20:56: Konstruktionshandling krävs bara vid utanpåliggande skorsten eller KÄND vikt > 400 kg; okänd vikt = inget krav. Fasadsteget: standardvärden i klartext med Justera (vägg 2,7, lutning 27°, nockhöjd beräknad, skorsten 1,0), växeln lutning/nock borttagen. Fem val som rutor utan ikoner. Nyckelplanen i fasadritningen behålls.
- 2026-10-16 21:00: Tester som krävde KH vid okänd vikt fick ändras (gjort i 165). Deploy av 163–165 (+ rättningar 166–167) Godkänns.
- 2026-10-15 18:05: Ingen långlivad token (skript som fångar token stoppades av säkerhetsspärren). Vid utloggning dubbelklickar Max Logga_in_Claude_Code.applescript; kön ska säga till (155).
- 2026-10-17: Prio 1a (deploy, sedan pilotstart). Deploy 163-170 och 176 godkända och gjorda. Bara siffror i fälten, streckad mittlinje i planritningen (skärm), snabbare Handlingar godkänt. Bara pilotkommunerna i listan. Deploy 178-180 godkänd 19:52. Detaljplansutredningen (utanpåliggande skorsten lovfri sedan 2025-12-01, resolver.py rad ~90-109 säger fortfarande bygglov) AVVAKTAS.

- 2026-10-18: Prio i dag A (deploy, sedan pilotmaterial). Deploy 184, 187, 190 godkända och gjorda. Mittlinjen i PDF Godkänns inte; mittlinjen i steg 3 borttagen (stämmer inte vid osymmetriskt tak). Block/enhet bara heltal. Snurra vid Handlingar. Ruta med eldstadens mått (effekt, verkningsgrad, rökgastemperatur, provad enligt, DoP-nummer; vikt '(tillverkarens uppgift)' bara när den finns) Godkänns. Serverläsning nattetid (räkna DB-fel/503 sedan 177, bara läsning) Godkänns.

- 2026-10-19: Nattens prio 1 och 2 kördes dagtid på gren och slogs ihop (191-198, 201). Deploy 199 (startsidan) och 203 (KH kakelugn) Godkänns och gjorda. Pilotmejl: 'Ingen mejl nu' (vilande). 'Kräv den här datorn': Senare. Startsidan: Eldstad och Rivning stora kort överst, övriga blurrade/ej klickbara med 'Kommer snart', 'Riva' borttagen, Eldstad-text 'Anmälan — alla handlingar och guide till kommunens e-tjänst'. EN 15250 utan känd vikt = tung → konstruktionshandling. Hämta vikter från tillverkarna och läs in 13 i registret Godkänns (gjort). Rökrör: 48 Contura 150 mm in i registret Godkänns (gjort), stosens ytterdiameter bara som ledtext, förifyllning i steg 2 (211 klar, deploy frågas). Beräkning av rökrörsdiameter ur skorstenstabeller: nej. 'Det ska vara enkelt för användaren': tillverkarens uppgift, Jøtul via NOBB (212, läsning) Godkänns.

- 2026-10-23: A prio i dag: deploy av 250, sedan kartläggning av rivningsformuläret med BankID (ej gjord). Deploy 250 (253), 255 (256), 257+258 (259) Godkänns och gjorda. Byggnaderna tydligare på kartan (Max egen begäran; gul kontur + vit halo, grannar vit, vald röd). Rivningens pilotruta "Du gör anmälan själv i kommunens e-tjänst med eget BankID." Godkänns, och test_rivning_pilotruta_227 fick ändras för det. Laddningsindikator "Hämtar flygbild…" Godkänns. Instabila testers väntan får ändras (254). Morgonuppgiften 06:31 + stopp vid dubbelstart Godkänns (gjort).
- 2026-10-22: Prio i dag 1b (rivningens kundguide + startsidekortet). Nattens prio 1 dagtid på gren och ihopslagning Godkänns (gjort 245/251). Byte till Playwrights egen Chromium Godkänns men går inte på macOS 13. Läsande kontroll i produktion Godkänns (247 gjord). Guiden påminner om fasadfoton i Danderyd/Norrtälje Godkänns (248). Deploy 244+246+248 Godkänns och gjord (249).
- 2026-10-21: Prio C (Jøtul-inläsning) gjord (234). Materialinventering som handling Godkänns (235), steget Material i byggnaden Godkänns (237). Rivningen använder samma karta som eldstäder. GRUNDPRINCIP: återanvänd så mycket som möjligt mellan olika flöden. Samlad deploy av rivningen Godkänns och gjord (240). Inga credits: tar Pro Max-kvoten slut väntar arbetet till nästa dag.
- 2026-10-20: Deploy 211 (213) Godkänns och gjord. 8 Jøtul F 305 (214) och 24 Jøtul (225) in i registret Godkänns och gjorda. Läsning av övriga Jøtul (215, 217) Godkänns. Nattens prio 1 dagtid på gren (216) och ihopslagning Godkänns. nobb.no-sök med Playwright Godkänns (218, stoppad av Cloudflare); Max laddar ner anvisningarna själv. Dölj stosens ledtext vid förifyllning och '(enligt installationsanvisningen)' när källan är anvisning Godkänns (219). Deploy 219 + 223 Godkänns och gjord (226). Rivning: bara pilotkommuner, 'Särskilda förutsättningar' Nej som standard, stavning (223); utredning rivning vs eldstad (224); alla 224-förslag Godkänns inkl. avgiftstexten (227-231 i kön). 'Kräv den här datorn': ej gjort.

NÄSTA
1. Läsande e2e i produktion efter deploy 381 (mall 374) efter omstart av Macen: fem kommuner, fem steg, steg 3 dator inzoomat utan A, presentationsbilder på nytt om Max vill (steg 3 utan A, fem steg).
2. Mötet 2026-11-05 (Åkersberga Vedspisar, Eldabutiken Norrtälje): bilderna från 365/374 visar A och fyra steg — nya bilder efter 381 behövs troligen.
3. Max: pilar under 1 m i cm i stället för '0,0 m'? (backlog prio 2). Större canvas på dator? (eldstaden 47 px inzoomat).
4. Natt: test_pdf_layout_370 utan skip (sviten 9/10), chrome_preflight mot /health, e2e_prod requests-läge, kartläggnings-grep efter texter, test_frontend_klick, map.js gemensam, svit.sh errors.
5. Väntar på Max: kommunmejl, Contura-mejlet, företagsnamn, pilotstart, lovfrågan för utanpåliggande skorsten, BankID-kartläggning rivning.

FÖRBÄTTRINGSFÖRSLAG (krav från Max)
Kom själv med förbättringsförslag för arbetssätt och produkt, minst ett i varje morgonsammanfattning. Max ska aldrig behöva föreslå dem. Små genomför du och loggar, stora ställer du som klickfråga.

REGLER I PRODUKTEN SOM INTE FÅR BRYTAS
Mejlets bilagor = zip-filens medlemmar. Inget handlingspaket i eldstadsflödet. Resultatsida, mejl och guide visar samma filer ur samma funktioner (saknade_handlingar, upload.py). Filnamn efter innehåll. Kunden får alltid PDF. Nyaste DoP-utgåvan, bara verifierade produkter. Kundens namn och e-post lagras inte. Inget namn/fält-id/alternativ lånas från annan kommun. OpenStreetMap/Overpass används inte. Hemligheter skrivs aldrig ut. Testadress exakt info@startklart.ai.

NATTKÖRNING (beslut av Max 2026-10-12 19:10)
- Schemalagd uppgift 'StartKlart natt' startar en egen chatt kl. 00:57. Den läser den här startfilen och output/natt/backlog.md, skriver en eller två nattsessioner och lägger dem i kön. Ingen ny session startas efter 05:00.
- Nattsessioner arbetar alltid på grenen natt/<datum> (git switch -c natt/<datum> från main i X1, push av grenen, aldrig main). Spec och prompt säger det uttryckligen.
- Nattarbete: rättningar som inte blockerar dagen, tester, verktyg, gallring, dokument, kontroller och regressionskörningar. Aldrig deploy, mejl, ändrade flöden, texter Max ska se eller kommunernas krav.
- Nattchatten skriver output/natt/<datum>.md: vad som kördes, granskningen, och om grenen är redo att slå ihop.
- Morgonchatten: läser output/natt/<datum>.md, granskar grenen (output/granskning/<NNN>_kort.md) och slår ihop den med main i en kort session innan dagens arbete, bara om allt är grönt. Annars ligger grenen kvar och tas upp i morgonsammanfattningen.
- Under dagen: lägg allt som kan vänta i output/natt/backlog.md i stället för att köra det dagtid. Dagtid är för frontend och Max beslut.
- Sessionsnummer delas mellan natt och dag. Nattchatten loggar sina nummer i beslutsloggen.

DAGLIGT BYTE
Max vill att varje chatt heter aktuellt datum (t.ex. 2026-10-16). Claude kan inte döpa chattar själv; inled därför morgonsammanfattningen med datumet som rubrik, och påminn Max om att döpa om chatten om namnet blir ett annat.
Varje morgon kl. 06:31 startar en schemalagd uppgift en ny chatt som läser den senaste startfilen. Innan du slutar för dagen (naturlig brytpunkt: ingen körning PAGAR, eller vid sista kontrollen före 06:15) skriver du en ny startfil output/spec/START_ny_chatt_<datum>.md med samma rubriker, uppdaterad. Schemalägg inga egna kontroller efter 06:15 i en gammal chatt; den nya chatten tar över.
