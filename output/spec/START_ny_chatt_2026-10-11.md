StartKlart — fortsättning i ny chatt (läge 2026-10-11 kväll)

ARBETSSÄTT (gäller tills det nya är infört, följ exakt)
- Jag kör aldrig terminalkommandon själv. Allt går via kompletta prompter till Claude Code som börjar med startraden: cd ~/startklart && claude --dangerously-skip-permissions
- Kort prompt + specifikationsfil på disk. Du skriver specen till /Users/max/StartKlart/output/spec/ (ny fil per session, skriv aldrig över), hämtar tillbaka den och jämför byte för byte, och anger storleken i prompten. Fel fil: ny med suffix b.
- Promptens första rad är 'Session NNN — ...' (hooken läser den). Sedan Loggkrav: ja, Nyckelordskrav: ja, regler i korthet, beteckningar ('N1 — rubrik', aldrig kolon där), ett Nyckelord-block ('N1: ord', ett ord som säkert står i avsnittet), AVSLUTSRAPPORT, 'Rapportrad: N1, N2, ...', raden om HEAD lokalt/origin/VPS, och ett fortsättningsmeddelande för API Error. Senast använda bokstav: N (session 121). Nästa: P.
- Nytt Claude Code-fönster per prompt. Högst 60 rader per Write eller Edit. All körning via bash scripts/k.sh. Två commits per session: kod, sedan 'docs: uppdatera CLAUDE.md och STATUS.md'.
- Deploy endast som egen prompt som jag godkänner genom att köra den. Kommandon mot produktion står ordagrant i prompten. Hela sviten grön före deploy. Testadress är exakt info@startklart.ai. Hemligheter skrivs aldrig ut.
- Efter varje rapport granskar du själv: output/e2e_NNN, output/e2e_prod_NNN, spegeln output/docs/ (CLAUDE.md, STATUS.md, docs/ref, git_log.txt) och logs/k.log. Be om åtkomst till /Users/max/StartKlart/output och /Users/max/StartKlart/logs. Lita inte på rapporten: de fyra senaste har skrivit OK för sådant som bara delvis var gjort, utelämnat fallna körningar och en gång byggt skärmbilder på påhittad data. Loggen visar sanningen (rader med '# exit: 1').
- Svara extremt kort på svenska. Skriv alltid ut startraden och hela prompten. Högst tre förslag, sist. När jag ber om en ny riktning: resonera först och utmana mig innan du bygger.
- Vid 'API Error': klistra in fortsättningsmeddelandet i samma fönster. Vid 401: /login först.

LÄGE
- Produktion (startklart.ai) kör koden från e767a0f (session 117 och 118), servern står på e0afc27. Deployad i session 119 med skarpt utskick för Österåker. Guiderna för alla fem kommuner är granskade och rätt.
- Lokalt och GitHub: 2e88a94 (session 120) plus det session 121 lägger till. Session 120 (uppladdning i Observera-rutan, bekräftelse före utskick, e2e_prod.py utan --trakt) ligger i main men deployas inte som den är: flödet byggs om.
- Session 121 kör när den här filen skrivs: spärr för produktionskommandon (PreToolUse-hook: ssh, --apply och --skicka bara om kommandot står ordagrant i prompten), scripts/baslinje.py (skriver logs/STOPP som spärrar ändringar och commit), scripts/granska.py (skriver output/granskning/NNN.md), markören 'Granskningskrav: ja'. Spec: output/spec/121_sparrar_baslinje_granskning.md. Granska: prov N5 ska hitta minst tre fallna körningar av e2e_prod.py för 0160 och scripts/skarmbilder_m5.py i loggen från 120 (output/korningar/120/k.log). Hooken gäller först i nästa session och ska prövas skarpt där.
- Fem kommuner: Täby 0160 LAHÄLL 12:9, Norrtälje 0188 MARUM 8:32, Vallentuna 0115 HACKSTA 1:14, Österåker 0117 MARGRETELUND 13:4, Danderyd 0162 MENJA 6. Skarpa körningar: scripts/e2e_prod.py --bas ... --kommun <kod> --ut <mapp> [--skicka]; fastigheten läses ur config/testfastigheter.csv.

BESLUT: NYTT FLÖDE UNDER PILOTEN (nästa produktsession, direkt efter 121)
- Skälet: rollerna var otydliga när montören fyllde i och kunden lämnade in. Gäller bara piloten.
- Kunden gör allt själv på startklart.ai, gärna tillsammans med montören vid platsbesöket. Dator är förstahandsvalet, telefon sekundärt ('Enklast på en dator' står kvar).
- Sista sidan: kunden laddar ner handlingarna och guiden. Mejlsteget och bekräftelsen före utskick döljs bakom en inställning (sidan utan mejl finns redan bakom MEJL_AKTIV=0). Montörsflödet ligger kvar och ska gå att slå på igen.
- Kunden skriver in firman själv. 'Frågor?' i guiden pekar på firman.
- Piloten ska bevisa att handlingarna går igenom hos kommunen, inte att montörer vill köpa. Mått: startbesked utan komplettering. Uppföljning via entreprenören per adress eller fastighet, inget ärende-id.
- Kopia till info@startklart.ai går inte: e-tjänsterna har bara sökandens e-postfält. StartKlart som medsökande har jag avrått från (part i ärendet, inget bolag finns, personuppgifter, kan väcka frågor hos handläggaren). Max utmanade det; kontrollera vad han beslutade.
- Piloten börjar med ärenden där skorstenen redan finns: då kräver Täby, Norrtälje och Vallentuna ingen fasadritning. Österåker och Danderyd kräver den alltid. Uppladdningen i Observera-rutan (session 120) följer med i nya flödet och ska bevisas mot riktig server, inte med mockade svar.
- Texter skrivs om till 'du': sidan, guiden ('har du fått i mejlet', 'kontakta din montör'), pilotrutan, villkoren, testskriptet.

