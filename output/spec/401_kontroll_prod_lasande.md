# Session 401 — Deploy-kontroll (bara lasning) av produktion 65d0133 efter deploy 399: e2e fem kommuner (fem steg, fasadritning i zip) + bilder: startsidan utan 'Bygga nytt', steg 2 rokkanal ('Ny invändig rökkanal' Kommer snart) och faktarutan, steg 3 rumsval (4 pa en rad, Sovrum forst pa overvaningen, ingen Hall), planritningens PDF. Ingen deploy. Kors efter Max omstart av Macen 2026-11-05 morgon (planerad 2026-11-04 kvall).

Las om den har filen efter varje kontextsammanfattning. Rapportera under KM, KN, KO, exakt de och inga andra.

## Regler
- Las CLAUDE.md, STATUS.md, docs/ref/ko.md, output/korningar/399/rapport.md och output/spec/374_kontroll_prod_lasande.md (mall) forst. All korning via bash scripts/k.sh. Ra utdata under varje beteckning.
- Ingen kod andras. Bara STATUS.md och docs/ under KO.
- INGA kommandon mot servern: ingen ssh, ingen scp, ingen docker. Tillatet mot produktion: GET, scripts/e2e_prod.py utan --skicka via omslag (som output/e2e_prod_374/kor.py, samma flaggor; e2e-koden lases bara ur lokal_hemligt/pilotkod_e2e.txt och visas aldrig), Playwright genom webbgranssnittet (kod inmatad i pilotrutan som e2e_prod.py gor). Inga andra direkta API-anrop. Mot Neon bara SELECT. Stang ALDRIG av TLS-verifiering.
- Inga mejl. Hemligheter och pilotkoder skrivs aldrig ut och syns aldrig i bilderna (bilder tas forst efter pilotrutan).
- INGEN testsvit och ingen lokal server fore kontrollen (Macen nystartad; sviten slar ut Chrome).
- Chrome mot produktion ALLTID med args=['--no-proxy-server'], channel='chrome', wait_until='domcontentloaded'. Leaflet laddas pa riktigt (ingen mock); nas unpkg.com inte: AVVIKELSE.
- Fel: redovisa och foresla, ratta inte. Status OK bara nar det provats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. En bild ar bevis forst nar du oppnat den med Read och beskrivit den. Beskriv allt, aven det som ser fel ut (overlapp, eldstad utanfor huset, avklippt text, en bokstav A, fyra steg i stegmataren).
- PDF-bilder ENDAST ur zip fran /api/generate/eldstad (via e2e_prod.py eller UI-flodet), aldrig direktskript.
- Anvand aldrig ScheduleWakeup, Monitor eller run_in_background; avsluta aldrig turen medan nagot kor. Dod aldrig processer utanfor Playwrights egen Chromium. Egna hjalpskript under output/e2e_prod_401/. Commit och push utan fraga. Avsluta utan fragor.

## KM — forkontroll
Baslinje enligt CLAUDE.md (python3 scripts/baslinje.py --head <HEAD>). git switch main, git pull --ff-only, HEAD = origin/main (visa, alla 40 tecken). output/ko/399/KLAR ska finnas. python3 -m scripts.chrome_preflight (EN gang; faller den: vanta 5 min och prova en gang till; faller den igen: STOPP, bara KO). Skriv BASLINJE.
Nyckelord: BASLINJE.

## KN — kontroll i produktion
1. e2e_prod.py utan --skicka mot produktionen for 0160 LAHÄLL 12:9, 0188 MARUM 8:32, 0115 HACKSTA 1:14, 0117 MARGRETELUND 13:4, 0162 MENJA :6, utdata till output/e2e_prod_401/{kod}/. Godkant per kommun: forhandsvisning: ok, fasadritning i zip (saknas den: AVVIKELSE och visa vilka falt e2e_prod.py skickar i steg 4 Fasad), guide 1 sida (Danderyd hogst 2), sista sidan visar handlingarna. 0188 utan rokrorsklick. Foljer skriptet inte fem steg (Fasad fore Handlingar): AVVIKELSE.
2. Genom webbgranssnittet, eldstadsflodet Taby LAHÄLL 12:9 (filer i output/e2e_prod_401/extra/), KUNDFLODE som i produktion:
   - startsida_iphone.png (390x844) och startsida_dator_1440.png: 'Kommer snart' visar Bygga till eller ändra, Installationer, Vatten & Avlopp, Mark & Tomt — ingen 'Bygga nytt'.
   - steg2_iphone.png: Contura 510 Style vald -> faktarutan 'Rökrörsdiameter 150 mm (tillverkarens uppgift)'; sektionen Rokkanal: 'Befintlig skorsten' vald, 'Ny invändig rökkanal' och 'Ny utanpåliggande skorsten' bada graa med 'Kommer snart' och ej valbara (forsok klicka: inget byts).
   - steg3_rum_dator_1440.png och steg3_rum_iphone.png: bottenvaningens rumsval Vardagsrum/Kök/Sovrum/Annat och overvaningens Sovrum (forvald)/Vardagsrum/Kök/Annat, alla fyra pa EN rad, ingen Hall; eldstaden placerad, inget A, flamman pa eldstaden.
   Planritningens PDF ur samma flode med overvaning (PyMuPDF, 200 dpi): plan_ov.png — 'Skorstenen passerar övervåningen i: Sovrum', inget A, rumsnamn inom huset.
Oppna alla bilder med Read och beskriv dem.
Nyckelord: e2e_prod_401.

## KO — avslut
STATUS.md: '## Session 401 (2026-11-05) — Kontroll av produktion efter deploy 399' overst med resultat per kommun och punkterna 2-3, 'Senast uppdaterad: 2026-11-05 (session 401)', under 20000 byte, test_docs_storlek passerar. Commit 'docs: kontroll av produktion (session 401)' + push main. python3 scripts/kontrollera_integritet.py, python3 scripts/spegla_docs.py, bash scripts/server.sh status (stoppad). Sist: python3 scripts/granska.py --session 401 --bas <HEAD fran KM, alla 40 tecken kopierade>. Skriv darefter rapporten. VPS: ej kontrollerad.
Nyckelord: granska.
