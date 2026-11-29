# Session 176 — Rättning: 'Databasen svarar inte' (503) på Handlingar efter att Neon stängt en vilande anslutning

Rättning av fel som Max fick i produktionen 2026-10-17 (iPhone). Claudes beslut inom gränsen (rättning av fel). Körs på main. Ingen deploy (deploy kräver Max godkännande i chatten), inga mejl, mot Neon bara SELECT.

Bakgrund (session 175, output/korningar/175/rapport.md): kl 12:01:41 UTC loggade servern 'psycopg.pool - discarding closed connection' och direkt efter 'POST /api/generate/eldstad 503'. Neon stänger vilande anslutningar; poolen lämnar ut en död anslutning, första SELECT faller, och /api/generate/eldstad (startklart/routes/eldstad.py, _db_query med timeout=READ_TIMEOUT, rad ca 400–480) har ingen retry → _db_503(). startklart/routes/produkter.py har redan mönstret 'DB-fel pa forsta forsok, provar en gang till' och klarade samma händelse kl 11:49:16.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under DY, DZ, EA, EB, exakt de och inga andra.

## DY — baslinje
Hela sviten med bash scripts/k.sh. Förväntat 2215 passed 1 skipped. Skriv BASLINJE.

## DZ — retry och pool
- startklart/db.py: lägg retry en gång i query() (eller _run_query) när första försöket ger psycopg.OperationalError/InterfaceError eller en stängd anslutning: logga 'DB-fel pa forsta forsok, provar en gang till', hämta ny anslutning ur poolen och kör om. Bara läsfrågor (SELECT) får köras om automatiskt; skrivningar i transaction() rörs inte.
- ConnectionPool: max_idle=60 och max_lifetime=300 (sekunder), samt kwargs keepalives=1, keepalives_idle=30, keepalives_interval=10, keepalives_count=3 utöver befintlig connect_timeout. min_size=0 och max_size=5 oförändrade.
- Om produkter.py har en egen retry som nu blir dubbel: låt den vara (ändra inte fungerande kod), men nämn det i rapporten.
- Ny testfil tests/test_db_retry.py: (1) query() lyckas när första anslutningen kastar OperationalError och andra fungerar (mock/fake pool, ingen riktig Neon), loggraden finns; (2) två fel i rad ger DatabaseUnavailable; (3) poolen skapas med max_idle=60, max_lifetime=300 och keepalives i kwargs. Neon-vakten och befintliga tester ändras inte.
Nyckelord: max_idle.

## EA — klienten
- static/js/eldstad.js eldGenerate: om fetch mot /api/generate/eldstad kastar TypeError (nätverksfel, Safari 'Load failed') eller svarar 503: vänta 2 s och försök en gång till automatiskt med samma FormData innan felet visas. Knappen förblir avstängd under hela tiden (den är redan disabled). Visa under väntan texten 'Det tar lite längre tid än vanligt …' i knappen. Ändra inget annat i flödet. kundguide_layout.py och montörsflödet oförändrade.
- Felmeddelandet vid nätverksfel blir på svenska: 'Kunde inte nå servern. Kontrollera uppkopplingen och tryck Handlingar igen.' i stället för 'Fel: Load failed'.
- Nytt Playwright-test (ny fil) mot lokal server: route som låter första POST /api/generate/eldstad svara 503 och andra 200 → sista sidan nås; route som avbryter (abort) två gånger → det svenska felmeddelandet visas. Inget befintligt test ändras.
Nyckelord: Kunde inte nå servern.

## EB — svit och avslut
- Hela sviten: 2215 passed + nya, inga nya fel, inget befintligt test ändrat.
- Kör scripts/e2e_167.py lokalt (KUNDFLODE=1, Täby) och visa att Handlingar nås.
- Commit 1 (kod) och push, commit 2 'docs: uppdatera CLAUDE.md och STATUS.md' och push. STATUS.md: session 176 överst, ej deployad.
- spegla_docs.py. Servern stoppad. granska.py --session 176 sist, rapporten efter. Skriv ordet granska.
