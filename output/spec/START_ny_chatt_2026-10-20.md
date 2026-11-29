StartKlart — startfil för ny chatt (skriven 2026-10-20 21:10 av Claude i dagchatten 2026-10-20)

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
- Deployspec: kopiera 226_deploy_219_223.md (senaste, 2026-10-20; sviten i en process med Monitor, bas = serverns HEAD 97ce99a; före den 203_deploy_201.md, före den 199_deploy_191_198.md, 190_deploy_189.md; ingen extra ssh för VPS-HEAD, VPS = utdata från git pull i dokumentsteget, kall generate-tid mäts före e2e). Äldre mall: 181_deploy_178_180.md (bas OCH återställning = serverns HEAD; deploy bara 07:00-22:59, rad 1 måste innehålla 'Deploy') (bas = produktionens sha, BR-kontrollen med e2e_prod.py som följer fem steg och falt_steg4 'forhandsvisning: ok').
- Fjärromstart av kön: skriv en tom fil output/ko/OMSTART (via nytt lokalt filnamn). Vakten (ai.startklart.vakt, varje minut) stoppar en hängd claude-process, startar om bevakaren och döper filen till OMSTART_<tid>.klar. Vakten stoppar också själv en körning som inte skrivit på 20 min. Provat 2026-10-13 20:07Z.
- Delete går inte via bridge. Behöver en fil bort (t.ex. output/ko/LAS) ber du Max flytta den till papperskorgen.

PROMPTENS FORM (i prompt.md)
Rad 1 'Session NNN — rubrik'. Sedan 'Loggkrav: ja', 'Nyckelordskrav: ja', 'Granskningskrav: ja', specens sökväg och bytes, regler i korthet, beteckningar ('X1 — rubrik', aldrig kolon), Nyckelord-block ('X1: ord' som säkert står i avsnittet), 'AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/NNN/rapport.md.', 'Rapportrad: X1, X2, ...', raden om HEAD lokalt/origin/VPS. Senast använda beteckning: MR (session 231). Nästa: MS, MT osv. Kontrollera att STATUS.md får en egen rubrik 'Session NNN' för den session som står i Senast uppdaterad (test_docs_storlek). Tillåter Max teständring: raden 'Tillatna testandringar:' i prompten.

