StartKlart — fortsättning i ny chatt (läge 2026-10-06 kväll)

ARBETSSÄTT (oförändrat, följ exakt)
- Jag kör aldrig terminalkommandon själv. Allt går via kompletta prompter till Claude Code som börjar med startraden: cd ~/startklart && claude --dangerously-skip-permissions
- Kort prompt + specifikationsfil på disk. Du skriver specen till /Users/max/StartKlart/output/spec/ (ny fil per session, skriv aldrig över en befintlig fil), kontrollerar filens storlek på min Mac och anger storleken i prompten så att Claude Code stoppar om den är en annan.
- Varje prompt har: Loggkrav: ja, Nyckelordskrav: ja, regler i korthet, beteckningar, ett Nyckelord-block, AVSLUTSRAPPORT, Rapportrad, och ett fortsättningsmeddelande att klistra in vid API Error.
- Nytt Claude Code-fönster per prompt. Högst 60 rader per Write eller Edit. All körning via bash scripts/k.sh. Två commits per session: kod, sedan 'docs: uppdatera CLAUDE.md och STATUS.md'.
- Deploy endast som egen prompt som jag godkänner genom att köra den. Kommandon som skriver mot produktion ska stå ordagrant i prompten. Testadress är exakt info@startklart.ai. Hemligheter skrivs aldrig ut och klistras aldrig in i chatt eller prompt.
- Efter varje rapport granskar du själv resultatfilerna i /Users/max/StartKlart/output/e2e_* (be om åtkomst till mappen /Users/max/StartKlart/output). Lita inte på rapporten. Jämför utseende mot skiss eller referensbild, inte bara innehåll.
- Svara extremt kort på svenska. Skriv alltid ut startraden och hela prompten, hänvisa aldrig till en tidigare prompt. Högst tre förslag, sist i svaret.

LÄGE
- Produktion (startklart.ai) kör 33a3a81. Lokalt, GitHub och servern är lika. Mejlleverans till kund är live (MEJL_AKTIV=1). Testutskick 2026-10-06 19:47 kom fram med bilagor.
- Fem kommuner: 0160 Täby, 0188 Norrtälje, 0115 Vallentuna, 0162 Danderyd, 0117 Österåker.
- Session 95 är förberedd. Spec: output/spec/95b_paket_guide_flygbild.md (7535 bytes). Färdig layoutmodul: output/spec/95b_guide/kundguide_layout.py (17536 bytes) med typsnitt i 95b_guide/fonts/ och referensbild 95b_guide/ref_sida1.png.
- Session 95 innehåller: Z2 handlingspaket.pdf tas bort ur eldstadsflödet (mejl, zip, resultatsida, guide). Z3 kundguiden ritas med layoutmodulen (Inter, runda stegsiffror, en sida). Z4 flygbilden fyller hela situationsplanen. Z5 utgåvans datum i resultatsidans undertext. Z6 riktiga körningar till output/e2e_95/. Ingen deploy.

NÄSTA STEG
1. Har jag kört session 95 bifogar jag rapporten. Granska då output/e2e_95/: guiderna för alla fem kommunerna (en sida, ser ut som ref_sida1.png), mejlet (inget handlingspaket, fält och filer lika med guiden), situationsplanen (flygbild i hela ramen), prestandadeklarationen (sha256 börjar på bfacc2c5). Stämmer allt: skriv deploy-prompten.
2. Har jag inte kört den: ge mig startraden och prompten för session 95 igen.

DEPLOY-MÖNSTER (som session 94)
- Förkontroll lokalt (HEAD = origin, inga nya migrationer eller miljövariabler) och på servern (HEAD före deploy ska vara 33a3a81).
- ssh root@89.167.47.25 'cd /opt/startklart && git pull && docker compose up -d --build'
- Hälsa: /health, scripts/migrate.py --dry-run, loggar, varumärkeslistan.
- Webbläsarkörning mot https://startklart.ai med exakt ett utskick till info@startklart.ai, resultat till output/e2e_prod_NN/.
- Återställning om /health inte svarar: git checkout <föregående HEAD> && docker compose up -d --build.
- Nödbroms för mejl: ssh root@89.167.47.25 "sed -i 's/^MEJL_AKTIV=1/MEJL_AKTIV=0/' /opt/startklart-secrets/mejl.env && cd /opt/startklart && docker compose up -d"
- Sist docs-commit och git pull på servern utan ombyggnad.

REGLER I PRODUKTEN SOM INTE FÅR BRYTAS
- Mejlets bilagor är exakt zip-filens medlemmar.
- Mejlets och guidens fält, filer och länk till e-tjänsten kommer ur samma funktioner. Tester ska falla om de går isär.
- Filnamn efter innehåll: 1_Situationsplan.pdf, 2_Planritning.pdf, 3_Prestandadeklaration_eldstad.pdf, 4_Kontrollplan.pdf.
- Nyaste utgåvan av prestandadeklarationen väljs (EN 16510 före EN 13229 och EN 13240).
- Kundens namn och e-post lagras inte. Loggen har bara maskerad adress.

KÄNDA RESTER
- Nedladdningslänken (reservvägen över 4,8 MB) är aldrig testad skarpt.
- /villkor är ett utkast som en jurist bör läsa.
- Hooken läser gamla rapportrader om en session fortsätter i samma fönster.
- Skarp webbläsarkörning i produktion finns bara för Täby.
- Tidslinjens fjärde punkt heter 'Slutbesked ansökan'. 'Sotarens kontroll' kan vara tydligare.
- När övergångstiden från EN 13229 till EN 16510 slutar i EU är inte bekräftat.
