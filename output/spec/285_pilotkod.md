# Session 285 — Pilotkod: startklart.ai stangs for alla utan pilotkod. Startsidan syns, allt bakom korten kraver kod. Ingen deploy.

Beslut av Max i chatten 2026-10-26: 'Stang ned startklart.ai tillsvidare. Jag vill att man ska behova en pilot-kod eller liknande.' Max val: startsidan + kodruta (startsidan med korten syns, allt bakom kraver kod). Claude valde (Max: ingen preferens) en kod per firma, sa en firma kan stangas av utan att andra paverkas.

Las om den har filen efter varje kontextsammanfattning. Rapportera under VB, VC, VD, VE, VF, exakt de och inga andra.

## Krav
1. Kodlista: kopiera output/spec/285_pilotkoder.json till startklart/config/pilotkoder.json (eller motsvarande befintlig config-katalog; redovisa). Filen innehaller bara id, sha256 av koden och aktiv. Koderna i klartext finns INTE i repot och ska aldrig skrivas ut, loggas eller committas.
2. Sparren styrs av miljovariabeln PILOTSPARR med standard PA ('1' om den saknas). scripts/server.sh start satter PILOTSPARR=0 for den lokala servern, och testernas TestClient/fixtures far PILOTSPARR=0 via befintlig konfiguration (se Tillatna testandringar i prompten; bara den raden, inget annat i testerna). Produktionen (docker) far inga nya miljovariabler: standard PA galler dar. Redovisa exakt hur produktionen far PA utan andring pa servern.
3. POST /api/pilot/kod med {kod}: kodens sha256 jamfors (hmac.compare_digest) mot aktiva poster. Ratt: satt cookie sk_pilot=<koden> (HttpOnly, Secure nar https, SameSite=Lax, Max-Age 90 dagar), svara {ok: true}. Fel: 401 {ok: false}. Hogst 10 felaktiga forsok per IP och 15 min (429 darefter; anvand X-Forwarded-For bara om appen redan litar pa den bakom proxyn, redovisa). Logga 'pilotkod ok id=<id>' respektive 'pilotkod fel' — aldrig koden.
4. Nar PILOTSPARR ar PA: alla /api/* utom /api/pilot/kod, /health och de anrop startsidan sjalv behover for att visas (redovisa vilka) kraver giltig cookie, annars 401 {pilot: 'kod_kravs'}. Statisk startsida och dess css/js/bilder far laddas. Kortens flodessidor (eldstad, rivning, ovriga) visas inte utan cookie: klick pa ett kort utan giltig cookie visar kodrutan i stallet for flodet.
5. Startsidan: en ruta ovanfor korten med rubriken 'Pilot' och texten 'StartKlart ar i pilot och oppnar for fler senare. Har du fatt en pilotkod av din installator? Ange den har.' (svenska tecken via unicode-escapes: är, öppnar, fått, installatör, här), ett textfalt (versaler, mellanslag/bindestreck tolereras: normalisera till formatet SK-XXXX-XXXX) och knappen 'Fortsatt' (Fortsätt). Fel kod: 'Koden stammer inte.' (stämmer). Ratt kod: rutan dold, korten klickbara som i dag. Med giltig cookie: rutan visas inte alls. Fungerar pa iPhone 390x844 och dator.
6. Montorsflodet (KUNDFLODE=0) och alla befintliga floden oforandrade nar cookie finns eller PILOTSPARR=0.
7. Lokal hemlig fil for e2e mot produktion: lagg 'lokal_hemligt/' i .gitignore och visa att git check-ignore lokal_hemligt/pilotkod_e2e.txt traffar (filen skapas inte av sessionen). scripts/e2e_prod.py och scripts/pw_prod.py: las koden ur lokal_hemligt/pilotkod_e2e.txt om filen finns och satt cookien sk_pilot fore forsta sidan (inget utskrivet); saknas filen: tydligt fel 'pilotkod saknas for e2e'.

## Regler
Las CLAUDE.md, STATUS.md (session 284) och docs/ref/ko.md forst. All korning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i JS/Python/HTML med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Hogst 60 rader per Write/Edit. Befintliga tester far andras BARA i filerna pa raden 'Tillatna testandringar' och BARA for att satta PILOTSPARR=0; redovisa varje andring. Testandringar med Edit-verktyget, aldrig python/sed/redirect. Inga tester tas bort eller skippas. Nya tester i tests/test_pilotkod_285.py. Kommunernas krav, resolver.py och kundguide_layout.py oforandrade. Inga nya beroenden. Anvand aldrig ScheduleWakeup eller Monitor; hela sviten med nohup + disown och sleep 500 + tail i forgrunden. Doda aldrig processer utanfor Playwrights egen Chromium. Stang aldrig av TLS-verifiering. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. gallra_lokalt.py --radera enligt CLAUDE.md ar tillaten. Hemligheter skrivs aldrig ut. Status OK bara nar det provats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fraga pa main. Avsluta utan fragor.

## VB — baslinje
Krav output/ko/283/KLAR (deployen klar; annars STOPP). git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Visa hur appen ar uppbyggd for middleware (FastAPI/Starlette e.d.), var startsidan och korten finns, och om appen litar pa X-Forwarded-For. Skriv BASLINJE.

## VC — sparren pa servern
Krav 1-4 och 7. Nyckelord: pilotkod.

## VD — kodrutan pa startsidan
Krav 5-6. Bilder (PILOTSPARR=1 lokalt, en separat server pa annan port eller omstart med PILOTSPARR=1 via server.sh-parameter; redovisa): startsidan utan cookie (dator + iPhone), fel kod, efter ratt kod (anvand en testkod som bara finns i testerna, inte nagon av de riktiga) -> output/korningar/285/*.png; las dem och beskriv. Nyckelord: startsidan.

## VE — tester
tests/test_pilotkod_285.py: utan cookie 401 pa /api/generate/eldstad och rivningens anrop; /health 200; startsidan 200; fel kod 401; 11:e felforsoket 429; ratt (testkod) satter cookie och darefter 200; inaktiv post (aktiv false) nekas; koden finns aldrig i loggen; PILOTSPARR=0 slapper allt; klick pa Eldstad-kortet utan cookie visar kodrutan, med cookie flodet (Playwright dator + iPhone). Hela sviten mot nystartad server, mal 0 fel. Nyckelord: test_pilotkod_285.

## VF — avslut
Commit med STATUS.md i SAMMA commit ('## Session 285 (2026-10-26) — ...' overst, 'Senast uppdaterad: 2026-10-26 (session 285)'); test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 285 --bas <HEAD fran VB> sist; rapporten aven till output/korningar/285/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
