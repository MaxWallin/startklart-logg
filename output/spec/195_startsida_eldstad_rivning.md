# Session 195 — Startsidan: Eldstad och Rivning som huvudkategorier, övriga blurrade 'Kommer snart'

Max beslut 2026-10-19: det ska vara tydligt för pilotfirmorna vilka åtgärder som går att göra. Eldstad och Rivning visas som två stora kort överst på startsidan (sida vid sida på dator, under varandra i mobil). Alla andra kategorier/åtgärder visas under dem, blurrade, med etiketten 'Kommer snart', och går inte att klicka eller nå med tangentbord. Ingen deploy (deploy kräver Max i chatten). Inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT.

Arbete på main (dagtidsfrontend). Grenen natt/2026-10-19b från session 194 rörs inte.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under HD, HE, HF, HG, exakt de och inga andra.

## HD — baslinje
git switch main. HEAD ska vara cc15d58 = origin/main och arbetskatalogen ren, annars STOPP. Baslinje enligt CLAUDE.md. Visa med grep var startsidans rutnät byggs (static/index.html #cat-grid / #view-cats och den JS som fyller det), vilka kategorier och åtgärder som finns, och hur man i dag når eldstadsflödet (view-eldstad) och rivningsflödet (view-rivning) från startsidan. Skriv BASLINJE.

## HE — två huvudkort och blurrade övriga
- Överst under hero: två stora kort 'Eldstad' (öppnar eldstadsflödet direkt, samma ingång som i dag i kundflödet KUNDFLODE=1) och 'Rivning' (öppnar rivningsflödet direkt). Rubrik ovanför: 'Tillgängligt i piloten'. Korten har en kort undertext tagen ur flödenas befintliga underrubriker (inga nya sakpåståenden).
- Under: rubrik 'Kommer snart' och övriga kategorier/åtgärder i nuvarande rutnät, med CSS filter blur (ca 2px) + nedtonad opacitet, pointer-events none, aria-disabled='true', tabindex='-1', ingen onclick, och en liten etikett 'Kommer snart' på varje ruta (etiketten själv inte blurrad).
- Direktlänkar/hash till de blurrade vyerna ska inte heller öppna dem från startsidan; finns djuplänkar dit: visa startsidan i stället.
- Pilotrutan (#pilot-info) och övrig text oförändrade. Montörsflödet (KUNDFLODE=0): samma startsida (Eldstad + Rivning aktiva) om inte koden har en separat startsida för montörer — redovisa vilket.
- kundguide_layout.py, handlingar, POST-data, data/byggr/*.json oförändrade. CSS i static/css/main.css, cache-busting (?v=) uppdateras i index.html.
Nyckelord: Kommer snart.

## HF — tester och skärmbilder
- Ny testfil tests/test_startsida_195.py (Playwright, lokal server, KUNDFLODE=1): två aktiva kort finns och öppnar view-eldstad respektive view-rivning; varje övrig ruta har aria-disabled='true', klick ändrar inte vy, Tab-ordningen når inte de blurrade rutorna; etiketten 'Kommer snart' finns på varje blurrad ruta.
- Skärmbilder output/e2e_195/start_dator.png (1280 bred) och start_mobil.png (390 bred). Öppna båda med Read och beskriv vad som syns (kortens text, blurren, etiketterna).
- Kontrollera att rivningsflödet går att klicka igenom till sista steget lokalt för Täby LAHÄLL 12:9 utan fel i konsolen; redovisa om något steg inte fungerar (rätta inte rivningsflödet i denna session, rapportera).
Nyckelord: start_mobil.png.

## HG — svit och avslut
- Hela sviten: alla befintliga tester gröna + nya, 1 skipped, inga ändrade tester. Ändras ett befintligt test av den nya startsidan: STOPP, rapportera vilket.
- Commit 'feat(session195): startsidan visar Eldstad och Rivning, ovriga kommer snart' och push av main. Sedan 'docs: uppdatera CLAUDE.md och STATUS.md' och push. STATUS.md: '## ⏳ Session 195 (2026-10-19) — ... (ej deployad)' överst, 'Senast uppdaterad: 2026-10-19 (session 195)'; test_docs_storlek passerar.
- spegla_docs.py. Servern stoppad. granska.py --session 195 --bas cc15d58 sist, rapporten efter. VPS: ej kontrollerad (inga serverkommandon). Skriv ordet granska.
