# Session 113 — Deploy, dölj Contura 810 Classic, nummer för Contura 810, skarp körning för Täby med jämförd mejltext.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna E1–E7, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md och STATUS.md först. Hitta filer med grep.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning, ordagrant ur logs/k.log. Skriv aldrig en platshållare i stället för utdata.
- Ingen kod ändras i den här sessionen. Bara STATUS.md, CLAUDE.md och docs/ under E6.
- Mot servern, databasen och produktion körs bara de kommandon som står ordagrant i prompten, och bara under den beteckning de står vid. Tillåtet utöver dem: SELECT mot Neon, GET mot https://startklart.ai, och skripten utan --apply och utan --skicka.
- Exakt ett mejl skickas, i E5, till exakt info@startklart.ai. Misslyckas det görs inget nytt försök.
- En token, en nyckel eller en hemlighet skrivs aldrig ut, inte heller delar av den.
- Hittas ett fel under deploy eller körning: redovisa och föreslå. Rätta inte, och deploya inte om.
- Skriv 'OK' bara när det som skulle prövas faktiskt prövades.
- Kan en punkt inte göras: skriv EJ KÖRD med orsak. Hitta inte på utdata och byt inte ut punkten mot något annat.
- Commit och push görs utan fråga. Avsluta efter rapporten, utan frågor.

## Bakgrund (granskning efter session 112)
Godkänt: döljandet av produkter (specs.dold, filter på sex ställen, skriptet dolj_produkt.py), text_plain i förhandsvisning och utskick, e2e_prod.py utan rekonstruktion. Mejltexten för Täby är granskad och rätt.
Brist: testerna för listorna kontrollerar SQL-texten, inte att en dold produkt försvinner ur ett riktigt svar. E3 prövar det mot produktion.
Produktion kör 08449bc. Det som deployas nu: e2e_prod.py-ändringarna (111) och döljandet och text_plain (112).

## E1 — baslinje
bash scripts/k.sh --ny git status, git log --oneline -3 (HEAD ska vara db35771, annars STOPP). git diff --stat f3567eb..HEAD för migrations/, requirements.txt, Dockerfile, .dockerignore, docker-compose.yml och startklart/config.py: finns en ny migration, ett nytt paket eller en ny miljövariabel: STOPP. Pytest-slutrad med lokal server igång.

## E2 — deploy
Kör de tre kommandona under E2 i prompten, i ordning. Visa serverns HEAD före och efter (efter ska vara db35771), /health (ska ge 200 med 'migrations: ok' inom två minuter, annars: visa de 60 sista loggraderna och STOPP), utdata från migrate.py --dry-run, och antalet rader med ERROR eller Traceback i loggen sedan starten.

## E3 — dölj Contura 810 Classic
a) GET https://startklart.ai/api/produkter/eldstad/modeller?varumarke=Contura till output/e2e_113/modeller_fore.json. Visa raderna för 810 och 810 Classic.
b) Kör scripts/dolj_produkt.py med samma argument som i prompten men utan --apply och --bekrafta. Visa utdata.
c) Kör kommandot under E3 i prompten. Visa hela utdata.
d) SELECT specs->'dold' för 2d7d7e82-65c4-4f25-adaa-a3485bba0ef1.
e) Samma GET som i a till output/e2e_113/modeller_efter.json. Godkänt: 810 Classic finns inte, 810 finns kvar. Visa skillnaden mellan filerna.

## E4 — nummer för Contura 810
a) python3 scripts/backfill_dop_nummer.py utan flaggor till output/e2e_113/dop_nummer_forslag.csv. Förväntat: exakt en FORSLAG, produkt_id 6933380c-e10c-4f87-84c7-4710fedbab09 med C810-CPR-251015, och N=1. Är det något annat: visa det och STOPP för E4.
b) Kör kommandot under E4 i prompten. Visa hela utdata.
c) SELECT specs->>'dop_nummer' för 6933380c-e10c-4f87-84c7-4710fedbab09. Kör backfill utan flaggor igen (förväntat 0 FORSLAG) och python3 scripts/kontrollera_integritet.py. Visa slutraderna.

## E5 — skarp körning, Täby
Före körningen: visa med grep vilka mottagaradresser scripts/e2e_prod.py fyller i. Är någon inte exakt info@startklart.ai: STOPP.
Kör kommandot under E5 i prompten, en gång.
Visa: cat resultatsida_text.txt, cat zip.txt, cat mejl_bilagor.txt, raden MEJLTEXT_LIKA, hela mejl_skickad_text.txt, diff mejl_fulltext.txt mejl_skickad_text.txt, svar.json utan personuppgifter (kopia_status och antal bilagor), raden i mejl_utskick för körningens run_id (status, maskerad mottagare, antal bilagor), knappens text efter utskicket och ls -la på mappen.
Godkänt: MEJLTEXT_LIKA: ja, kopia_status skickad, situationsplanen över 300 000 bytes och ingen varning om flygbilden.

## E6 — dokumenten
Följ 'Dokumentregler' i CLAUDE.md. STATUS.md: session 113 överst, och vad E3, E4 och E5 visade. CLAUDE.md: raden 'Produktion kör commit ...' uppdateras med db35771 och det E5 visade.
Commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Kör sedan kommandot under E6 i prompten, så att servern har samma commit som origin. Bilden byggs inte om.

## E7 — avslut
Var och en med egen utdata: python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py. Sedan python3 scripts/spegla_docs.py, cat output/docs/git_log.txt och lsof -ti:8000, som ska vara tom.
