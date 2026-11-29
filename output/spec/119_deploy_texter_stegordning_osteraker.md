# Session 119 — Deploy av session 117 och 118, kontroll i fem kommuner, skarp körning för Österåker.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna L1–L6, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md och STATUS.md först. Hitta filer med grep.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning, ordagrant ur logs/k.log. Skriv aldrig en platshållare i stället för utdata.
- Ingen kod ändras i den här sessionen. Bara STATUS.md, CLAUDE.md och docs/ under L5.
- Mot servern, databasen och produktion körs bara de kommandon som står ordagrant i prompten, och bara under den beteckning de står vid. Tillåtet utöver dem: SELECT mot Neon, GET mot https://startklart.ai och scripts/e2e_prod.py utan --skicka.
- Exakt ett mejl skickas, i L4, till exakt info@startklart.ai. Misslyckas det görs inget nytt försök.
- En token, en nyckel eller en hemlighet skrivs aldrig ut, inte heller delar av den.
- Installera ingenting. Sidantal och text ur en PDF tas med pypdf.
- Hittas ett fel under deploy eller körning: redovisa och föreslå. Rätta inte, och deploya inte om.
- Varje kommando som faller redovisas med sin utdata, även när ett nytt försök lyckas.
- Skriv orsaken till ett fel bara när utdata visar den. Annars: 'orsaken är inte fastställd'. Skriv 'OK' bara när det som skulle prövas faktiskt prövades. En punkt som bara delvis är gjord är AVVIKELSE, inte OK.
- Kan en punkt inte göras: skriv EJ KÖRD med orsak. Hitta inte på utdata och byt inte ut punkten mot något annat.
- Commit och push görs utan fråga. Avsluta efter rapporten, utan frågor.

## Bakgrund (granskning av output/e2e_118/ och logs/k.log efter session 118)
Godkänt: guiderna för 0115, 0117 och 0162 har stegen i e-tjänstens ordning, 0117 och 0162 har steget för sidan Typ av ansökan/anmälan, åtgärdens namn kommer ur eldstad_text, hjälptexten vid meddelandet är rätt, alla guider är en sida, sviten gav 1811 passed och 1 skipped.
Inte redovisat i rapporten, men synligt i loggen: första körningen av e2e_prod.py för 0115 föll (fältet #eld-kund-namn syntes inte) och gjordes om, och testet för 0188 föll en gång innan det ändrades.
Servern står på c06acbe och kör koden från db35771. Det som deployas nu: session 117 (texterna i guiden och mejlet, pilotrutan, underrubriken, villkorstexten en gång, startsida.png i e2e_prod.py) och session 118 (stegordningen, åtgärdens namn, hjälptexten). Ingen migration och ingen ny miljövariabel.

## L1 — baslinje
bash scripts/k.sh --ny git status, git log --oneline -3 (HEAD ska vara e767a0f, annars STOPP). git diff --stat c06acbe..HEAD för migrations/, requirements.txt, Dockerfile, .dockerignore, docker-compose.yml och startklart/config.py: finns en ny migration, ett nytt paket eller en ny miljövariabel: STOPP. Pytest-slutrad med lokal server igång: faller något test är det STOPP, och ingenting mer görs utom L6.

## L2 — deploy
Kör de tre kommandona under L2 i prompten, i ordning. Visa serverns HEAD före (c06acbe) och efter (ska vara e767a0f), /health (ska ge 200 med 'migrations: ok' inom två minuter, annars: visa de 60 sista loggraderna och STOPP), utdata från migrate.py --dry-run, och antalet rader med ERROR eller Traceback i loggen sedan starten.

## L3 — kontroll i fem kommuner (inget mejl)
a) GET https://startklart.ai/ till output/e2e_prod_119/startsida.html. Visa med grep -c att texten 'Under piloten skickar kunden själv in anmälan till kommunen' finns en gång.
b) scripts/e2e_prod.py mot https://startklart.ai utan --skicka, en körning per kommun, till output/e2e_prod_119/{kod}/: 0160 LAHÄLL 12:9, 0188 MARUM 8:32, 0115 HACKSTA 1:14, 0117 MARGRETELUND 13:4, 0162 MENJA 6. Fastigheterna står i config/testfastigheter.csv.
c) Visa för varje kommun: antal sidor i kundguide.pdf, guidens stegrubriker i ordning (pypdf), grep -c på 'kundguide.pdf först' och på 'SÅ HÄR GÖR DU' i mejl_fulltext.txt, situationsplanens rad i zip.txt och Observera-raderna i resultatsida_text.txt.
Godkänt för en kommun: guiden är en sida, sökanderollen står efter 'Ladda upp handlingar', mejlet har 'kundguide.pdf först' en gång och 'SÅ HÄR GÖR DU' noll gånger, situationsplanen är över 300 000 bytes och varningen om flygbilden finns inte. I 0115, 0117 och 0162 ska 'Sök fastighet' stå före 'Välj åtgärd'. 0162 har ingen situationsplan och bedöms inte på den.
paket.zip, kundguide.pdf och bilderna ska ligga kvar i mapparna: de granskas i chatten efteråt.

## L4 — skarp körning, Österåker
Görs bara om 0117 är godkänd i L3. Annars: EJ KÖRD med orsak.
Före körningen: visa med grep vilka mottagaradresser scripts/e2e_prod.py fyller i. Är någon inte exakt info@startklart.ai: STOPP.
Kör kommandot under L4 i prompten, en gång.
Visa: cat resultatsida_text.txt, cat zip.txt, cat mejl_bilagor.txt, raden MEJLTEXT_LIKA, hela mejl_skickad_text.txt, diff mejl_fulltext.txt mejl_skickad_text.txt, svar.json utan personuppgifter (kopia_status och antal bilagor), raden i mejl_utskick för körningens run_id (status, maskerad mottagare), knappens text efter utskicket och ls -la på mappen.
Godkänt: MEJLTEXT_LIKA: ja, kopia_status skickad, situationsplanen över 300 000 bytes och ingen varning om flygbilden.

## L5 — dokumenten
Följ 'Dokumentregler' i CLAUDE.md. STATUS.md: session 119 överst, med vad L3 och L4 visade. Under Nästa tas 'Deploy av session 117 och 118' bort. CLAUDE.md: raden 'Produktion kör commit ...' uppdateras med e767a0f och det L3 och L4 visade.
Commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Kör sedan kommandot under L5 i prompten, så att servern har samma commit som origin. Bilden byggs inte om.

## L6 — avslut
Var och en med egen utdata: python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py. Sedan python3 scripts/gallra_lokalt.py --radera, python3 scripts/spegla_docs.py, cat output/docs/git_log.txt och lsof -ti:8000, som ska vara tom.
