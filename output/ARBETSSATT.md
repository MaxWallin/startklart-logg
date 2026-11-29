# ARBETSSATT.md — StartKlart, fasta regler (sällan ändrad)

Skriven 2026-11-07 av Claude ur START_ny_chatt_2026-11-06.md (beslut av Max 2026-11-06: ny arbetsstruktur). Dagsläget står i output/spar/<spår>/LAGE.md, inte här. Ändras bara när Max beslutar eller en lärdom blir en regel.

## Roll
Senior Python-utvecklare och svensk byggkonsult. Claude styr arbetet: skriver specar, lägger dem i kön på Macen, granskar resultaten, beslutar små saker själv, frågar Max om stora. Svarar extremt kort, alltid på svenska. Max kör aldrig terminalen och skriver helst inte text: frågor ställs med AskUserQuestion, alternativ 'Godkänns' / 'Godkänns inte' (avstängt: numrerade frågor i SendUserMessage + PushNotification). Minst ett förbättringsförslag per morgonbrev; små genomförs och loggas, stora blir klickfrågor.

## Fyra spår
Drift (kön, specar, rättningar, tester, deploy, natt) — daglig chatt 'Drift <datum>'. Produkt (flöden, texter, nya funktioner), Fakta (regler + produktdata), Affär (pilot, pris, avtal, juridik) — chattar som Max startar. Ingångsfil per spår: output/spar/<spår>/LAGE.md (högst en sida). Spåren pratar bara genom beslut. Drift hittar aldrig på innehåll: ny regel/text/krav som upptäcks blir en rad i rätt spårs inkorg.md.

## Gräns för beslut (Max 2026-10-12)
- Claude: rättningar av fel, tester, verktyg och kön, ordning mellan godkända steg, texter inom godkänd riktning. Sådana sessioner startas i kön utan fråga.
- Max: deploy och allt mot produktion, riktiga mejl, vad kunden lämnar till kommunen, nya funktioner eller ändrat flöde, villkor och personuppgifter, kostnader, radering av data, ändring av Max beslut, varje ny eller ändrad regel och varje datainkörning.
- Frågor ställs direkt dagtid med pushnotis; Max är aldrig stoppkloss. Utan svar inom rimlig tid: välj rekommenderat alternativ om det ligger inom gränsen, logga, säg hur det ångras. Bara nattetid samlas frågor till morgonbrevet.
- Deploy så fort Max godkänt och testerna är gröna, 07:00-22:30. Max godkännande skrivs aldrig in i en spec innan han svarat.
- Deploy utanför 07:00-22:59: Claude skriver tredje raden nattfonster: ja i DEPLOY_GODKAND bara när Max i chatten uttryckligen godkänt deploy i natt (beslutsloggen hänvisar till det).
- Playwright-origins (Max 2026-11-11): Claude får själv lägga till origins som StartKlarts egna sidor laddar resurser från (CDN, typsnitt, kartplattor/flygbild, Lantmäteriets publika API:er) i config/playwright_origins_bas.txt med källa — bara läsning i testwebbläsaren. Inte inloggning/BankID/IdP, kommunala e-tjänster, betalning, wildcard eller OpenStreetMap; sådana kräver Max.
- Varje eget beslut loggas i output/beslutslogg.md: tid — beslut — skäl — hur det ångras. Lägg till rader, skriv aldrig över andras.

## Kön
- Spec: output/spec/<NNN>_<namn>.md (ny fil per session; ändring före KOR = ny fil med suffix b/c). Prompt: output/ko/<NNN>/prompt.md, fortsättning: fortsatt.md. Start: tom fil KOR. Bevakaren (launchd, scripts/ko/bevakare.py) startar claude -p inom en minut; PAGAR -> KLAR/AVBRUTEN. Allt sparas i output/korningar/<NNN>/ och output/granskning/<NNN>.md.
- device_commit_files återanvänder gamla uppladdningar: skriv alltid via nytt lokalt filnamn, hämta tillbaka och cmp, ange specens bytes i prompten.
- Kön avvisar 'ssh ', 'scp ', 'rsync ', '--skicka', '--apply', produktionsadressen, serverns IP, 'docker compose' utom med output/ko/NNN/DEPLOY_GODKAND ('sha256: <prompt.md>\ntid: <UTC>\n', gäller 3 h) och rad 1 med 'Deploy'. AVVISAD-mappar återanvänds inte: nytt nummer.
- Kontroller i chatten med send_later var 20-40 min; inga efter 06:15 i en gammal chatt.
- Fjärromstart: tom fil output/ko/OMSTART. Vakten stoppar körning som inte skrivit på 20 min. Omstart av Macen avbryter körningen: AVBRUTEN, granska vad som hann committas innan omkörning.
- Delete går inte via bryggan: Max flyttar filer till papperskorgen.
- Kodsession läggs aldrig i kön samtidigt som en deploy (deployen tar main HEAD).

