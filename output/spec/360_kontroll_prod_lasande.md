# Session 360 — Deploy-kontroll (bara lasning) av produktion 31a1a7b efter deploy 359: e2e fem kommuner + bilder av nya steg 1 (riktig karta), steg 3 (omrade A, pilar, innervaggsfraga) och planritningens PDF. Ingen deploy. Max 2026-11-02: Macen nystartad for kontrollen.

Las om den har filen efter varje kontextsammanfattning. Rapportera under FC, FD, FE, exakt de och inga andra.

## Regler
- Las CLAUDE.md, STATUS.md, docs/ref/ko.md, output/korningar/359/rapport.md och output/spec/351_kontroll_prod_lasande.md (mall) forst. All korning via bash scripts/k.sh. Ra utdata under varje beteckning.
- Ingen kod andras. Bara STATUS.md och docs/ under FE.
- INGA kommandon mot servern: ingen ssh, ingen scp, ingen docker. Tillatet mot produktion: GET, scripts/e2e_prod.py utan --skicka via omslag (som output/e2e_prod_351, samma flaggor; e2e-koden lases bara ur lokal_hemligt/pilotkod_e2e.txt och visas aldrig), Playwright genom webbgranssnittet (kod inmatad i pilotrutan som e2e_prod.py gor). Inga andra direkta API-anrop. Mot Neon bara SELECT. Stang ALDRIG av TLS-verifiering.
- Inga mejl. Hemligheter skrivs aldrig ut.
- INGEN testsvit och ingen lokal server fore kontrollen (Macen nystartad 2026-11-02; sviten slar ut Chrome).
- Chrome mot produktion ALLTID med args=['--no-proxy-server'], channel='chrome', wait_until='domcontentloaded'. Leaflet fran unpkg.com ska laddas pa riktigt (ingen mock); nas unpkg.com inte: redovisa som AVVIKELSE.
- Fel: redovisa och foresla, ratta inte. Status OK bara nar det provats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. En bild ar bevis forst nar du oppnat den med Read och beskrivit den.
- Anvand aldrig ScheduleWakeup, Monitor eller run_in_background; avsluta aldrig turen medan nagot kor. Dod aldrig processer utanfor Playwrights egen Chromium. Egna hjalpskript under output/e2e_prod_360/. Commit och push utan fraga. Avsluta utan fragor.

## FC — forkontroll
Baslinje enligt CLAUDE.md. git switch main, git pull --ff-only, HEAD = origin/main = f1ee19f (visa). output/ko/359/KLAR ska finnas. python3 -m scripts.chrome_preflight (EN gang; faller den: vanta 5 min och prova en gang till; faller den igen: STOPP, bara FE). Skriv BASLINJE.
Nyckelord: BASLINJE.

## FD — kontroll i produktion
1. e2e_prod.py utan --skicka mot produktionen for 0160 LAHÄLL 12:9, 0188 MARUM 8:32, 0115 HACKSTA 1:14, 0117 MARGRETELUND 13:4, 0162 MENJA :6, utdata till output/e2e_prod_360/{kod}/. Godkant per kommun: forhandsvisning: ok, fasadritning i zip, guide 1 sida (Danderyd hogst 2), sista sidan visar handlingarna. 0188 utan rokrorsklick.
2. Genom webbgranssnittet, iPhone 390x844 (filer i output/e2e_prod_360/extra/), eldstadsflodet Taby, Trakt 'Lahäll', Nummer skrivet '12,9' med tangentbordet:
   - steg1_nummer_iphone.png: faltet visar '12:9'.
   - steg1_karta_iphone.png: efter Sok — RIKTIG karta (flygbild eller gra bakgrund med byggnader), vald byggnad rod, kortet 'Vald byggnad' neutralt (hus, ingen kran/varning), Fastighetstyp och Antal vaningar under.
   - steg1_fel_iphone.png: 'Nästa' utan vald byggnad (om ingen ar forvald) -> felet 'Välj byggnaden där eldstaden ska installeras.'; ar en byggnad forvald: skriv det.
   - steg2_rokkanal_iphone.png: 'Ny utanpåliggande skorsten' grå med 'Kommer snart' pa egen rad, rubriken hel.
   - steg3_omrade_iphone.png: eldstaden placerad, ett omrade A, tva pilar 'N,N m', fragan 'Finns det en innervägg inom område A?'.
   - steg3_ja_iphone.png: Ja -> Framför + Vänster valda, linjerna ritade, materialfragan synlig.
   - steg3_dra_iphone.png: eldstaden dragen mot ytterväggen -> stannar vid den streckade linjen, pil '0,0 m'.
   - steg3_zooma_ut_iphone.png: efter klick pa eldstaden inzoomat, knappen 'Zooma ut'.
   Norrtalje MARUM 8:32: steg2_0188_iphone.png utan rokrorsdiameter.
   Planritningens PDF ur 0160-korningen i punkt 1 (eller fran UI-flodet) renderad med PyMuPDF till planritning_0160.png: pilar, omrade A, raden om innervagg, rumsnamn med a/a/o, inga overlapp.
   Oppna alla bilder med Read och beskriv dem.
3. Dator 1280x900: eldstadsflodet steg 1 med karta (steg1_karta_dator.png).
Nyckelord: e2e_prod_360.

## FE — avslut
STATUS.md: '## Session 360 (2026-11-02) — Kontroll av produktion efter deploy 359' overst med resultat per kommun och punkterna 2-3, 'Senast uppdaterad: 2026-11-02 (session 360)', under 20000 byte, test_docs_storlek passerar. Commit 'docs: kontroll av produktion (session 360)' + push main. python3 scripts/kontrollera_integritet.py, python3 scripts/spegla_docs.py, bash scripts/server.sh status (stoppad). Sist: python3 scripts/granska.py --session 360 --bas <HEAD fran FC, alla 40 tecken kopierade>. Skriv darefter rapporten. VPS: ej kontrollerad.
Nyckelord: granska.
