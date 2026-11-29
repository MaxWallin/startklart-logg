# Session 541 — Kundflodet: 'Skicka handlingarna till kunden' i sista steget, bredvid 'Ladda ner allt' (zip finns kvar). Max prio 1 2026-11-14 20:45 (upphaver 2026-11-12 'avvakta'). Pa main. Ingen deploy, inga riktiga mejl.

Underlag: output/beslutslogg.md rader 2026-11-12 13:20 och 2026-11-14 20:45; output/natt/backlog.md (raden 'Skicka handlingarna till kunden'); STATUS.md Kanda rester (nedladdningslanken > 4,8 MB aldrig testad skarpt). Rapportera under AFP, AFQ, AFR, AFS, exakt de och inga andra. Las om den har filen efter varje kontextsammanfattning.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash.
- INGA RIKTIGA MEJL: inget anrop till riktig SMTP/mejltjanst. Tester och lokal server kor med mejltransporten ersatt (mock/fil/torrkorning). Hittar du ingen sadan vag: STOPP for AFQ och redovisa.
- Tillatna andringar: startklart/mejl/**, routes/API for /api/mejl/*, kundflodets sista steg (templates + static/js + static/css), cacheversion ?v= (hojs till 20261115a), nya testfiler tests/test_mejl_kund_541.py och tests/test_mejl_kund_541_playwright.py. Befintliga tester andras inte. Faller ett befintligt test: STOPP for den delen och redovisa test + orsak.
- Zip-nedladdningen ('Ladda ner allt') ska fungera exakt som fore. Inget annat i flodet andras.
- HELA SVITEN KORS INTE (det gor deployen).

## AFP — kartlaggning (bara lasning)
Krav output/ko/540/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (40 tecken).
Kartlagg och redovisa i en tabell: (1) var funktionen finns (startklart/mejl, routes, mallar, JS) och hur KUNDFLODE=1 stanger av den (dold i steg 4, /api/mejl/* 404 — var exakt); (2) vilka falt den kraver (mottagarens e-post, avsandare/svarsadress, amne, text, bilagor); (3) mejltexten ordagrant; (4) storleksgrans och reservvagen nedladdningslank (> 4,8 MB): hur lanken skapas, giltighetstid, gallring; (5) avsandaradress och mejltjanst (miljovariabler, namn bara — ALDRIG varden/hemligheter); (6) befintliga tester for mejl (filnamn, antal). Om funktionen kraver nagot som saknas i kundflodet (inloggning, ombud, BankID): skriv det och bygg den enklaste vagen i AFQ utan det.
Nyckelord: KUNDFLODE.

## AFQ — bygg
1. Sista steget i kundflodet: tva likvardiga val — 'Ladda ner allt' (zip, ofarandrad) och 'Skicka handlingarna till kunden'. Det andra oppnar ett litet formular: kundens e-post (obligatorisk, valideras: format, inga mellanslag, max 254 tecken), valfritt meddelande (max 1000 tecken), knapp 'Skicka'. Felmeddelanden pa svenska vid faltet. Fungerar pa iPhone (tryckyta minst 44 px) och dator.
2. Servern: /api/mejl/* oppnas for KUNDFLODE=1 bara for detta anrop (skicka handlingspaketet for aktuellt arende). Servern validerar e-posten igen, tar bilagorna ur samma paket som zip:en (samma filer, samma namn), anvander reservvagen nedladdningslank over 4,8 MB. Begransning: hogst 5 utskick per arende och timme (429 med svensk text darefter). Inga personuppgifter i loggen utover arende-id och mottagarens doman.
3. Mejltexten (svenska, klarsprak): amne 'Handlingar for anmalan — <fastighet>'; text: vad som bifogas (lista med filnamn), att mottagaren skickar in sjalv med eget BankID via kommunens e-tjanst, ev. meddelande fran avsandaren, kontakt info@startklart.ai. Ingen marknadsforing. Visa texten ordagrant i rapporten.
4. Kvitto i granssnittet efter skick: 'Skickat till <e-post>' + att zip fortfarande kan laddas ner. Vid fel: tydlig text, inget tyst fel.
5. Tester tests/test_mejl_kund_541.py och tests/test_mejl_kund_541_playwright.py med mockad transport: (a) knappen syns i KUNDFLODE=1 bredvid Ladda ner allt; (b) zip-knappen ofarandrad (samma URL/filer); (c) ogiltig e-post avvisas i klient och server; (d) bilagorna = zip:ens filer; (e) > 4,8 MB ger lank i stallet for bilagor; (f) 6:e utskicket inom en timme ger 429; (g) ingen riktig transport anropas (transporten ar mock, assert); (h) Playwright iPhone + dator: formular, skick, kvitto. Kor ocksa befintliga mejltester (fran AFP), tests/test_*kundflode*.py, tests/test_*steg*.py, tests/test_cacheversion*.py och tests/test_*zip*.py om de finns — med lokal server. 0 failed, inga nya skipped.
Bilder: output/e2e_541/iphone_sista_steget.png, iphone_formular.png, iphone_kvitto.png, dator_sista_steget.png samt det mockade mejlet som text output/e2e_541/mejl.txt (+ lista bilagor med storlek). Oppna bilderna och beskriv dem.
Commit + push main.
Nyckelord: Skicka handlingarna till kunden.

## AFR — dokument
STATUS.md '## Session 541 (2026-11-15) — Kundflodet: skicka handlingarna till kunden' overst, 'Senast uppdaterad: 2026-11-15 (session 541)', under 20000 byte; test_docs_storlek. Nya miljovariabler (namn) som deployen behover listas.
Nyckelord: STATUS.

## AFS — avslut
spegla_docs.py. Servern stoppad. granska.py --session 541 --bas <HEAD fran AFP, 40 tecken> sist; rapporten aven till output/korningar/541/rapport.md. Under Forslag: vad deploy 536c maste kontrollera for mejlet (miljovariabler pa VPS, testmejl till info@startklart.ai efter Max godkannande). Skriv ordet granska.
Nyckelord: granska.