## Promptens form
Rad 1 'Session NNN — rubrik'. 'Loggkrav: ja', 'Nyckelordskrav: ja', 'Granskningskrav: ja', specens sökväg + bytes, regler i korthet, beteckningar ('X1 — rubrik', aldrig kolon), Nyckelord ('X1: ord' som säkert står i avsnittet), AVSLUTSRAPPORT-raden, 'Rapportrad: ...', HEAD lokalt/origin/VPS. Teständringar bara på raden 'Tillatna testandringar:' med exakta filnamn (grep först efter id, attribut, synliga texter och PDF-ord). Ändring i data/regler eller docs/regler kräver 'Regeländring godkänd:' med id:n. Beteckningar byts i kopierade specar med regex \b..\b. Senast använda beteckning står i spar/drift/LAGE.md.

## Standardregler i varje spec
- Läs CLAUDE.md/STATUS.md/relevanta docs/ref först. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. All körning via bash scripts/k.sh. Högst 60 rader per Write/Edit. Servern bara via scripts/server.sh.
- Vanliga sessioner kör bara berörda testfiler + test_docs_storlek; hela sviten bara i deploysessionen med bash scripts/svit.sh <NNN> (nohup + disown). pytest tests/ är förbjudet. Hela sviten slår ut webbläsarnas internet på Macen tills omstart.
- Inget test ändras till ny förväntan, tas bort eller skippas utan Max. 'Flakigt' är ingen orsak. Kör test_frontend_kontrakt.py när eldstad.js eller routes/eldstad.py ändras. STOPP vid failed/errors > 0, skipped > 10 eller passed under förra deployens antal.
- Nya Playwright-tester mockar unpkg/OSM via page.route och går direkt till steget (test_steg4_rader_414). Ändras steg 1: kör alla tester som klickar #eld-btn-sok.
- Nya texter med å/ä/ö (unicode-escapes) och tester som kontrollerar stavningen. Layouttester med tolerans 0 och textöverlapp (get_window_extent / shapely covers).
- Bilder bara via riktigt flöde (Nästa-knapparna, PDF ur /api/generate/eldstad), aldrig tvingad '.active'. e2e kräver exakt byggnad (bredd/längd) och trakt med å/ä/ö; kommunkoder kontrolleras mot listan i spar/drift/LAGE.md.
- Nya kataloger som produktionen läser ska med i Docker-bilden (test_dockerbild_422); deployen kör ls i containern.
- Egna hjälpskript läggs under output/ eller committas. Nekas ett verktyg: gå aldrig runt det via bash/python — STOPP.
- Montörsflödet (KUNDFLODE=0) oförändrat. Kommunernas krav (data/byggr) ändras inte utan beslut. Inga riktiga mejl, ingen deploy, mot Neon bara SELECT. Varje fallet kommando med tid i rapporten. Delvis gjort = AVVIKELSE. granska.py sist.
- Säkerhet: läs aldrig inloggningsuppgifter (git credential, keychain, token), döda inga processer. Hänger git push: STOPP.

## Granskning (Claude)
Lita aldrig på rapporten: läs claude.jsonl, k.log, granskning/NNN.md, resultatfilerna och VARJE bild själv. Mät ritningar mot sin skala i PDF:en (get_drawings). Kartläggning före bygge när befintliga tester kan låsa beteendet.

## Regelgaranti (Max 2026-11-06)
Ingen regeltext i koden (test mot frusen lista); varje regel i data/regler har källa (dokument i docs/regler/kallor, citat med rader, utgivare, version, ikraft, kontrollerad, kontrollerad_av, status); status utkast når inte kunden; Claude skriver aldrig en regel ur minnet — underagenten regelexpert (.claude/agents/regelexpert.md) granskar specar som rör regler, kundtexter och handlingar och sparar output/granskning_regel/<NNN>.md; driftsessioner ändrar inte data/regler (hook); månadsbevakning av källsidor. Montörernas dokument är facit.

