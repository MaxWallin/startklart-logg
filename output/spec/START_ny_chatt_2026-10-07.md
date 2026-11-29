StartKlart — fortsättning i ny chatt (läge 2026-10-07 förmiddag)

ARBETSSÄTT (oförändrat, följ exakt)
- Jag kör aldrig terminalkommandon själv. Allt går via kompletta prompter till Claude Code som börjar med startraden: cd ~/startklart && claude --dangerously-skip-permissions
- Kort prompt + specifikationsfil på disk. Du skriver specen till /Users/max/StartKlart/output/spec/ (ny fil per session, skriv aldrig över en befintlig fil), kontrollerar filens storlek på min Mac och anger storleken i prompten så att Claude Code stoppar om den är en annan.
- Varje prompt har: Loggkrav: ja, Nyckelordskrav: ja, regler i korthet, beteckningar, ett Nyckelord-block, AVSLUTSRAPPORT, Rapportrad, och ett fortsättningsmeddelande att klistra in vid API Error.
- Nytt Claude Code-fönster per prompt. Högst 60 rader per Write eller Edit. All körning via bash scripts/k.sh. Två commits per session: kod, sedan 'docs: uppdatera CLAUDE.md och STATUS.md'.
- Deploy endast som egen prompt som jag godkänner genom att köra den. Kommandon som skriver mot produktion ska stå ordagrant i prompten. Testadress är exakt info@startklart.ai. Hemligheter skrivs aldrig ut och klistras aldrig in i chatt eller prompt.
- Efter varje rapport granskar du själv resultatfilerna i /Users/max/StartKlart/output/e2e_* (be om åtkomst till mapparna /Users/max/StartKlart/output och /Users/max/StartKlart/logs). Lita inte på rapporten. Jämför utseende mot skiss eller referensbild, inte bara innehåll.
- Tester som bevisar en rättning får inte bygga på påhittad data. Kräv att värdet läses ur sidan i en riktig körning och sparas som textfil.
- Svara extremt kort på svenska. Skriv alltid ut startraden och hela prompten, hänvisa aldrig till en tidigare prompt. Högst tre förslag, sist i svaret.
- Vid 'API Error: 401 ... OAuth access token has been revoked': skriv /login i Claude Code, logga in i webbläsaren och klistra sedan in prompten igen. Fortsättningsmeddelandet hjälper inte före inloggning.

LÄGE
- Produktion (startklart.ai) kör 3714356 sedan 2026-10-07 09:00. Lokalt, GitHub och servern är lika. Mejlleverans till kund är live (MEJL_AKTIV=1). Testutskick 2026-10-07 09:03 gick iväg med fem bilagor (status skickad).
- Fem kommuner: 0160 Täby, 0188 Norrtälje, 0115 Vallentuna, 0162 Danderyd, 0117 Österåker.
- Session 95, 95c och 96 är klara och granskade:
  - handlingspaket.pdf är borta ur eldstadsflödet (mejl, zip, resultatsida, guide). startklart/merge.py finns kvar för övriga flöden.
  - Kundguiden ritas med startklart/generators/kundguide_layout.py (Inter, en sida). Referens: output/spec/95b_guide/ref_sida1.png.
  - Flygbilden fyller hela situationsplanen (kartram_bounds).
  - Resultatsidan: räknaren räknar de numrerade handlingarna ('4 handlingar klara'), och raden för prestandadeklarationen visar 'Contura i8 · EN 16510 · 2025-10-15'.
- Granskade resultat: output/e2e_95/, output/e2e_95c/, output/e2e_prod_96/.

NÄSTA STEG (inget är påbörjat)
1. Produktregistret: raden för Contura i8 enligt EN 16510 saknar dop_nummer, så utgåvans datum läses ur PDF-filen vid varje körning. Importen bör skriva numret till registret för alla modeller.
2. Resultatsidan varnar 'Prestandadeklaration skorsten saknas', men mejlet och guiden nämner den inte. Ge varningen samma källa som bilagelistan.
3. Testpaketen för 0188, 0115, 0162 och 0117 har platshållare på 46 bytes som prestandadeklaration och fasadritning. Låt curl-flödet välja Contura i8 ur registret, och gör en skarp körning i produktion för minst en kommun till.

DEPLOY-MÖNSTER (som session 96)
- Förkontroll lokalt (HEAD = origin, inga nya migrationer eller miljövariabler) och på servern (HEAD före deploy ska vara 3714356).
- ssh root@89.167.47.25 'cd /opt/startklart && git pull && docker compose up -d --build'
- Hälsa: /health, scripts/migrate.py --dry-run, loggar, varumärkeslistan, typsnitten i containern.
- Webbläsarkörning mot https://startklart.ai med exakt ett utskick till info@startklart.ai, resultat till output/e2e_prod_NN/ (förlaga: scripts/e2e_prod_96.py).
- Återställning om /health inte svarar: git checkout <föregående HEAD> && docker compose up -d --build.
- Nödbroms för mejl: ssh root@89.167.47.25 "sed -i 's/^MEJL_AKTIV=1/MEJL_AKTIV=0/' /opt/startklart-secrets/mejl.env && cd /opt/startklart && docker compose up -d"
- Sist docs-commit och git pull på servern utan ombyggnad.

REGLER I PRODUKTEN SOM INTE FÅR BRYTAS
- Mejlets bilagor är exakt zip-filens medlemmar. Inget handlingspaket i eldstadsflödet.
- Mejlets och guidens fält, filer och länk till e-tjänsten kommer ur samma funktioner. Tester ska falla om de går isär.
- Filnamn efter innehåll: 1_Situationsplan.pdf, 2_Planritning.pdf, 3_Prestandadeklaration_eldstad.pdf, 4_Kontrollplan.pdf.
- Nyaste utgåvan av prestandadeklarationen väljs (EN 16510 före EN 13229 och EN 13240).
- Kundens namn och e-post lagras inte. Loggen har bara maskerad adress.
- kundguide_layout.py ändras inte av Claude Code. Ändringar i layouten görs och testas i chatten och kopieras in med cp.

KÄNDA RESTER
- Nedladdningslänken (reservvägen över 4,8 MB) är aldrig testad skarpt.
- /villkor är ett utkast som en jurist bör läsa.
- Hooken läser gamla rapportrader om en session fortsätter i samma fönster.
- Skarp webbläsarkörning i produktion finns bara för Täby.
- Tidslinjens fjärde punkt heter 'Slutbesked ansökan'. 'Sotarens kontroll' kan vara tydligare.
- När övergångstiden från EN 13229 till EN 16510 slutar i EU är inte bekräftat.
- På servern ligger docker-compose.yml, docker-compose.override.yml och gallra_cron.sh utanför git.
