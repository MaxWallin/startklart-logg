# Session 351 — Deploy-kontroll (bara lasning) av produktion c07a90d efter deploy 350: e2e fem kommuner + nummerfaltet i steg 1 pa iPhone. Ingen deploy. Godkand av Max i chatten 2026-10-31 (Macen omstartad for kontrollen).

Las om den har filen efter varje kontextsammanfattning. Rapportera under DS, DT, DU, exakt de och inga andra.

## Regler
- Las CLAUDE.md, STATUS.md, docs/ref/ko.md, output/korningar/350/rapport.md och output/spec/335_kontroll_prod_lasande.md (mall) forst. All korning via bash scripts/k.sh. Ra utdata under varje beteckning.
- Ingen kod andras. Bara STATUS.md och docs/ under DB.
- INGA kommandon mot servern: ingen ssh, ingen scp, ingen docker. Tillatet mot produktion: GET, scripts/e2e_prod.py utan --skicka via omslag (som output/e2e_prod_335 eller output/e2e_prod_328/kor.py, samma flaggor; e2e-koden lases bara ur lokal_hemligt/pilotkod_e2e.txt och visas aldrig), Playwright genom webbgranssnittet (kod inmatad i pilotrutan som e2e_prod.py gor). Inga andra direkta API-anrop. Mot Neon bara SELECT. Stang ALDRIG av TLS-verifiering.
- Inga mejl. Hemligheter skrivs aldrig ut.
- INGEN testsvit och ingen lokal server fore kontrollen (Macen omstartad 2026-10-31 ca 17:35; sviten slar ut Chrome).
- Chrome mot produktion ALLTID med args=['--no-proxy-server'], channel='chrome', wait_until='domcontentloaded'.
- Fel: redovisa och foresla, ratta inte. Status OK bara nar det provats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. En bild ar bevis forst nar du oppnat den med Read och beskrivit den.
- Anvand aldrig ScheduleWakeup, Monitor eller run_in_background; avsluta aldrig turen medan nagot kor. Dod aldrig processer utanfor Playwrights egen Chromium. Commit och push utan fraga. Avsluta utan fragor.

## DS — forkontroll
Baslinje enligt CLAUDE.md. git switch main, git pull --ff-only, HEAD = origin/main = dc9f2fe (visa). output/ko/350/KLAR ska finnas. python3 -m scripts.chrome_preflight (EN gang; faller den: vanta 5 min och prova en gang till; faller den igen: STOPP, bara DU). Skriv BASLINJE.
Nyckelord: BASLINJE.

## DT — kontroll i produktion
1. e2e_prod.py utan --skicka mot produktionen for 0160 LAHÄLL 12:9, 0188 MARUM 8:32, 0115 HACKSTA 1:14, 0117 MARGRETELUND 13:4, 0162 MENJA :6, utdata till output/e2e_prod_351/{kod}/. Godkant per kommun: forhandsvisning: ok, fasadritning i zip, guide 1 sida (Danderyd hogst 2), sista sidan visar handlingarna. Foljer e2e_prod.py inte den nya faltordningen (falt-id ar oforandrade, sa det bor ga): redovisa.
2. Genom webbgranssnittet, iPhone 390x844 (filer i output/e2e_prod_351/extra/): eldstadsflodet steg 1, kommun T\u00e4by, Trakt 'Lah\u00e4ll', Nummer '12,9' (bild steg1_nummer_iphone.png: falten Kommun, Trakt, Nummer, inga Block/Enhet), sok: steg 2 visas med LAH\u00c4LL 12:9 (steg2_lahall_iphone.png). Danderyd, Trakt 'Menja', Nummer '6' -> steg 2 med MENJA 6 (steg2_menja_iphone.png). Tomt Nummer -> rod text 'Skriv siffrorna som i fastighetsbeteckningen, t.ex. 3:68 eller 9.' (fel_tomt_iphone.png). Rivningsflodet steg 1 med Nummer (steg1_rv_iphone.png). Oppna alla bilder med Read och beskriv dem.
3. Dator 1280x900: eldstadsflodet steg 1 med '12:9' och sok -> steg 2 (steg2_dator.png).
Nyckelord: e2e_prod_351.

## DU — avslut
STATUS.md: '## Session 351 (2026-10-31) — Kontroll av produktion efter deploy 350' overst med resultat per kommun och punkterna 2-3, 'Senast uppdaterad: 2026-10-31 (session 351)', under 20000 byte, test_docs_storlek passerar. Commit 'docs: kontroll av produktion (session 351)' + push main. python3 scripts/kontrollera_integritet.py, python3 scripts/spegla_docs.py, bash scripts/server.sh status (stoppad). Sist: python3 scripts/granska.py --session 351 --bas <HEAD fran DS, alla 40 tecken kopierade>. Skriv darefter rapporten. VPS: ej kontrollerad.
Nyckelord: granska.
