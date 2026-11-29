StartKlart — fortsättning i ny chatt (läge 2026-10-09 kväll)

ARBETSSÄTT (oförändrat, följ exakt)
- Jag kör aldrig terminalkommandon själv. Allt går via kompletta prompter till Claude Code som börjar med startraden: cd ~/startklart && claude --dangerously-skip-permissions
- Kort prompt + specifikationsfil på disk. Du skriver specen till /Users/max/StartKlart/output/spec/ (ny fil per session, skriv aldrig över en befintlig fil), kontrollerar filens storlek på min Mac (hämta tillbaka den och jämför byte för byte) och anger storleken i prompten så att Claude Code stoppar om den är en annan. Har en fil blivit fel: skriv en ny med suffix b.
- Varje prompt har: rubrikrad 'Session NNN — ...', Loggkrav: ja, Nyckelordskrav: ja, regler i korthet, beteckningar, ett Nyckelord-block (ett ord per beteckning som säkert står i det avsnittet), AVSLUTSRAPPORT, Rapportrad, raden om HEAD lokalt/origin/VPS, och ett fortsättningsmeddelande att klistra in vid API Error.
- Nytt Claude Code-fönster per prompt. Högst 60 rader per Write eller Edit. All körning via bash scripts/k.sh. Två commits per session: kod, sedan 'docs: uppdatera CLAUDE.md och STATUS.md'. Commit och push utan fråga, avsluta utan frågor.
- Deploy endast som egen prompt som jag godkänner genom att köra den. Kommandon som skriver mot produktion, databasen eller servern ska stå ordagrant i prompten. Före varje deploy ska hela sviten vara grön med lokal server igång, annars STOPP (regel i CLAUDE.md sedan session 114). Testadress är exakt info@startklart.ai. Hemligheter skrivs aldrig ut och klistras aldrig in i chatt eller prompt.
- Efter varje rapport granskar du själv resultatfilerna i /Users/max/StartKlart/output/ (e2e_NNN, e2e_prod_NNN, docs/). Lita inte på rapporten: den har flera gånger skrivit OK för något som inte prövades, eller påstått orsaker som utdata inte visade. Packa upp paket.zip och titta på situationsplanen och sidorna. Spegeln output/docs/ har CLAUDE.md, STATUS.md, docs/ref/*.md och git_log.txt.
- Tester som bevisar en rättning får inte bygga på påhittad data. Skriv 'orsaken är inte fastställd' när utdata inte visar orsaken.
- Lokalt och produktion använder samma Neon-databas. Tester får aldrig skriva i den (vakt i tests/conftest.py sedan session 115).
- Svara extremt kort på svenska. Skriv alltid ut startraden och hela prompten, hänvisa aldrig till en tidigare prompt. Högst tre förslag, sist i svaret.
- Vid 'API Error: 401 ... OAuth access token has been revoked': skriv /login i Claude Code, logga in i webbläsaren och klistra sedan in prompten igen.

LÄGE
- Produktion (startklart.ai) kör db35771 (kod) sedan session 113, servern står på c06acbe (bara dokument efter). Lokalt och GitHub: b51d193 (session 115, bara tester och skript). Mejl till kund är live.
- Fem kommuner med skarp körning i produktion: Täby 0160 LAHÄLL 12:9 (96, 113), Norrtälje 0188 MARUM 8:32 (99), Vallentuna 0115 HACKSTA 1:14 (103), Österåker 0117 MARGRETELUND 13:4 (110), Danderyd 0162 MENJA 6 (111). Skarpa körningar görs med scripts/e2e_prod.py (--bas --kommun --trakt [--block] --enhet --ut [--skicka]); den sparar mejl_fulltext.txt och mejl_skickad_text.txt och skriver MEJLTEXT_LIKA.
- Flygbilden fungerar i produktion för alla fem: egen token per process (scope=device_<id>), mosaik över bildrutor, sökruta från kartans fyra hörn, förnyelse av token före rasterio.open. Orsaken till 401 var att en ny token för samma nyckel gör den förra ogiltig.
- Produktregistret: 0 FEL i kontroll 18, alla rader med giltigt nummer har det. Contura 810 Classic är dold (specs.dold), 810 har C810-CPR-251015.
- Session 116 kör nu: webbläsartesterna (52 st) kunde inte starta Chrome i session 115 ('Failed parsing extensions', sviten tog 64 minuter). Spec: output/spec/116_webblasartester.md. Max startade om datorn före. Granska rapporten: hela sviten grön, inga tester överhoppade, Neon-vaktens felsträng 0 gånger.

NÄSTA STEG
1. Granska session 116.
2. Piloten i Täby och Norrtälje kan starta (inget i produktion blockerar).
3. Ingen deploy behövs för session 115–116 så länge bara tester och skript ändras.

DEPLOY-MÖNSTER (som session 110 och 113, spec + ordagranna kommandon i prompten)
- Baslinje: HEAD = origin, git diff mot förra deployen för migrations/, requirements.txt, Dockerfile, .dockerignore, docker-compose.yml, startklart/config.py ska vara tom, hela sviten grön.
- ssh root@89.167.47.25 'cd /opt/startklart && git log --oneline -1 && docker compose ps'
- ssh root@89.167.47.25 'cd /opt/startklart && git pull && docker compose up -d --build'
- ssh root@89.167.47.25 'cd /opt/startklart && git log --oneline -1 && docker compose exec -T web python3 scripts/migrate.py --dry-run; docker compose logs --since 15m web 2>&1 | grep -c -E "ERROR|Traceback"'
- /health, sedan scripts/e2e_prod.py utan --skicka för de kommuner som berörs, därefter exakt ett utskick med --skicka.
- Sist docs-commit och: ssh root@89.167.47.25 'cd /opt/startklart && git pull && git log --oneline -1'
- Nödbroms för mejl: ssh root@89.167.47.25 "sed -i 's/^MEJL_AKTIV=1/MEJL_AKTIV=0/' /opt/startklart-secrets/mejl.env && cd /opt/startklart && docker compose up -d"

REGLER I PRODUKTEN SOM INTE FÅR BRYTAS
- Mejlets bilagor är exakt zip-filens medlemmar. Inget handlingspaket i eldstadsflödet.
- Mejlets och guidens fält, filer och länk kommer ur samma funktioner. Saknade handlingar räknas per handling: 'kravs' syns i Observera, mejlet och guiden; 'valfri' bara som 'Valfritt: ...' i Observera.
- Filnamn efter innehåll: 1_Situationsplan.pdf, 2_Planritning.pdf osv.
- Nyaste utgåvan av prestandadeklarationen väljs (EN 16510 före EN 13229 och EN 13240).
- Kundens namn och e-post lagras inte. Loggen har bara maskerad adress.
- kundguide_layout.py ändras inte av Claude Code.
- OpenStreetMap/Overpass får inte användas i produkten.

KÄNDA RESTER OCH KOMMANDE UTVECKLING
- Nedladdningslänken (reservvägen över 4,8 MB) är aldrig testad skarpt. /villkor är ett utkast som en jurist bör läsa.
- Vikt saknas för 73 verifierade eldstäder (räknas som tunga).
- På servern ligger docker-compose.yml, docker-compose.override.yml och gallra_cron.sh utanför git.
- Kommande: Lantmäteriets API:er uppdateras (fastighetsinformation, fastighetsgränser, kartbakgrund i stället för OpenStreetMap), och då skaffas en egen Lantmäteriet-nyckel för produktion. Vägar i situationsplanen från NVDB om de behövs.