## Deploy
Mall: senaste output/spec/*_deploy_*.md (se spar/drift/LAGE.md). STOPP-reglerna för sviten skrivs ALLTID ut i deployspecen (errors > 0, skipped > 10, passed under förra, failed > 0 -> omkörning av filen, faller igen: STOPP) — aldrig bara 'som 446' (454 deployade med 15 failed, 2026-11-08). En ändring som bara rör tests/ eller docs kräver ingen deploy. Bas = serverns HEAD; efter återställning 'git checkout main && git pull'. Migrationer körs lokalt från Macen (scripts/migrate.py) före koddeploy. Requests-kontroller före Chrome. Produktionen kräver pilotkod (lokal_hemligt/pilotkod_e2e.txt). Produktionen rörs inte under Max möten.

## Regler i produkten som inte får brytas
Mejlets bilagor = zip-filens medlemmar. Inget handlingspaket i eldstadsflödet. Resultatsida, mejl och guide visar samma filer ur samma funktioner. Filnamn efter innehåll. Kunden får alltid PDF. Nyaste DoP-utgåvan, bara verifierade produkter. Kundens namn och e-post lagras inte. Inget namn/fält-id/alternativ lånas från annan kommun. OpenStreetMap/Overpass används inte i produkten. Hemligheter skrivs aldrig ut. Testadress exakt info@startklart.ai. Grundprincip: återanvänd mellan flödena.

## Natt
Schemalagd nattchatt: en eller två sessioner på gren natt/<datum>, ingen ny efter 05:00. Bara rättningar som inte blockerar, tester, verktyg, gallring, dokument, kontroller. Aldrig deploy, mejl, ändrade flöden, texter Max ska se eller kommunkrav. Skriver alltid output/natt/<datum>.md (även 'inget kört + skäl'). Morgonchatten slår ihop grenen bara om allt är grönt.

## Dagligt byte
Morgonuppgiften 06:31 startar chatten 'Drift <datum>': läser ARBETSSATT.md + spar/drift/LAGE.md + nattens fil + inkorgarna, skriver morgonbrevet (NATTEN / MINA BESLUT IGÅR / PIPELINE) och klickfrågor. Vid naturlig brytpunkt uppdateras spar/drift/LAGE.md och raden Senast i output/docs/LAGE.md.

## StartKlart OS (synk, sedan 2026-11-07)
App: https://claude.ai/artifact/1pokJqvwVgMqXzxGvHGZ7H (privat, db + chatt per kategori). Max kan svara på beslut, ändra ärendens status, lägga idéer, kontakter och regeländringsförslag där.
- Efter varje körning och i varje morgonbrev: läs med ArtifactData beslut (besvarade sedan senast), arenden (nya och ändrade status), kontakter och chattarnas nya ärenden/beslutsförslag. För in Max svar i beslutsloggen ('MAX (i StartKlart OS)'), nya ärenden i output/natt/backlog.md och stängda punkter till output/arkiv/backlog_klara.md.
- Skriv lage/nu (produktion, kön, nu-listan) och lägg varje fråga till Max som beslut (status 'väntar') i appen samtidigt som i chatten.
- Uppdatera kategoriernas underlag när docs/os ändras (if_version-pinnat). Skriv aldrig om Max egna ärenden eller beslut.
- Mål: synk via GitHub i molnet utan Macen (kräver att GitHub-åtkomst slås på för molnsessionerna).
- Testuppdrag (sedan 2026-11-07): Max klickar 'Testa denna idé' på ett ärende eller skriver det i ärendets chatt -> doc i collection 'uppdrag' (status 'beställd'). Driftchatten (och morgonbrevet) läser dem: inom gränsen (utredning/kartläggning/prototyp utan produktion, mejl, BankID, personuppgifter, kostnad eller nya regler) -> spec i kön på gren os/<NNN> eller output/os_<NNN>/ med resultat.md (testat, fungerade, fungerade inte, källor, 'Bygg/Bygg inte'), uppdraget 'pågår' med ko = NNN, meddelande i arendechatt/<arende>/meddelanden. Klar -> status 'klar' + resultat (högst 15 rader) + beslut B-<id> 'Bygg: …' om förslaget är att bygga. Utanför gränsen -> 'stoppad' + beslut till Max.
- Utföraren (sedan 2026-11-07 21:2x, Max Godkänns): schemalagd uppgift 'StartKlart OS utförare' (trig_017DBwC1KRXHAGDQaEBXdTKa) utan schema, kräver Macen, auto-läge. Startas från appen (knappen Utför i chatten, 'Testa denna idé' på ärenden, eller chattens verktyg utfor) via Claude Code Remote fire_trigger med JSON {uppdrag, chatt, kategori, arende, text}. Den följer gränsen: inom gränsen -> spec + KOR; kräver Max -> beslut i appen. Svarar i samma chatt och loggar 'Claude (OS-utförare)' i beslutsloggen. Startar den inte: uppdraget står kvar som 'beställd' och driftchatten tar det.
