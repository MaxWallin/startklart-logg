# Session 179 — Snabbare Handlingar: cache per fastighet, parallella Lantmäteri-anrop, förvärmning

Godkänt av Max i chatten 2026-10-17 kl 17:45 ('Jag godkänner förslagen') efter mätningen i session 178 (output/e2e_178/tid.txt): POST /api/generate/eldstad tar lokalt 5,4–7,9 s (produktion ca 10 s). Största delar: ortofoto 1,8 s (3,1 s kall), lm_granspunkter 0,7 s, lm_byggnader_within 0,46 s, lm_byggnader_near 0,45 s, lm_fastighet_sok 0,25 s (Lantmäteriet totalt ca 1,9 s i följd), situationsplan_png 1,06 s, situationsplan_pdf 0,41 s. Körs på main efter 178. Ingen deploy (kräver Max), inga mejl, mot Neon bara SELECT.

Mål: samma handlingar byte för byte där det går (PDF-metadata som datum får skilja), men POST /api/generate/eldstad under 3 s när kunden redan varit i steg 3–4, och under 5 s kallt.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under EN, EO, EP, EQ, ER, exakt de och inga andra.

## EN — baslinje
Hela sviten med bash scripts/k.sh. Förväntat lika med efter 178 (2220 + 178:s nya, 1 skipped). Skriv BASLINJE. Kör scripts/tid_178.py 3 gånger och spara som output/e2e_179/tid_fore.txt.

## EO — cache per fastighet
- Ny modul (t.ex. startklart/cache_fastighet.py): trådsäker cache i processens minne (dict + lock), nyckel = (kommun_kod, fastighetsbeteckning eller bbox avrundad till hela meter, vad), tid att leva 30 min, högst 50 poster (äldsta ut först). Inga personuppgifter i nyckeln eller värdet, inget skrivs till disk eller DB.
- Cacha: Lantmäterisvaren (fastighet, gränspunkter, byggnader within/near) och den färdiga ortofoto-mosaiken (numpy-array + transform) för situationsplanens utsnitt. Fel och tomma svar cachas inte.
- Token-hantering (TokenManager) ändras inte; cachen ligger ovanför anropen.
- Tester (ny fil): träff och miss, TTL (med injicerad klocka), maxstorlek, att fel inte cachas, att två trådar samtidigt inte kraschar.
Nyckelord: cache_fastighet.

## EP — parallella anrop och förvärmning
- I /api/generate/eldstad: kör de oberoende Lantmäteri-anropen och ortofoto-hämtningen samtidigt (concurrent.futures.ThreadPoolExecutor, högst 4 trådar) i stället för i följd. Resultat och felhantering exakt som i dag (samma undantag, samma 503-texter).
- Ny endpoint POST /api/eldstad/forvarm (kommun_kod, trakt, block, enhet): fyller cachen i bakgrunden och svarar direkt 202 utan innehåll. Inga personuppgifter. Anropas av static/js/eldstad.js en gång när kunden går in i steg 3 (planritning), utan att vänta på svaret och utan att visa något; fel ignoreras tyst. Montörsflödet anropar den inte.
- Tester (ny fil): forvarm svarar 202 och fyller cachen (mocka Lantmäteriet), generate efter forvarm gör inga nya Lantmäteri-anrop, generate utan forvarm ger samma handlingslista och samma filnamn som före ändringen (jämför mot baslinjens zip-lista för LAHÄLL 12:9 med mockade svar).
Nyckelord: ThreadPoolExecutor.

## EQ — mätning och bevis
- Kör scripts/tid_178.py 3 gånger kallt (ny process varje gång) och 3 gånger efter forvarm → output/e2e_179/tid_efter.txt med tabell som i 178 och totaltid. Ange vinsten per del.
- Kör scripts/e2e_167.py lokalt (KUNDFLODE=1, Täby): Handlingar nås; jämför zip-listan och sidantal per PDF med före. Avvikelse i innehåll = AVVIKELSE.
Nyckelord: tid_efter.

## ER — svit och avslut
- Hela sviten: inga nya fel, inget befintligt test ändrat.
- Commit 1 (kod) och push, commit 2 'docs: uppdatera CLAUDE.md och STATUS.md' och push. STATUS.md: session 179 överst, ej deployad (178 och 179 deployas tillsammans).
- spegla_docs.py. Servern stoppad. granska.py --session 179 sist, rapporten efter. Skriv ordet granska.
