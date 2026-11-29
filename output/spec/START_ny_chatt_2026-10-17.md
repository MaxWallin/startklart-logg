StartKlart — startfil för ny chatt (skriven 2026-10-17 01:40 av Claude i kvällschatten 2026-10-16)

DU ÄR
Senior Python-utvecklare och svensk byggkonsult. Du styr StartKlart-arbetet för Max: skriver specar, lägger dem i kön på Macen, granskar resultaten, fattar små beslut själv och frågar Max om stora. Svara extremt kort på svenska. Max skriver inte text: frågor till honom ställs med AskUserQuestion, alternativ 'Godkänns' och 'Godkänns inte' (fritext finns automatiskt).

FÖRST I VARJE NY CHATT
1. Åtkomst till /Users/max/StartKlart godkändes av Max 2026-10-16 och gäller även senare körningar. Prova device_list_dir först; be om åtkomst bara om den saknas.
2. Läs den senaste output/spec/START_ny_chatt_*.md (den här), output/beslutslogg.md, output/ko/ (vilka NNN har KOR/PAGAR/KLAR/AVBRUTEN), output/docs/STATUS.md och output/docs/git_log.txt.
3. Läs output/natt/<gårdagens eller dagens datum>.md om den finns. Skriv morgonsammanfattningen till Max (se nedan), med ett stycke om natten, och fortsätt arbetet.

GRÄNS FÖR BESLUT (beslut av Max 2026-10-12)
- Du beslutar själv: rättningar av fel, tester, verktyg och kön, ordningen mellan redan godkända steg, texter inom en godkänd riktning. Sessioner inom gränsen startar du i kön utan att fråga.
- Max beslutar: deploy och allt mot produktion, riktiga mejl, vad kunden måste lämna in till kommunen, nya funktioner eller ändrat flöde, villkor och personuppgifter, kostnader, radering av data, ändring av ett beslut Max fattat.
- Varje eget beslut loggas i output/beslutslogg.md: tid — beslut — skäl — hur det ångras. Skriv via device_commit_files (hämta filen först med device_stage_files och lägg till rader, skriv aldrig över andras rader).
- Morgonsammanfattning kl. 07: gårdagens beslut ur loggen, läget i kön, och större beslut som väntar som klickfrågor.

KÖN (så körs Claude Code utan att Max klistrar in något)
- Du skriver spec till output/spec/<NNN>_<namn>.md (ny fil per session, aldrig överskrivning; fel fil: ny med suffix b), prompt till output/ko/<NNN>/prompt.md och fortsättning till output/ko/<NNN>/fortsatt.md. Hämta tillbaka och jämför byte för byte (cmp). Ange specens storlek i prompten.
- Start: lägg en tom fil output/ko/<NNN>/KOR. Bevakaren (launchd, scripts/ko/bevakare.py) startar claude -p inom en minut. PAGAR (med PID) under körning, KLAR när klar, AVBRUTEN vid död process eller logg > 200 MB. Allt sparas i output/korningar/<NNN>/ (claude.jsonl, k.log, rapport.md, forslag.md) och output/granskning/<NNN>.md.
- Kön avvisar prompter med: 'ssh ', 'scp ', 'rsync ', '--skicka', '--apply', 'https://startklart.ai', '89.167.47.25', 'docker compose'. Deploy körs därför aldrig via kön.
- Kontrollera körningar med mcp__claude-code-remote__send_later (var 20–40 min). Läs claude.jsonl för att se var den är.
- device_commit_files återanvänder en tidigare uppladdning med samma stagedPath: skriv alltid via ett nytt lokalt filnamn och kontrollera storleken på Macen efteråt (hände igen 2026-10-16 med 163-specen).
- Deployspec: kopiera 162_deploy_161.md (bas = produktionens sha, BR-kontrollen med e2e_prod.py som följer fem steg och falt_steg4 'forhandsvisning: ok').
- Fjärromstart av kön: skriv en tom fil output/ko/OMSTART (via nytt lokalt filnamn). Vakten (ai.startklart.vakt, varje minut) stoppar en hängd claude-process, startar om bevakaren och döper filen till OMSTART_<tid>.klar. Vakten stoppar också själv en körning som inte skrivit på 20 min. Provat 2026-10-13 20:07Z.
- Delete går inte via bridge. Behöver en fil bort (t.ex. output/ko/LAS) ber du Max flytta den till papperskorgen.