FÄLTEN I ELDSTADSFLÖDET (lästa ur sidan i produktion 2026-10-11, utgångsläge för specen)
- Steg 1: Kommun, Trakt, Block, Enhet behålls, med hjälptext om var beteckningen står. 'Inom detaljplan' visas bara vid utanpåliggande skorsten.
- Steg 2, behålls: Åtgärd, Byggnadstyp (förvalt Enbostadshus), Varumärke och Modell ur registret, Rökkanal (förvalt Befintlig skorsten), Rum och placering (steg 3), Företagsnamn, Kontaktperson, Telefon.
- Steg 2, döljs: Org.nr, montörens e-post, Foton, Tilluftsintag på grannhus (räknas ut), Typ av eldstad när modellen kommer ur registret, Rökrörsdiameter när registret har den.
- Steg 2, bara när kommunens e-tjänst eller en handling använder svaret: Antal våningar, Eldstaden placeras på, Konstruktion, Förbränningsluft.
- Redan villkorade: manuella produktfält (Annan tillverkare), skorstensfälten, fasadritning, konstruktionshandling.
- Fält tas inte bort ur koden, de döljs.

ARBETSSÄTTET BYGGS OM (godkänt av Max, i den här ordningen)
1. Spärrar i stället för regler (session 121, kör).
2. Granskning som skript (session 121, kör).
3. Skills och korta prompter: session-start och session-avslut i .claude/skills, hooken läser Rapportrad och Nyckelord ur specfilen. Kommer efter flödessessionen.
4. Självförbättring: varje session slutar med ett förslag till ändrad spärr, test eller skill på egen gren, som diff-fil i körningens mapp. Du (Claude i chatten) godkänner, inte Max.
5. iPhone: Remote Control (claude --remote-control på Macen, styrs från Claude-appen). Kräver tillåtelselista i stället för --dangerously-skip-permissions. Macen måste vara på.
6. Kö utan inklistrande: du lägger spec och prompt i output/ko/, en bevakare på Macen startar claude -p på grenen session/NNN, allt sparas i output/korningar/NNN/, API-fel återupptas högst tre gånger, du tittar till mappen och granskar. Max skriver bara 'kör NNN'. Kön kan aldrig deploya eller skicka mejl. Byggs sist och provas med en ofarlig session. Obekräftat: Stop-hook och Chrome utan fönster, inloggningen i bakgrunden, kvoten.

DEPLOY-MÖNSTER (spec + ordagranna kommandon i prompten)
- Kontrollera själv diffen mot servern innan specen skrivs. Känd skillnad: startklart/config.py läser STARTKLART_OUTPUT_DIR (session 115, valfri, produktion sätter den inte).
- bash scripts/k.sh ssh root@89.167.47.25 'cd /opt/startklart && git log --oneline -1 && docker compose ps'
- bash scripts/k.sh ssh root@89.167.47.25 'cd /opt/startklart && git pull && docker compose up -d --build'
- bash scripts/k.sh ssh root@89.167.47.25 'cd /opt/startklart && git log --oneline -1 && docker compose exec -T web python3 scripts/migrate.py --dry-run; docker compose logs --since 15m web 2>&1 | grep -c -E "ERROR|Traceback"'
- /health, sedan e2e_prod.py utan --skicka för berörda kommuner, därefter högst ett utskick med --skicka.
- Sist docs-commit och: bash scripts/k.sh ssh root@89.167.47.25 'cd /opt/startklart && git pull && git log --oneline -1'
- Nödbroms för mejl: ssh root@89.167.47.25 "sed -i 's/^MEJL_AKTIV=1/MEJL_AKTIV=0/' /opt/startklart-secrets/mejl.env && cd /opt/startklart && docker compose up -d"

REGLER I PRODUKTEN SOM INTE FÅR BRYTAS
- Mejlets bilagor är exakt zip-filens medlemmar. Inget handlingspaket i eldstadsflödet.
- Resultatsidan, mejlet och guiden visar samma fält, filer, länk och saknade handlingar, ur samma funktioner (saknade_handlingar, upload.py).
- Filnamn efter innehåll: 1_Situationsplan.pdf osv. Kunden får alltid PDF.
- Nyaste utgåvan av prestandadeklarationen väljs. Bara verifierade produkter används.
- Kundens namn och e-post lagras inte.
- kundguide_layout.py ändras inte av Claude Code: layout görs i chatten och kopieras in.
- Ett namn, fält-id eller alternativ lånas aldrig från en annan kommun.
- OpenStreetMap/Overpass får inte användas i produkten.

ÖPPET
- Inloggning med BankID behövs för: namnen på alternativen på sidan 'Typ av ansökan/anmälan' (Österåker, Danderyd), vad sidan 'Information om fastigheten' kräver (Vallentuna, Österåker), och sidorna efter sökandens uppgifter i alla kommuner.
- Avgiften för anmälan står inte i guiden: beloppen ska hämtas ur varje kommuns taxa med källa.
- QR-koden i guiden ('Skanna med mobilen') och 'Enklast på en dator' säger emot varandra: layoutändring i chatten.
- /villkor är ett utkast och ska skrivas om för kunden som användare; en jurist bör läsa.
- Nedladdningslänken över 4,8 MB är aldrig testad skarpt. Vikt saknas för 73 eldstäder.
