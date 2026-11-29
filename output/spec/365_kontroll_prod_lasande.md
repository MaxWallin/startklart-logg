# Session 365 — Deploy-kontroll (bara lasning) av produktion 2f80475 efter deploy 364: e2e fem kommuner + bilder av steg 1 (karta), steg 3 (omrade A, pilar fran eldstadens kant, innervagg) och planritningens PDF, samt bilder till presentationen 2026-11-05. Ingen deploy. Max 2026-11-03 '1a': Macen omstartad 07:20.

Las om den har filen efter varje kontextsammanfattning. Rapportera under FT, FU, FV, exakt de och inga andra.

## Regler
- Las CLAUDE.md, STATUS.md, docs/ref/ko.md, output/korningar/364/rapport.md och output/spec/360_kontroll_prod_lasande.md (mall) forst. All korning via bash scripts/k.sh. Ra utdata under varje beteckning.
- Ingen kod andras. Bara STATUS.md och docs/ under FV.
- INGA kommandon mot servern: ingen ssh, ingen scp, ingen docker. Tillatet mot produktion: GET, scripts/e2e_prod.py utan --skicka via omslag (som output/e2e_prod_360, samma flaggor; e2e-koden lases bara ur lokal_hemligt/pilotkod_e2e.txt och visas aldrig), Playwright genom webbgranssnittet (kod inmatad i pilotrutan som e2e_prod.py gor). Inga andra direkta API-anrop. Mot Neon bara SELECT. Stang ALDRIG av TLS-verifiering.
- Inga mejl. Hemligheter och pilotkoder skrivs aldrig ut och syns aldrig i bilderna (bilder tas forst efter pilotrutan).
- INGEN testsvit och ingen lokal server fore kontrollen (Macen nystartad; sviten slar ut Chrome).
- Chrome mot produktion ALLTID med args=['--no-proxy-server'], channel='chrome', wait_until='domcontentloaded'. Leaflet laddas pa riktigt (ingen mock); nas unpkg.com inte: AVVIKELSE.
- Fel: redovisa och foresla, ratta inte. Status OK bara nar det provats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. En bild ar bevis forst nar du oppnat den med Read och beskrivit den. Beskriv allt, aven det som ser fel ut (overlapp, eldstad utanfor huset, avklippt text).
- PDF-bilder ENDAST ur zip fran /api/generate/eldstad (via e2e_prod.py eller UI-flodet), aldrig direktskript.
- Anvand aldrig ScheduleWakeup, Monitor eller run_in_background; avsluta aldrig turen medan nagot kor. Dod aldrig processer utanfor Playwrights egen Chromium. Egna hjalpskript under output/e2e_prod_365/. Commit och push utan fraga. Avsluta utan fragor.

## FT — forkontroll
Baslinje enligt CLAUDE.md. git switch main, git pull --ff-only, HEAD = origin/main = 303c485 (visa, alla 40 tecken). output/ko/364/KLAR ska finnas. python3 -m scripts.chrome_preflight (EN gang; faller den: vanta 5 min och prova en gang till; faller den igen: STOPP, bara FV). Skriv BASLINJE.
Nyckelord: BASLINJE.

## FU — kontroll i produktion
1. e2e_prod.py utan --skicka mot produktionen for 0160 LAHÄLL 12:9, 0188 MARUM 8:32, 0115 HACKSTA 1:14, 0117 MARGRETELUND 13:4, 0162 MENJA :6, utdata till output/e2e_prod_365/{kod}/. Godkant per kommun: forhandsvisning: ok, fasadritning i zip, guide 1 sida (Danderyd hogst 2), sista sidan visar handlingarna. 0188 utan rokrorsklick.
2. Genom webbgranssnittet, iPhone 390x844 (filer i output/e2e_prod_365/extra/), eldstadsflodet Taby, Trakt 'Lahäll', Nummer skrivet '12,9':
   - steg1_karta_iphone.png: efter Sok — riktig karta, vald byggnad rod, kortet 'Vald byggnad', Fastighetstyp och Antal vaningar under.
   - steg3_omrade_iphone.png: eldstaden placerad mitt i ett rum, ett omrade A, tva pilar 'N,N m' fran eldstadens KANT (inte mitt), fragan 'Finns det en innervägg inom område A?'.
   - steg3_ja_iphone.png: Ja -> Framför + Vänster valda, etiketterna 'Innervägg' syns inzoomat, innerväggslinjerna stannar innanfor innerlinjen.
   - steg3_dra_iphone.png: eldstaden dragen mot ytterväggen -> hela rektangeln stannar innanfor den streckade linjen, pil '0,0 m', raden 'Yttervägg inom 1 m: ... 0 cm' (samma varde som pilen).
   Planritningens PDF ur 0160-korningen renderad med PyMuPDF till planritning_0160.png: pilar fran eldstadens kant, omrade A, raden om innervagg under ritningen, inga axeltexter 'meter (skala', rumsnamn med a/a/o, inga overlapp. Redovisa sarskilt om rumsnamnet ritas over ytterväggen och om en vald innervägg saknas i ritningen.
3. Bilder till presentationen 2026-11-05 (dator 1440x900, deviceScaleFactor 2, output/e2e_prod_365/presentation/): pres_steg1_karta.png (Taby LAHÄLL 12:9 efter Sok, vald byggnad rod), pres_steg2_fasad.png (fasadsteget med ritningen), pres_steg3_placering.png (eldstaden placerad, omrade A, tva pilar), pres_handlingar.png (sista sidan med handlingarna), pres_planritning.png och pres_fasadritning.png (forsta sidan ur respektive PDF i 0160-zip, 200 dpi). Samma fyra UI-bilder aven iPhone 390x844 (pres_*_iphone.png). Ingen pilotkod, inga cookies eller adressfalt med hemligheter i bild.
Oppna alla bilder med Read och beskriv dem.
Nyckelord: e2e_prod_365.

## FV — avslut
STATUS.md: '## Session 365 (2026-11-03) — Kontroll av produktion efter deploy 364' overst med resultat per kommun och punkterna 2-3, 'Senast uppdaterad: 2026-11-03 (session 365)', under 20000 byte, test_docs_storlek passerar. Commit 'docs: kontroll av produktion (session 365)' + push main. python3 scripts/kontrollera_integritet.py, python3 scripts/spegla_docs.py, bash scripts/server.sh status (stoppad). Sist: python3 scripts/granska.py --session 365 --bas <HEAD fran FT, alla 40 tecken kopierade>. Skriv darefter rapporten. VPS: ej kontrollerad.
Nyckelord: granska.
