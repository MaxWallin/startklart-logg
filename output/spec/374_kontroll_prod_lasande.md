# Session 374 — Deploy-kontroll (bara lasning) av produktion 0af7e1f efter deploy 373: e2e fem kommuner + bilder av steg 3 pa dator och iPhone (flamma, A, pilar, '< 1 m', horn) och planritningens PDF, samt nya bilder till presentationen 2026-11-05. Ingen deploy. Max 2026-11-03 15:2x: Macen omstartad for kontrollen.

Las om den har filen efter varje kontextsammanfattning. Rapportera under GX, GY, GZ, exakt de och inga andra.

## Regler
- Las CLAUDE.md, STATUS.md, docs/ref/ko.md, output/korningar/373/rapport.md och output/spec/365_kontroll_prod_lasande.md (mall) forst. All korning via bash scripts/k.sh. Ra utdata under varje beteckning.
- Ingen kod andras. Bara STATUS.md och docs/ under GZ.
- INGA kommandon mot servern: ingen ssh, ingen scp, ingen docker. Tillatet mot produktion: GET, scripts/e2e_prod.py utan --skicka via omslag (som output/e2e_prod_365/kor.py, samma flaggor; e2e-koden lases bara ur lokal_hemligt/pilotkod_e2e.txt och visas aldrig), Playwright genom webbgranssnittet (kod inmatad i pilotrutan som e2e_prod.py gor). Inga andra direkta API-anrop. Mot Neon bara SELECT. Stang ALDRIG av TLS-verifiering.
- Inga mejl. Hemligheter och pilotkoder skrivs aldrig ut och syns aldrig i bilderna (bilder tas forst efter pilotrutan).
- INGEN testsvit och ingen lokal server fore kontrollen (Macen nystartad; sviten slar ut Chrome).
- Chrome mot produktion ALLTID med args=['--no-proxy-server'], channel='chrome', wait_until='domcontentloaded'. Leaflet laddas pa riktigt (ingen mock); nas unpkg.com inte: AVVIKELSE.
- Fel: redovisa och foresla, ratta inte. Status OK bara nar det provats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. En bild ar bevis forst nar du oppnat den med Read och beskrivit den. Beskriv allt, aven det som ser fel ut (overlapp, eldstad utanfor huset, avklippt text).
- PDF-bilder ENDAST ur zip fran /api/generate/eldstad (via e2e_prod.py eller UI-flodet), aldrig direktskript.
- Anvand aldrig ScheduleWakeup, Monitor eller run_in_background; avsluta aldrig turen medan nagot kor. Dod aldrig processer utanfor Playwrights egen Chromium. Egna hjalpskript under output/e2e_prod_374/. Commit och push utan fraga. Avsluta utan fragor.

## GX — forkontroll
Baslinje enligt CLAUDE.md. git switch main, git pull --ff-only, HEAD = origin/main = 27c7322 (visa, alla 40 tecken). output/ko/373/KLAR ska finnas. python3 -m scripts.chrome_preflight (EN gang; faller den: vanta 5 min och prova en gang till; faller den igen: STOPP, bara GZ). Skriv BASLINJE.
Nyckelord: BASLINJE.

## GY — kontroll i produktion
1. e2e_prod.py utan --skicka mot produktionen for 0160 LAHÄLL 12:9, 0188 MARUM 8:32, 0115 HACKSTA 1:14, 0117 MARGRETELUND 13:4, 0162 MENJA :6, utdata till output/e2e_prod_374/{kod}/. Godkant per kommun: forhandsvisning: ok, fasadritning i zip, guide 1 sida (Danderyd hogst 2), sista sidan visar handlingarna. 0188 utan rokrorsklick.
2. Genom webbgranssnittet, eldstadsflodet Taby LAHÄLL 12:9 (filer i output/e2e_prod_374/extra/):
   - steg3_dator_1440.png (1440x900 dsf 2): eldstaden mitt i rummet; flamman PA eldstaden, A vid omradet, tva pilar med etiketter vid pilarna. Mat i sidan: flammans mitt mot eldstadens mitt (<= 2 px).
   - steg3_innervagg_dator_1440.png: Ja + Framför + Vänster -> tva pilar '< 1 m' till innerväggarna.
   - steg3_horn_iphone.png (390x844): eldstaden dragen till ett horn -> pilar '0,0 m' och raden 'Yttervägg inom 1 m: ... 0 cm' (samma varde).
   - steg3_innervagg_iphone.png: Ja + Framför -> pil '< 1 m' till innerväggen.
   Planritningens PDF ur samma floden (horn och Framför+Vänster) renderad med PyMuPDF: plan_horn.png, plan_fv.png — rumsnamn, A och etiketter helt inom huset.
3. Nya bilder till presentationen 2026-11-05 (dator 1440x900 dsf 2, output/e2e_prod_374/presentation/): pres_steg3_placering.png (eldstad mitt i rummet, omrade A, tva pilar) och pres_planritning.png (forsta sidan ur 0160-zip, 200 dpi). Ingen pilotkod i bild.
Oppna alla bilder med Read och beskriv dem.
Nyckelord: e2e_prod_374.

## GZ — avslut
STATUS.md: '## Session 374 (2026-11-03) — Kontroll av produktion efter deploy 373' overst med resultat per kommun och punkterna 2-3, 'Senast uppdaterad: 2026-11-03 (session 374)', under 20000 byte, test_docs_storlek passerar. Commit 'docs: kontroll av produktion (session 374)' + push main. python3 scripts/kontrollera_integritet.py, python3 scripts/spegla_docs.py, bash scripts/server.sh status (stoppad). Sist: python3 scripts/granska.py --session 374 --bas <HEAD fran GX, alla 40 tecken kopierade>. Skriv darefter rapporten. VPS: ej kontrollerad.
Nyckelord: granska.
