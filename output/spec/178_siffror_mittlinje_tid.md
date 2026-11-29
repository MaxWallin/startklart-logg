# Session 178 — Bara siffror i fasadfälten, streckad mittlinje (nock) i planritningssteget, mätning av tiden för Handlingar

Max justeringar 2026-10-17 kväll: (1) det går att skriva bokstäver i vägghöjd, taklutning och nockhöjd, (2) rita en streckad mittlinje genom husets mitt i planritningen så att man inte råkar sätta skorstenen precis i nocken, (3) varför tar det lång tid att generera handlingar. Claudes beslut inom godkänd riktning. Körs på main. Ingen deploy (kräver Max), inga mejl, mot Neon bara SELECT. Den genererade planritningen (PDF) ändras INTE i den här sessionen — bara steget i webbläsaren.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under EI, EJ, EK, EL, EM, exakt de och inga andra.

## EI — baslinje
Hela sviten med bash scripts/k.sh. Förväntat 2220 passed 1 skipped. Skriv BASLINJE.

## EJ — bara siffror
- static/index.html + static/js/eldstad.js: fälten eld-vagghojd-m, eld-taklutning-grader, eld-nockhojd-m och eld-skorsten-over-nock-m tar bara emot siffror och ett decimaltecken (komma eller punkt, högst ett). Andra tecken tas bort direkt vid inmatning (även vid inklistring) utan att markören hoppar. Taklutning: bara heltal. inputmode='decimal' behålls (numeriskt tangentbord i mobil).
- Värden utanför reglagets gränser rättas till närmaste gräns när fältet lämnas (blur), som i dag för reglagen.
- Nytt Playwright-test (ny fil): skriv 'abc2,7x' → fältet visar '2,7'; klistra in '3..5' → '3.5' eller '3,5' (ett decimaltecken); taklutning '27,5' → '27'. Inget befintligt test ändras.
Nyckelord: inputmode.

## EK — streckad mittlinje i planritningssteget
- static/js/eldstad.js eldDrawCanvas (steg 3, där eldstaden placeras): rita en streckad linje genom husets mitt längs husets längsta axel — samma axel som startklart/generators/fasad_geometri.py använder för långsidan (_riktningar/valj_vyer). Räkna axeln i JS från samma byggnadspolygon som canvasen redan ritar (längsta sidan bestämmer riktningen, linjen går genom polygonens mittpunkt mellan de två långsidorna och slutar vid husets kanter). Liten etikett vid linjens ena ände: 'Nock (husets mitt)'. Grå färg, streckad, tunn; den får inte gå att klicka på och inte flytta eldstaden.
- Visa linjen bara när takformen är sadeltak eller valmat (eller ännu inte vald, eftersom sadeltak är standard); för pulpettak och platt tak visas ingen linje.
- Placeras eldstaden inom 0,3 m från linjen: visa under canvasen en neutral rad (inte röd) 'Skorstenen hamnar nära nocken. Flytta eldstaden en bit om skorstenen inte ska gå genom nocken.' Raden försvinner när eldstaden flyttas längre bort.
- Den genererade planritningen (PDF) och fasadritningen ändras inte.
- Nytt Playwright-test (ny fil, KUNDFLODE=1, Täby LAHÄLL 12:9): linjen ritas (kontrollera via en data-attribut eller en exponerad JS-variabel med linjens ändpunkter, inte pixlar), raden visas vid placering nära linjen och inte långt ifrån. Skärmbild output/e2e_178/steg3_mittlinje.png; öppna den med Read och beskriv.
Nyckelord: Nock (husets mitt).

## EL — tiden för Handlingar
- Mät lokalt (KUNDFLODE=1, Täby LAHÄLL 12:9, befintlig skorsten, sadeltak) vad POST /api/generate/eldstad gör och hur lång tid varje del tar: lägg tillfälliga time.perf_counter-mätningar i en kopia av anropet i ett nytt skript scripts/tid_178.py (ändra inte appens kod för att mäta; anropa samma funktioner som routen i samma ordning, eller använd cProfile på ett anrop via TestClient). Kör 3 gånger. Rapportera tabell: del (t.ex. Lantmäteriet fastighet, flygbild/ortofoto, situationsplan, planritning, fasadritning, DoP, kontrollplan, kundguide, zip, lagring R2, DB) — ms per körning och medel. Total tid.
- Ange de tre största tidstjuvarna och för var och en ett konkret förslag (t.ex. återanvända ortofoto-mosaiken från förhandsvisningen, parallellisera oberoende delar, cache per fastighet) med uppskattad vinst. Implementera inget.
Nyckelord: perf_counter.

## EM — svit och avslut
- Hela sviten: 2220 passed + nya, inga nya fel, inget befintligt test ändrat.
- Commit 1 (kod) och push, commit 2 'docs: uppdatera CLAUDE.md och STATUS.md' och push. STATUS.md: session 178 överst, ej deployad.
- spegla_docs.py. Servern stoppad. granska.py --session 178 sist, rapporten efter. Skriv ordet granska.
