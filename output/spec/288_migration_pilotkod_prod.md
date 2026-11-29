# Session 288 — Deploy av data: migration 005_pilotkod i produktionens databas + pilotkoderna eldanorrtälje och e2e, kontroll med och utan kod. Ingen kodändring.

Bakgrund: deploy 287 lade ut pilotspärren (servern 1d43dc5) men migrationen 005_pilotkod.sql kördes inte — servern kör inte migrationer vid start (/health visar "migrations":["005_pilotkod.sql"], pilotkod.py --skriv gav 'relation "pilotkod" does not exist', POST /api/pilot/kod ger 500). startklart.ai är därmed stängd för alla, även med kod. Max har godkänt rättningen i chatten 2026-10-26.

Lokala Macen pratar med produktionens databas (Neon) via den vanliga konfigurationen (samma som pilotkod.py i 287). Ingen ssh behövs.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under VR, VS, VT, VU, exakt de och inga andra.

## Regler
- Läs CLAUDE.md, STATUS.md och output/korningar/287/rapport.md först. All körning via bash scripts/k.sh. Ingen kod ändras. Inga kommandon mot servern (ingen ssh).
- Mot databasen bara kommandona i prompten, ordagrant, vid sin beteckning, plus SELECT. Mot produktionssidan bara GET, POST /api/pilot/kod och Playwright genom webbgränssnittet (args=['--no-proxy-server'] via scripts/pw_prod.py). Stäng aldrig av TLS-verifiering.
- Hemligheter och pilotkoder skrivs aldrig ut (e2e-koden läses bara ur lokal_hemligt/pilotkod_e2e.txt inne i kommandon; filens innehåll visas aldrig). eldanorrtälje får nämnas.
- Fel: redovisa, rätta inte, kör inte om. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Inga mejl. Använd aldrig ScheduleWakeup eller Monitor. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga (bara STATUS.md/docs). Avsluta utan frågor.

## VR — förkontroll
Kräv output/ko/287/KLAR eller AVBRUTEN (inte PAGAR). git switch main, git pull --ff-only, HEAD = origin/main (visa). Kör migrate.py --dry-run (prompten) — förväntat exakt '005_pilotkod.sql' okörd; något annat: STOPP. Visa GET https://startklart.ai/health. Nyckelord: BASLINJE.

## VS — migration och koder
Kör prompten under VS i ordning: migrate.py (kör), migrate.py --dry-run (inga okörda), pilotkod.py för eldanorrtälje och e2e (torr, skriv), lista. Visa GET /health igen (migrations ok eller tom lista). Nyckelord: migrations.

## VT — kontroll i produktion
1. Utan cookie: POST /api/generate/eldstad {} → 401 {pilot: 'kod_kravs'}; GET / 200 med pilotrutan och korten.
2. POST /api/pilot/kod med fel kod → 401; med e2e-koden (ur fil) → 200 och cookie sk_pilot (visa bara cookiens namn).
3. POST /api/pilot/kod med 'Elda Norrtalje' (normalisering) → 200.
4. Kör python3 -m scripts.chrome_preflight; om OK: Playwright dator + iPhone 390x844: kodrutan, skriv eldanorrtälje, Fortsätt → rutan försvinner, Eldstad-kortet öppnar flödet (output/e2e_prod_288/eldanorrtalje_dator.png, _iphone.png; öppna med Read och beskriv). Faller preflighten: vänta 5 min och försök igen, högst 4 gånger; därefter AVVIKELSE och bara punkt 1-3.
5. e2e 0160 med kod via output/e2e_prod_288/kor.py som output/e2e_prod_283/kor.py (samma flaggor) om preflighten är OK.
Nyckelord: eldanorrtälje.

## VU — avslut
STATUS.md: '## Session 288 (2026-10-26) — ...' överst + 'Senast uppdaterad: 2026-10-26 (session 288)' i samma commit, 287 markeras 'migration körd i 288'. Commit 'docs: session 288 migration pilotkod' + push. spegla_docs.py. granska.py --session 288 --bas <HEAD från VR> sist, rapporten efter, även till output/korningar/288/rapport.md. VPS: ej kontrollerad (ingen ssh). Nyckelord: granska.
