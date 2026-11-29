# Session 285b — Pilotkod med enkla koder som Max lagger till sjalv: startklart.ai stangs for alla utan kod. Startsidan syns, allt bakom korten kraver kod. Ingen deploy. (Ersatter 285_pilotkod.md.)

Beslut av Max i chatten 2026-10-26: 'Stang ned startklart.ai tillsvidare. Jag vill att man ska behova en pilot-kod.' Startsidan + kodruta. 'Gor koderna enklare. Och jag vill enkelt kunna lagga till fler. Borja med eldanorrtalje (eldanorrtälje) for den firman ska testa.'

Las om den har filen efter varje kontextsammanfattning. Rapportera under VB, VC, VD, VE, VF, VG, exakt de och inga andra.

## Krav
1. Koder ar enkla ord, t.ex. 'eldanorrtälje'. Normalisering fore jamforelse och lagring: trim, gemener, a-ring/a-prick -> a, o-prick -> o, mellanslag och bindestreck bort. Sa 'EldaNorrtalje', 'elda norrtälje' och 'eldanorrtalje' ar samma kod.
2. Koderna lagras i databasen, ny tabell pilotkod (id, kod_norm unik, namn, aktiv, skapad, senast_anvand, antal_anvand) via en ny migration i befintligt migrationssystem (migrations/ + scripts/migrate.py; redovisa). Ingen kod i klartext i repot, i loggar eller i rapporten (utom testkoder som bara finns i testerna). Inga rader skrivs i Neon i denna session (bara SELECT); migrationen kors INTE mot Neon har, bara lokalt/test enligt befintligt monster.
3. Admin: output/spec/285b_pilotadmin.json kopieras till startklart/config/pilotadmin.json (bara id + sha256 av Max adminkod). Adminkoden ger ocksa tillgang till hela tjansten. Sidan /pilotkoder (kraver cookie med adminkoden, annars samma kodruta) visar en enkel lista: namn, kod, aktiv, senast anvand, antal; ett formular 'Ny kod' (kod + namn) och knappen Stang av/Sla pa per rad. Fungerar pa iPhone. Inga raderingar (bara aktiv false).
4. Sparren styrs av miljovariabeln PILOTSPARR med standard PA ('1' om den saknas). scripts/server.sh start satter PILOTSPARR=0 for den lokala servern; testernas fixtures far PILOTSPARR=0 via tests/conftest.py (bara den andringen). Produktionen far inga nya miljovariabler. Redovisa exakt hur produktionen far PA utan andring pa servern.
5. POST /api/pilot/kod {kod}: normalisera, sla upp aktiv rad (eller adminhash). Ratt: cookie sk_pilot (HttpOnly, Secure vid https, SameSite=Lax, Max-Age 90 dagar) med ett slumpat token som mappas till kodraden (lagra tokenets sha256 i en kolumn eller tabell; redovisa), uppdatera senast_anvand/antal_anvand, svara {ok: true}. Avstangd kod gor befintliga cookies ogiltiga direkt. Fel: 401. Hogst 10 felforsok per IP och 15 min (429); X-Forwarded-For bara om appen redan litar pa den bakom proxyn (redovisa). Logga 'pilotkod ok namn=<namn>' / 'pilotkod fel' — aldrig koden.
6. Nar PILOTSPARR ar PA: alla /api/* utom /api/pilot/kod, /health och det startsidan sjalv behover (redovisa) kraver giltig cookie, annars 401 {pilot: 'kod_kravs'}. Startsidan och dess filer laddas fritt; klick pa ett kort utan cookie visar kodrutan i stallet for flodet.
7. Startsidan: ruta ovanfor korten, rubrik 'Pilot', text 'StartKlart är i pilot och öppnar för fler senare. Har du fått en pilotkod av din installatör? Ange den här.', textfalt och knappen 'Fortsätt'. Fel: 'Koden stämmer inte.' Ratt: rutan dold, korten klickbara. Med giltig cookie visas rutan inte. iPhone 390x844 och dator.
8. Montorsflodet och alla floden oforandrade nar cookie finns eller PILOTSPARR=0.
9. Skript scripts/pilotkod.py: 'lagg-till --kod <kod> --namn <namn>' och 'lista' (lista visar namn/aktiv/antal, aldrig koder). Torrkorning som standard; skrivning bara med flaggan --skriv (anvands senare i deploy, inte nu). Mot Neon i denna session: bara torrkorning/SELECT.
10. lokal_hemligt/ i .gitignore (visa git check-ignore lokal_hemligt/pilotkod_e2e.txt). scripts/e2e_prod.py och scripts/pw_prod.py laser koden ur lokal_hemligt/pilotkod_e2e.txt om den finns och gar igenom kodrutan/satter cookien fore forsta sidan (inget utskrivet); saknas filen: fel 'pilotkod saknas for e2e'.

## Regler
Las CLAUDE.md, STATUS.md (session 284) och docs/ref/ko.md forst. All korning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i JS/Python/HTML med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Hogst 60 rader per Write/Edit. Befintliga tester andras BARA i tests/conftest.py och BARA for PILOTSPARR=0 (Edit-verktyget, aldrig python/sed/redirect). Inga tester tas bort eller skippas. Nya tester i tests/test_pilotkod_285.py. Tester far aldrig anvanda produktionsdatabasen (Neon-vaktens strang). Kommunernas krav, resolver.py och kundguide_layout.py oforandrade. Inga nya beroenden. Anvand aldrig ScheduleWakeup eller Monitor; hela sviten med nohup + disown och sleep 500 + tail i forgrunden. Doda aldrig processer utanfor Playwrights egen Chromium. Stang aldrig av TLS-verifiering. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. gallra_lokalt.py --radera enligt CLAUDE.md ar tillaten. Hemligheter skrivs aldrig ut. Status OK bara nar det provats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fraga pa main. Avsluta utan fragor.

## VB — baslinje
Krav output/ko/283/KLAR (annars STOPP). git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Visa ramverk/middleware, migrationssystemet, hur testerna far en databas, var startsidan och korten finns, och om appen litar pa X-Forwarded-For. Skriv BASLINJE.

## VC — sparren, tabellen och adminkoden
Krav 1, 2, 4, 5, 6, 9, 10. Nyckelord: pilotkod.

## VD — kodrutan pa startsidan
Krav 7-8. Bilder (PILOTSPARR=1 lokalt; redovisa hur): startsidan utan cookie (dator + iPhone), fel kod, efter ratt testkod -> output/korningar/285/*.png; las och beskriv. Nyckelord: startsidan.

## VE — adminsidan
Krav 3. Bilder /pilotkoder dator + iPhone med testdata. Nyckelord: pilotkoder.

## VF — tester
tests/test_pilotkod_285.py: normalisering (EldaNorrtalje = eldanorrtälje = 'elda norrtalje'); utan cookie 401 pa /api/generate/eldstad och rivningens anrop; /health 200; startsidan 200; fel kod 401; 11:e felforsok 429; ratt kod -> cookie -> 200; avstangd kod nekas och gammal cookie slutar galla; adminsidan kraver adminkod; ny kod via adminsidan fungerar direkt; koden finns aldrig i loggen; PILOTSPARR=0 slapper allt; Eldstad-kortet utan cookie visar kodrutan, med cookie flodet (Playwright dator + iPhone); pilotkod.py utan --skriv skriver inget. Hela sviten mot nystartad server, mal 0 fel. Nyckelord: test_pilotkod_285.

## VG — avslut
Commit med STATUS.md i SAMMA commit ('## Session 285 (2026-10-26) — ...' overst, 'Senast uppdaterad: 2026-10-26 (session 285)'); test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 285 --bas <HEAD fran VB> sist; rapporten aven till output/korningar/285/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
