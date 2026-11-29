# Session 110 — Deploy av token per process och flygbild över rutgräns, kontroll i fem kommuner, skarp körning för Österåker.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna B1–B7, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md och STATUS.md först. Hitta filer med grep.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning, ordagrant ur logs/k.log. Skriv aldrig en platshållare i stället för utdata.
- Ingen kod ändras i den här sessionen. Bara STATUS.md, CLAUDE.md och docs/ under B6.
- Mot servern, databasen och produktion körs bara de kommandon som står ordagrant i prompten, och bara under den beteckning de står vid. Tillåtet utöver dem: SELECT mot Neon, GET mot https://startklart.ai/health och scripts/e2e_prod.py utan --skicka.
- Exakt ett mejl skickas, i B5, till exakt info@startklart.ai. Misslyckas det görs inget nytt försök.
- En token, en nyckel eller en hemlighet skrivs aldrig ut, inte heller delar av den.
- Hittas ett fel under deploy eller körning: redovisa och föreslå. Rätta inte, och deploya inte om.
- Skriv orsaken till ett fel bara när utdata visar den. Annars: 'orsaken är inte fastställd'. Skriv 'OK' bara när det som skulle prövas faktiskt prövades.
- Kan en punkt inte göras: skriv EJ KÖRD med orsak. Hitta inte på utdata och byt inte ut punkten mot något annat.
- Commit och push görs utan fråga. Avsluta efter rapporten, utan frågor.

## Bakgrund (granskning av output/e2e_109/ efter session 109)
Godkänt: sökrutan från fyra hörn. Situationsplanen för MARUM 8:32 har flygbild över hela kartan (granskad), täckning 1,00 för alla fyra fastigheter med situationsplan.
Produktion kör 128ac36. Det som deployas nu: egen token per process (session 107), kommunvalet i e2e_prod.py (107), mosaik över rutgräns och förnyelse av token före rasterio.open (108), sökrutan från fyra hörn (109).
Contura 810 och 810 Classic rörs inte: beslut saknas.

## B1 — baslinje
bash scripts/k.sh --ny git status, git log --oneline -3 (HEAD ska vara 08449bc, annars STOPP). git diff --stat 2f348c7..HEAD för migrations/, requirements.txt, Dockerfile, .dockerignore, docker-compose.yml och startklart/config.py: finns en ny migration, ett nytt paket eller en ny miljövariabel: STOPP. Pytest-slutrad med lokal server igång.

## B2 — deploy
Kör de tre kommandona under B2 i prompten, i ordning. Visa serverns HEAD före och efter (efter ska vara 08449bc), /health (ska ge 200 med 'migrations: ok' inom två minuter, annars: visa de 60 sista loggraderna och STOPP), utdata från migrate.py --dry-run, och antalet rader med ERROR eller Traceback i loggen sedan starten.

## B3 — 401-vägen i containern
Kör diagnoskommandot under B3 i prompten. Spara utskriften i output/e2e_110/flygbild_401_prod.txt och visa den.
Godkänt: 'RESULTAT: BADA BILDERNA KOM', och loggraderna visar att token förnyades efter den ogiltiga.

## B4 — flygbilden i fem kommuner (inget mejl)
Fastigheterna står i config/testfastigheter.csv. scripts/e2e_prod.py mot https://startklart.ai utan --skicka, en körning per kommun, till output/e2e_prod_110/{kod}/: 0160, 0188, 0115, 0162, 0117.
Visa för varje: situationsplanens rad i zip.txt och Observera-raderna i resultatsida_text.txt. Läs sedan loggen för hela B4 med logg-kommandot under B4 i prompten, spara den i output/e2e_110/prod_logg_b4.txt och visa den.
Godkänt för en kommun: situationsplanen är över 300 000 bytes, varningen om flygbilden finns inte, och loggens rad '[ortofoto]' för körningen visar täckning 1.00. 0162 har ingen situationsplan och bedöms inte.
Redovisa också om loggraden '[token] fornyad' har scope med.
paket.zip ska ligga kvar i mapparna: bilderna granskas i chatten efteråt.

## B5 — skarp körning, Österåker
Görs bara om 0117 är godkänd i B4. Annars: EJ KÖRD med orsak.
Före körningen: visa med grep vilka mottagaradresser scripts/e2e_prod.py fyller i. Är någon inte exakt info@startklart.ai: STOPP.
Kör kommandot under B5 i prompten, en gång.
Visa: cat resultatsida_text.txt, cat mejl_bilagor.txt, cat zip.txt, raderna med 'saknas' i mejl_text.txt, svar.json utan personuppgifter (kopia_status och antal bilagor), raden i mejl_utskick för körningens run_id (status, maskerad mottagare, antal bilagor), knappens text efter utskicket och ls -la på mappen.

## B6 — dokumenten
Följ 'Dokumentregler' i CLAUDE.md. STATUS.md: session 110 överst. 'Nästa', punkt 2: lägg till Österåker (session 110) om B5 lyckades. 'Kända rester': ta bort raden om att session 107 inte är deployad, och skriv vad B3 och B4 visade om flygbilden i produktion. CLAUDE.md: raden 'Produktion kör commit ...' uppdateras med 08449bc och det B4 och B5 visade.
Commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Kör sedan kommandot under B6 i prompten, så att servern har samma commit som origin. Bilden byggs inte om.

## B7 — avslut
Var och en med egen utdata: python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py. Sedan python3 scripts/spegla_docs.py, cat output/docs/git_log.txt och lsof -ti:8000, som ska vara tom.