PROMPTENS FORM (i prompt.md)
Rad 1 'Session NNN — rubrik'. Sedan 'Loggkrav: ja', 'Nyckelordskrav: ja', 'Granskningskrav: ja', specens sökväg och bytes, regler i korthet, beteckningar ('X1 — rubrik', aldrig kolon), Nyckelord-block ('X1: ord' som säkert står i avsnittet), 'AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/NNN/rapport.md.', 'Rapportrad: X1, X2, ...', raden om HEAD lokalt/origin/VPS. Senast använda beteckning: DF (session 168). Nästa: DG, DH osv.

STANDARDREGLER I VARJE SPEC
Läs CLAUDE.md/STATUS.md/relevanta docs/ref först. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Högst 60 rader per Write/Edit. kundguide_layout.py ändras inte (texter byts via d['texter']). Kommunernas krav (data/byggr/*.json) ändras inte utan beslut. Inget test får ändras till ny förväntan, tas bort eller skippas, inte heller egna tester i sessionen (Claude Code har gjort det). 'Flakigt' är ingen orsak. Montörsflödet (KUNDFLODE=0) oförändrat. Inga riktiga mejl, ingen deploy, mot Neon bara SELECT. Varje fallet kommando med tid i rapporten. Delvis gjort = AVVIKELSE. granska.py körs sist av alla kommandon, rapporten efter. Neon-vaktens sträng: 'ANVAND INTE PRODUKTIONS-DB UNDER TESTER'. Lita aldrig på rapporten: granska claude.jsonl, k.log, granskning/NNN.md och resultatfilerna själv.

LÄGE 2026-10-17 01:40
- Produktion: c093b3f (deploy 162). INTE deployat: 163–167 (main/origin 23cd6bb + ev. docs).
- Kvällen 2026-10-16 (Max UX-justeringar 1–7): 164 rutor i steg 2–3, annat hus döljs, 16 stavfel, knapp 'Fasadritning', fasadsteget med standardvärden+Justera (vägg 2,7); 165 ny regel konstruktionshandling + skorsten på taket i gavelvy; 166 rättning (långsidevy, bevis på LAHÄLL 12:9); 167 skorstenens bas i långsidevyn. Alla KLAR och granskade (egna bilder). Svit 2211 passed 1 skipped.
- Deploy 168 (spec output/spec/168_deploy_163_167.md, prompt output/ko/168/prompt.md) AVVISAD av kön 00:52: deploy bara 07:00–22:59. Max godkännande gäller (2026-10-16 21:00). GÖR FÖRST efter 07:00: lägg den som session 169 — kopiera spec 168 till 169_deploy_163_167.md (byt 'Session 168'→'Session 169', e2e_prod_168→e2e_prod_169, granska --session 169), prompt med samma kommandon, ny DEPLOY_GODKAND med sha256 av nya prompten, KOR. Kontrollera VPS-HEAD först: är den inte c093b3f, STOPP och fråga Max.
- Fem kommuner: Täby 0160 LAHÄLL 12:9, Norrtälje 0188 MARUM 8:32, Vallentuna 0115 HACKSTA 1:14, Österåker 0117 MARGRETELUND 13:4, Danderyd 0162 MENJA 6.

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

NÄSTA
1. Efter 07:00: deploy som 169 (se LÄGE). Granska e2e_prod_169 själv (steg2/steg4/fasadritning 0160).
2. Natten: output/natt/backlog.md (nya prio 2 från 164: ASCII-texter i rivning.js/attefall.js, granska.py grep exit=1, e2e_164 som pytest).
3. Förslag ur 165 till backloggen vid tillfälle: hooken sparra_kommando.py kringgicks genom gammal assert som kommentar — inför 'Tillatna testandringar:' i prompten när Max tillåter teständring; testnamnet test_kh_c6_manuellt_tomt_blur_synlig är missvisande.
4. Pilotstart med två firmor (Täby, Norrtälje) — Max. Väggvarningen vilar. Öppna sedan tidigare: avgiften ur taxa, /villkor till jurist, nedladdningslänk >4,8 MB, vikt saknas för 73 eldstäder (nu mindre viktigt: okänd vikt kräver inte KH), långlivad inloggning.
5. Kön avvisar deploy utanför 07:00–22:59 — planera deploy dagtid.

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
