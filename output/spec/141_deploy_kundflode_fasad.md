# Session 141 — Deploy av session 120–140 till produktion med KUNDFLODE=1, kontroll i fem kommuner. Godkänd av Max i chatten 2026-10-14.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna AH1–AH6, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md och STATUS.md först. Hitta filer med grep.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning, ordagrant ur logs/k.log. Skriv aldrig en platshållare i stället för utdata.
- Ingen kod ändras i den här sessionen. Bara STATUS.md, CLAUDE.md och docs/ under AH5.
- Mot servern, databasen och produktion körs bara de kommandon som står ordagrant i prompten, och bara under den beteckning de står vid. Tillåtet utöver dem: SELECT mot Neon, GET mot https://startklart.ai och scripts/e2e_prod.py utan --skicka.
- Inga mejl skickas i den här sessionen.
- En token, en nyckel eller en hemlighet skrivs aldrig ut, inte heller delar av den. Innehållet i /opt/startklart-secrets/ visas aldrig; visa bara nyckelnamn.
- Hittas ett fel under deploy eller kontroll: redovisa och föreslå. Rätta inte, och deploya inte om. Svarar /health inte inom två minuter efter AH2: kör återställningen under AH2 i prompten och STOPP.
- Varje kommando som faller redovisas med sin utdata, även när ett nytt försök lyckas.
- Skriv orsaken till ett fel bara när utdata visar den. Annars: 'orsaken är inte fastställd'. Status OK bara när det som skulle prövas faktiskt prövades; skrivs exakt 'Status: OK'. Delvis gjort är AVVIKELSE.
- En skärmbild är bevis först när du har öppnat den med Read och beskrivit vad den visar.
- Commit och push görs utan fråga. Avsluta efter rapporten, utan frågor.

## Bakgrund
Produktion kör e767a0f (session 119); servern står på e0afc27. Det som deployas: session 120–140, främst kundflödet (KUNDFLODE=1: kunden gör allt själv, sista sidan är nedladdning, mejlsteget av), fasadritningen som StartKlart ritar (fälten i steg 2 med bildkort), pilotrutan med Max text, kommunnamn, spärrar och verktyg. Max beslut 2026-10-12: piloten körs med KUNDFLODE=1. Max godkände deployen i chatten 2026-10-14.
Ny miljövariabel i produktion: KUNDFLODE=1 (läggs i /opt/startklart-secrets/mejl.env, som redan läses av containern).

## AH1 — förkontroll
bash scripts/k.sh --ny git status och git log --oneline -3 (HEAD ska börja med f6c69ba och vara lika med origin/main, annars STOPP). git diff --stat e767a0f..HEAD -- migrations/ requirements.txt Dockerfile .dockerignore docker-compose.yml startklart/config.py. En ny migration: STOPP. Nya paket i requirements.txt: visa raderna (inte STOPP; bilden byggs om). Ny miljövariabel i config.py utöver KUNDFLODE: visa den och STOPP. Starta servern i standardmiljö och kör hela sviten: faller något test är det STOPP, och ingenting mer görs utom AH6.

## AH2 — deploy
Kör kommandona under AH2 i prompten, i ordning. Visa serverns HEAD före (e0afc27) och efter (f6c69ba), nyckelnamnen i mejl.env (inte värdena) efter tillägget, /health (200 med 'migrations: ok' inom två minuter), utdata från migrate.py --dry-run, GET /api/mejl/status (ska visa kundflode true), och antalet rader med ERROR eller Traceback i loggen sedan starten. Inter-typsnitten och static/img/takform/*.svg ska finnas i containern (ls i containern).

## AH3 — kontroll i fem kommuner (inget mejl)
scripts/e2e_prod.py mot https://startklart.ai utan --skicka, en körning per kommun, rokkanal befintlig, kundflödet med sadeltak, vägg 2,6, lutning 27, skorsten över nock 1,0, till output/e2e_prod_141/{kod}/: 0160 LAHÄLL 12:9, 0188 MARUM 8:32, 0115 HACKSTA 1:14, 0117 MARGRETELUND 13:4, 0162 MENJA 6. Har e2e_prod.py inget stöd för fasadfälten: använd det stöd e2e_136/e2e_138 har (samma fält, --bas https://startklart.ai), inget nytt skript.
Spara per kommun: steg1.png, steg2.png, sista_sidan.png (med handlingarna laddade), resultatsida_text.txt, zip.txt, kundguide.pdf och fasadritningen ur zip.
Visa för varje kommun: att pilotrutans text finns på steg 1 och sista sidan (hela strängen), zip.txt, att N_Fasadritning.pdf finns, kommunraden ur fasadritningen (pypdf), antal sidor i kundguide.pdf, och resultatsidans Observera-rader. Öppna steg2.png och sista_sidan.png för 0160 och 0162 med Read och beskriv dem.
Godkänt för en kommun: pilotrutan finns, fasadritningen finns i zip, guiden är en sida, sista sidan visar handlingarna.

## AH4 — montörsflödet stängt
GET https://startklart.ai/ och visa att sidan laddar kundflödet (pilotrutans text finns, underrubriken säger 'din anmälan'). POST /api/mejl/forhandsvisa utan data ska ge 404 (KUNDFLODE=1).

## AH5 — dokumenten
Följ 'Dokumentregler' i CLAUDE.md. STATUS.md: session 141 överst med vad AH2–AH4 visade. CLAUDE.md: raden 'Produktion kör commit ...' uppdateras med f6c69ba, KUNDFLODE=1 i produktion och vad AH3 visade; nödbromsen för KUNDFLODE (raden under AH5 i prompten) läggs in under Deploy. Commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Kör sedan kommandot under AH5 i prompten, så att servern har samma commit som origin. Bilden byggs inte om.

## AH6 — avslut
Var och en med egen utdata: python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py, python3 scripts/spegla_docs.py, cat output/docs/git_log.txt, bash scripts/server.sh status (stoppad). Sist: python3 scripts/granska.py --session 141 --bas f6c69ba. Skriv därefter rapporten.
