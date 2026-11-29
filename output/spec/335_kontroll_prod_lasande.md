# Session 335 — Deploy-kontroll (bara lasning) av produktion bc7665d efter deploy 334: e2e fem kommuner + steg 3 pa iPhone + 0117 med eldstaden invid ytterväggen. Ingen deploy. Godkand av Max i chatten 2026-10-30 17:20 (Macen omstartad; kontrollen var aviserad).

Las om den har filen efter varje kontextsammanfattning. Rapportera under BV, BW, BX, exakt de och inga andra.

## Regler
- Las CLAUDE.md, STATUS.md, docs/ref/ko.md, output/korningar/334/rapport.md och output/spec/276_kontroll_prod_lasande.md (mall) forst. All korning via bash scripts/k.sh. Ra utdata under varje beteckning.
- Ingen kod andras. Bara STATUS.md och docs/ under BX.
- INGA kommandon mot servern: ingen ssh, ingen scp, ingen docker. Tillatet mot produktion: GET, scripts/e2e_prod.py utan --skicka via omslag (som output/e2e_prod_328/kor.py, samma flaggor; e2e-koden lases bara ur lokal_hemligt/pilotkod_e2e.txt och visas aldrig), Playwright genom webbgranssnittet (kod inmatad i pilotrutan som e2e_prod.py gor). Inga andra direkta API-anrop. Mot Neon bara SELECT. Stang ALDRIG av TLS-verifiering.
- Inga mejl. Hemligheter skrivs aldrig ut.
- INGEN testsvit och ingen lokal server fore kontrollen (Macen omstartad 2026-10-30 ca 17:15; sviten slar ut Chrome).
- Chrome mot produktion ALLTID med args=['--no-proxy-server'], channel='chrome', wait_until='domcontentloaded'.
- Fel: redovisa och foresla, ratta inte. Status OK bara nar det provats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. En bild ar bevis forst nar du oppnat den med Read och beskrivit den.
- Anvand aldrig ScheduleWakeup eller Monitor; avsluta aldrig turen medan nagot kor. Dod aldrig processer utanfor Playwrights egen Chromium. Commit och push utan fraga. Avsluta utan fragor.

## BV — forkontroll
Baslinje enligt CLAUDE.md. git switch main, git pull --ff-only, HEAD = origin/main = 304ae95 (visa). output/ko/334/KLAR ska finnas. python3 -m scripts.chrome_preflight (EN gang; faller den: vanta 5 min och prova en gang till; faller den igen: STOPP, bara BX). Skriv BASLINJE.

## BW — kontroll i produktion
1. e2e_prod.py utan --skicka mot https://startklart.ai for 0160 LAHÄLL 12:9, 0188 MARUM 8:32, 0115 HACKSTA 1:14, 0117 MARGRETELUND 13:4, 0162 MENJA :6, utdata till output/e2e_prod_335/{kod}/. Godkant per kommun: forhandsvisning: ok, fasadritning i zip, guide 1 sida (Danderyd hogst 2), sista sidan visar handlingarna.
2. Genom webbgranssnittet, iPhone 390x844 (filer i output/e2e_prod_335/extra/): eldstad 0117, steg 3: placera eldstaden med ett klick precis innanfor ytterväggens inre linje (baksidan mot väggen). Ta bilder: zoomat lage (iphone_zoom_invid.png) - flamma i stallet for E, A/B/C som text i skuggade omraden, INGEN fraga for omrade A och kortet 'Område A: yttervägg X cm' med X <= 10; efter 'Visa hela huset' (iphone_hela.png). Svara Nej pa B och C, kontrollera att bada valen syns samtidigt (iphone_val.png). Generera handlingar; las planritningens PDF ur zip med PyMuPDF: 'bakom yttervägg' med X cm (X <= 10), ingen 'innervägg' bakom; rendera till extra/0117_planritning_invid.png och oppna med Read. Las fasadritningens PDF: 'Skorsten över takbeläggning'.
3. Samma klick pa dator 1280x900: ingen zoom, ingen knapp 'Visa hela huset', ingen A-fraga (dator_invid.png).
4. Eldstad 0117 mitt i rummet pa iPhone: A/B/C-fragor visas, bokstaverna i sina omraden (iphone_mitt.png).
Nyckelord: e2e_prod_335.

## BX — avslut
STATUS.md: '## Session 335 (2026-10-30) — Kontroll av produktion efter deploy 334' overst med resultat per kommun och punkterna 2-4, 'Senast uppdaterad: 2026-10-30 (session 335)', under 20000 byte, test_docs_storlek passerar. Commit 'docs: kontroll av produktion (session 335)' + push main. python3 scripts/kontrollera_integritet.py, python3 scripts/spegla_docs.py, bash scripts/server.sh status (stoppad). Sist: python3 scripts/granska.py --session 335 --bas <HEAD fran BV>. Skriv darefter rapporten. VPS: ej kontrollerad.
Nyckelord: granska.
