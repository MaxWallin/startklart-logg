# Session 200 — Utredning: vikt saknas för verifierade eldstäder (bara läsning, rapport)

Max beslut 2026-10-19: nattens prio 2 körs dagtid på gren. Backlog: 'Vikt saknas för 73 eldstäder — utred vilka vikter som kan verifieras, rapportera, ändra ingenting i DB'. Skäl: okänd vikt ger i dag inget krav på konstruktionshandling (Max 2026-10-16), men rutan i steg 2 visar vikt bara när den finns, och tunga eldstäder (> 400 kg) kräver konstruktionshandling. Allt på grenen natt/2026-10-19c, aldrig commit på main. Mot Neon bara SELECT. Inga ändringar i DB, data/ eller kod. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh).

Läs om den här filen efter varje kontextsammanfattning. Rapportera under HX, HY, HZ, exakt de och inga andra.

## HX — baslinje och gren
Baslinje enligt CLAUDE.md (bas = origin/main, väntas 3f6c8fd). git switch -c natt/2026-10-19c, git push -u origin natt/2026-10-19c. Skriv BASLINJE.

## HY — utredningen
- SELECT: alla verifierade eldstäder (samma urval som docs/ref/eldstad_matt_tackning.md från 188) där vikt saknas. Antal, fördelat per tillverkare och typ.
- För varje: vilka källor finns redan i DB (DoP-dokument, installationsanvisning, produktblad, källrader i kalla_falt) och om någon av dem enligt sparad text/metadata innehåller en vikt. Läs bara det som redan finns lagrat (text eller sparade PDF:er lokalt/R2 via befintliga läsfunktioner); ingen webbhämtning.
- Klassa varje produkt: A) vikt finns i lagrad källa (ange källa och värde, ändra inget), B) källa finns men vikt saknas i den, C) ingen källa lagrad.
- Lista särskilt produkter där en funnen vikt är > 400 kg eller där typen normalt är tung (kakelugn, murad, täljsten, massugn).
- Rimlighetskontroll mot redan lagrade vikter för samma tillverkare/serie.
- Skriv docs/ref/eldstad_vikt_saknas.md: sammanfattning överst (antal A/B/C, hur många > 400 kg), sedan tabell. Förslag sist: hur A kan läsas in efter Max beslut (inget görs nu).
Nyckelord: eldstad_vikt_saknas.md.

## HZ — avslut
- Inga tester ändras; kör tests/test_docs_storlek.py och hela sviten bara om något utanför docs/ ändrats (ska inte hända).
- Commit 'docs(session200): utredning vikt saknas for eldstader' på grenen och push av grenen. STATUS.md på grenen: '## ⏳ Session 200 (2026-10-19) — Utredning vikt saknas (gren natt/2026-10-19c, ej ihopslagen)' överst och 'Senast uppdaterad: 2026-10-19 (session 200)' i SAMMA commit; test_docs_storlek passerar.
- spegla_docs.py. granska.py --session 200 --bas <origin/main> --inga-arkiv sist, rapporten efter. VPS: ej kontrollerad (inga serverkommandon). Skriv ordet granska.
