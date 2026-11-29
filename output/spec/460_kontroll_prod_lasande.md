# Session 460 — Deploy-kontroll (bara lasning) av produktion 80311b8 efter deploy 454: e2e fem kommuner + bilder av fasadsteget (hojdreglage 1,0 m ny och befintlig), detaljrutan 'Visa detaljer for branschstandard' med egen ritning, fasadritningen (text uppe till hoger, skorsten oster for Lahall invandig) och rivning med vald byggnad (byggnadsarea ifylld, PBL 9 kap.). Ingen deploy. Max Godkanns 2026-11-09 (B-1109-3).

Las om den har filen efter varje kontextsammanfattning. Rapportera under TH, TI, TJ, exakt de och inga andra.

## Regler
- Las CLAUDE.md, STATUS.md, docs/ref/ko.md, output/korningar/454/rapport.md och output/spec/401_kontroll_prod_lasande.md (mall) forst. All korning via bash scripts/k.sh. Ra utdata under varje beteckning.
- Ingen kod andras. Bara STATUS.md och docs/ under TJ.
- INGA kommandon mot servern: ingen ssh, ingen scp, ingen docker. Tillatet mot produktion: GET, scripts/e2e_prod.py utan --skicka via omslag (som output/e2e_prod_374/kor.py, samma flaggor; e2e-koden lases bara ur lokal_hemligt/pilotkod_e2e.txt och visas aldrig), Playwright genom webbgranssnittet (kod inmatad i pilotrutan som e2e_prod.py gor). Inga andra direkta API-anrop. Mot Neon bara SELECT. Stang ALDRIG av TLS-verifiering.
- Inga mejl. Hemligheter och pilotkoder skrivs aldrig ut och syns aldrig i bilderna (bilder tas forst efter pilotrutan).
- INGEN testsvit och ingen lokal server fore kontrollen (sviten slar ut Chrome).
- Chrome mot produktion ALLTID med args=['--no-proxy-server'], channel='chrome', wait_until='domcontentloaded'. Leaflet laddas pa riktigt (ingen mock); nas unpkg.com inte: AVVIKELSE.
- Bilder bara via riktiga flodet (Nasta-knapparna), aldrig tvingad '.active'. Bild av steg 3 ska visa steg 3 i stegmataren (kontrollera rubriken innan bilden sparas).
- Fel: redovisa och foresla, ratta inte. Status OK bara nar det provats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. En bild ar bevis forst nar du oppnat den med Read och beskrivit den. Beskriv allt, aven det som ser fel ut (overlapp, avklippt text, pil genom vagg, skorsten pa fel sida).
- PDF-bilder ENDAST ur zip fran /api/generate/eldstad (via e2e_prod.py eller UI-flodet), aldrig direktskript.
- Anvand aldrig ScheduleWakeup, Monitor eller run_in_background; avsluta aldrig turen medan nagot kor. Dod aldrig processer utanfor Playwrights egen Chromium. Egna hjalpskript under output/e2e_prod_460/. Commit och push utan fraga. Avsluta utan fragor.

## TH — forkontroll
Baslinje enligt CLAUDE.md (python3 scripts/baslinje.py --head <HEAD>). git switch main, git pull --ff-only, HEAD = origin/main (visa, alla 40 tecken; vantat 8c1199b...). output/ko/456/KLAR ska finnas. python3 -m scripts.chrome_preflight EN gang (tar den en URL-flagga: anvand https://startklart.ai/health). Faller den: vanta 5 min och prova en gang till; faller den igen: STOPP, bara TJ (skriv 'Omstart av Macen behovs'). Skriv BASLINJE.
Nyckelord: BASLINJE.

## TI — kontroll i produktion
1. e2e_prod.py utan --skicka mot https://startklart.ai for 0160 LAHÄLL 12:9, 0188 MARUM 8:32, 0115 HACKSTA 1:14, 0117 MARGRETELUND 13:4, 0162 MENJA :6, utdata till output/e2e_prod_460/{kod}/. Godkant per kommun: forhandsvisning ok, fasadritning i zip, guide 1 sida (Danderyd hogst 2), sista sidan visar handlingarna. goto-timeout: hogst 3 forsok per kommun, redovisa antal.
2. Ur zip for 0160 (invandig): fasadritningen till PNG (PyMuPDF, 200 dpi) fasad_0160.png — 'Fasad mot öster (A)', skorstenen pa ostra sidan i gavelvyn, A/B-pilar slutar utanfor vaggen, textblocket vagratt uppe till hoger, 'NVI 3000' kvar, ingen text overlappar. Kontrollplanen till kp_0160.png — kundguidens design, kallrad som lasbar text (ingen '{'), inga ord rinner in i nasta kolumn.
3. Genom webbgranssnittet, eldstadsflodet Taby LAHÄLL 12:9 (filer i output/e2e_prod_460/extra/), KUNDFLODE som i produktion:
   - steg3_reglage_dator_1440.png och steg3_reglage_iphone.png (390x844): hojdreglaget for skorstenen over tak med 1,0 m forvalt, flytta till 1,5 m och visa att vardet andras.
   - steg3_befintlig_iphone.png: befintlig skorsten vald, hojdreglaget visas med 1,0 m.
   - detaljruta_dator_1440.png och detaljruta_iphone.png: 'enligt branschstandard' + oppnad ruta 'Visa detaljer for branschstandard' med den egna ritningen (svg), texten 'Tryck på bilden för att se den i full storlek.' pa iPhone; inget foto.
4. Rivningsflodet Taby LAHÄLL 12:9 genom webbgranssnittet: valj byggnad pa kartan -> rivning_bedomning.png visar byggnadsarean ifylld ur vald byggnad (ange vardet) och 'PBL 9 kap.' i bedomningen; utan vald byggnad: rivning_utan_byggnad.png (faltet tomt och tvingande; skriv exakt vilken text/banner som visas).
Oppna alla bilder med Read och beskriv dem.
Nyckelord: e2e_prod_460.

## TJ — avslut
STATUS.md: '## Session 460 (2026-11-09) — Kontroll av produktion efter deploy 454' overst med resultat per kommun och punkterna 2-4, 'Senast uppdaterad: 2026-11-09 (session 460)', under 20000 byte, test_docs_storlek passerar. Commit 'docs: kontroll av produktion (session 460)' + push main. python3 scripts/kontrollera_integritet.py, python3 scripts/spegla_docs.py, bash scripts/server.sh status (stoppad). Sist: python3 scripts/granska.py --session 460 --bas <HEAD fran TH, alla 40 tecken kopierade>. Skriv darefter rapporten. VPS: ej kontrollerad.
Nyckelord: granska.