STANDARDREGLER I VARJE SPEC
Läs CLAUDE.md/STATUS.md/relevanta docs/ref först. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Högst 60 rader per Write/Edit. kundguide_layout.py ändras inte (texter byts via d['texter']). Kommunernas krav (data/byggr/*.json) ändras inte utan beslut. Inget test får ändras till ny förväntan, tas bort eller skippas, inte heller egna tester i sessionen (Claude Code har gjort det). 'Flakigt' är ingen orsak. Montörsflödet (KUNDFLODE=0) oförändrat. Inga riktiga mejl, ingen deploy, mot Neon bara SELECT. Varje fallet kommando med tid i rapporten. Delvis gjort = AVVIKELSE. granska.py körs sist av alla kommandon, rapporten efter. Neon-vaktens sträng: 'ANVAND INTE PRODUKTIONS-DB UNDER TESTER'. Lita aldrig på rapporten: granska claude.jsonl, k.log, granskning/NNN.md och resultatfilerna själv.

LÄGE 2026-10-21 06:10 (ersätter raderna om kön nedan)
- Produktion oförändrad 968007b. main a0b28e9: 227 (committad av 228), 228 02e2614, 229 158b167, 230 a0b28e9.
- 230:s svit: 82 failed + 32 errors, 37 kvar efter omkörningar (networkidle) = systematiskt. Session 233 (MW-MZ) utreder och rättar, ingen deploy. Deploy av 227-230 först när 233 är grön.
- 231 pågår (sedan ca 03:51Z), 232 köad (Jøtul från documents.jotulgroup.com), 233 köad.
- Nästa nummer: 234. Nästa beteckning: NA.

LÄGE 2026-10-20 21:10
- Produktion: 968007b (deploy 226: 219 dold stosledtext + '(enligt installationsanvisningen)', 223 rivning bara pilotkommuner/förvalt 'Inga särskilda förutsättningar'/stavning, 214-220 skript/test). Serverns HEAD 97ce99a (docs). Före det deploy 213 (e1a4ae8: förifylld rökrörsdiameter).
- Registret (Neon): rokror_diameter_mm 94 produkter (Contura 48, Jøtul 32 = 8 F 305 i 214 + 24 i 225 varav F 602 ECO 125 mm, Premodul 3, Schiedel 11). fore.json i korningar/214 och 225. 40 Jøtul saknar källa (nobb.no stoppas av Cloudflare; Max laddar ner anvisningar själv till inbox/dop/nobb_manuellt/, lista i LASMIG.md; läs dem när Max säger klart).
- Kön (körs i nummerordning, inget deployas): 227 rivning pilotruta/heltal/snurra/regressionstest; 228 avgiftstext 'Avgift tas ut enligt kommunens taxa.' + 'rr'→'rör' (+'skälläge' bara om entydigt); 229 zip + nedladdningssida i rivning; 230 foton som eget steg; 231 kartläggning av rivningens e-tjänster i fem kommuner (offentliga sidor). Därefter (ej skrivna): kundguide för rivning (224 förslag 6) och startsidekortets text (förslag 5) — bygger på 231. Max Godkänns 19:25 för alla.
- Ej verifierat i produktion: Jøtul F 602 ECO visar '125 mm (enligt installationsanvisningen)' (226 hoppade över kontrollen, specen pekade på 221).
- Nattchatten körde inget natten 20 okt: begäran om mappåtkomst godkändes aldrig. Max har inte slagit på 'Kräv den här datorn'.
- Nästa nummer: 232. Nästa beteckning: MS.
- Fem kommuner: Täby 0160 LAHÄLL 12:9, Norrtälje 0188 MARUM 8:32, Vallentuna 0115 HACKSTA 1:14, Österåker 0117 MARGRETELUND 13:4, Danderyd 0162 MENJA 6.

LÄRDOMAR 2026-10-20
- Kön avvisar --apply/deploy när DEPLOY_GODKAND är äldre än 3 h (221). Skriv DEPLOY_GODKAND först när sessionen står näst i tur, och ny DEPLOY_GODKAND kräver nytt uttryckligt Godkänns av Max i chatten.
- Säkerhetskontrollen i chatten stoppar ibland skrivning av deployprompt/DEPLOY_GODKAND; det går igenom när Max skriver uttryckligen 'Skriv deployfilerna för NNN'. Kringgå aldrig.
- Testsviten (~30-37 min) är längre än Bash-gränsen (10 min). ScheduleWakeup avslutar headless-sessionen (220 fyra gånger). Uppdelning i delar ger isoleringsfel (sys.modules-attrapper). Rätt: hela sviten i EN process, Monitor-verktyget (eller upprepade förgrundskommandon som läser loggen); hooken spärrar nohup/& och run_in_background. Skrivet i specarna 226-231.
- En session pushade på eget initiativ en annan sessions opushade merge (223 tog 220:s df6e321). Specen ska säga 'opushade commits som inte är sessionens egna: STOPP'.
- Granskningens diff kan visa filer som borttagna när basen är en gren-HEAD; kontrollera commits, inte bara diff-stat.
- regression_kommuner.py (216) har en referens i output/regression/2026-10-20/.
- Det som fungerade i 226: Monitor-verktyget kör själv 'bash scripts/k.sh python3 -m pytest tests/ -q 2>&1 | tee output/korningar/NNN/pytest.log' (timeout 3600000); run_in_background spärras av hooken. Skriv så i nästa specmall.
- (från 2026-10-19) STATUS.md: 'Senast uppdaterad (session N)' och '## Session N' i SAMMA commit. Prompt med --apply: 'Deploy' på rad 1. device_commit_files: alltid nytt lokalt filnamn, sedan stage + cmp. En spec får inte anta att föregående session lyckades: kräv output/ko/NNN/KLAR. Lita inte på 'verifierat' i en rapport.

BESLUT AV MAX (gäller)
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

- 2026-10-20: Deploy 211 (213) Godkänns och gjord. 8 Jøtul F 305 (214) och 24 Jøtul (225) in i registret Godkänns och gjorda. Läsning av övriga Jøtul (215, 217) Godkänns. Nattens prio 1 dagtid på gren (216) och ihopslagning Godkänns. nobb.no-sök med Playwright Godkänns (218, stoppad av Cloudflare); Max laddar ner anvisningarna själv. Dölj stosens ledtext vid förifyllning och '(enligt installationsanvisningen)' när källan är anvisning Godkänns (219). Deploy 219 + 223 Godkänns och gjord (226). Rivning: bara pilotkommuner, 'Särskilda förutsättningar' Nej som standard, stavning (223); utredning rivning vs eldstad (224); alla 224-förslag Godkänns inkl. avgiftstexten (227-231 i kön). 'Kräv den här datorn': ej gjort.

NÄSTA
1. Granska 231, 232, 233 när de är klara. Är 233 grön: fråga Max om deploy av 227-230 (ny DEPLOY_GODKAND när den står näst i tur; kontrollera då även F 602 ECO). 232:s FORSLAG till inläsning kräver Max Godkänns.
2. Efter 231: skriv kundguide för rivning (224 förslag 6) och startsidekortets text (förslag 5); kräver kartläggningen behöver inloggning → Max BankID.
3. Verifiera Jøtul F 602 ECO (125 mm) i produktion i nästa deploy.
4. När Max säger klart: läs inbox/dop/nobb_manuellt/*.pdf (40 Jøtul), provlista, sedan inläsning (Max Godkänns).
5. Backlog prio 1: bevakaren ska ge AVBRUTEN (inte KLAR) efter max försök och hantera slut kvot; specmallen (en process, vänta med sleep 500 + tail i förgrunden, aldrig ScheduleWakeup eller Monitor; STOPP vid främmande opushade commits) in i CLAUDE.md eller docs/ref/ko.md; scripts/kontroll_rokror_213.py ospårad sedan 213 → scripts/arkiv/.
6. Väntar på Max: 'Kräv den här datorn' på 'StartKlart natt', långlivad inloggning (skript ej byggt), pilotmejlet (vilande), detaljplansutredningen (avvaktas).
7. Öppet sedan tidigare: avgiften ur taxa, /villkor till jurist, avstånd till brännbart saknas (väggvarningen vilar), 48 Contura med flaggan endast_ytterdiameter (kontrollera_integritet.py: 1 FEL).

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
Varje morgon kl. 06:57 startar en schemalagd uppgift en ny chatt som läser den senaste startfilen. Innan du slutar för dagen (naturlig brytpunkt: ingen körning PAGAR, eller vid sista kontrollen före 06:45) skriver du en ny startfil output/spec/START_ny_chatt_<datum>.md med samma rubriker, uppdaterad. Schemalägg inga egna kontroller efter 06:45 i en gammal chatt; den nya chatten tar över.
