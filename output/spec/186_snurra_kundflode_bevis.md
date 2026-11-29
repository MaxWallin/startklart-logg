# Session 186 — Bevis för snurran vid Handlingar i kundflödet (KUNDFLODE=1)

Granskning av 185: skärmbilden output/e2e_185/generera_snurra.png visar steg 1 i montörsflödet (KUNDFLODE=0) utan synlig snurra, och testet anropar eldGenerate direkt. Max ser kundflödet. Inom gränsen (tester): visa att snurran syns på den knapp kunden trycker på. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under FR, FS, FT, exakt de och inga andra.

## FR — baslinje
Baslinje enligt CLAUDE.md. HEAD ska vara 8b015a2 = origin/main, annars STOPP. Visa med grep i static/js/eldstad.js och static/index.html vilken knapp i kundflödet (KUNDFLODE=1) som startar POST /api/generate/eldstad (fasadsteget, eld-btn-fasad-next) och var .spin läggs in. Skriv BASLINJE.

## FS — Playwright-test i kundflödet
- Nytt test (ny fil tests/test_handlingar_spinner_kundflode_186.py), lokal server med KUNDFLODE=1, Täby LAHÄLL 12:9, befintlig skorsten, sadeltak, standardvärden. Gå igenom stegen som en kund (klicka knapparna, anropa inte eldGenerate direkt). page.route fördröjer POST /api/generate/eldstad 3 s.
- Under väntan: knappen kunden tryckte på har ett synligt element med klassen spin (is_visible) och är disabled. Skärmbild output/e2e_186/kund_snurra.png tas under väntan med knappen inom bilden (scroll_into_view_if_needed). Efter svaret: spin borta, sista sidan visar handlingarna.
- Visar testet att snurran inte syns i kundflödet: rätta static/js/eldstad.js (samma .spin-klass, ingen ny animation) och redovisa ändringen. Inga befintliga tester ändras.
- Öppna kund_snurra.png med Read och beskriv exakt vad som syns på knappen.
Nyckelord: kund_snurra.png.

## FT — svit och avslut
- Hela sviten: 2247 passed + nya, 1 skipped, inga ändrade tester.
- Commit och push ('test(session186): snurran i kundflodet'), sedan 'docs: uppdatera CLAUDE.md och STATUS.md' och push. STATUS.md: rubriken '## ⏳ Session 186 (2026-10-18) — ...' överst, ej deployad, 'Senast uppdaterad: 2026-10-18 (session 186)'; test_docs_storlek ska passera.
- spegla_docs.py. Servern stoppad. granska.py --session 186 --bas 8b015a2 sist, rapporten efter. HEAD för VPS hämtas INTE med ssh; skriv 'VPS: ej kontrollerad (inga serverkommandon)'. Skriv ordet granska.
