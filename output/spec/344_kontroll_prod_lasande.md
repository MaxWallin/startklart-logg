# Session 344 — Deploy-kontroll (bara lasning) av produktion a8133bf efter deploy 343: e2e fem kommuner + steg 1 faltordning pa iPhone + Uven 3. Ingen deploy. Godkand av Max i chatten 2026-10-31 (Macen omstartad for kontrollen).

Las om den har filen efter varje kontextsammanfattning. Rapportera under CZ, DA, DB, exakt de och inga andra.

## Regler
- Las CLAUDE.md, STATUS.md, docs/ref/ko.md, output/korningar/343/rapport.md och output/spec/335_kontroll_prod_lasande.md (mall) forst. All korning via bash scripts/k.sh. Ra utdata under varje beteckning.
- Ingen kod andras. Bara STATUS.md och docs/ under DB.
- INGA kommandon mot servern: ingen ssh, ingen scp, ingen docker. Tillatet mot produktion: GET, scripts/e2e_prod.py utan --skicka via omslag (som output/e2e_prod_335 eller output/e2e_prod_328/kor.py, samma flaggor; e2e-koden lases bara ur lokal_hemligt/pilotkod_e2e.txt och visas aldrig), Playwright genom webbgranssnittet (kod inmatad i pilotrutan som e2e_prod.py gor). Inga andra direkta API-anrop. Mot Neon bara SELECT. Stang ALDRIG av TLS-verifiering.
- Inga mejl. Hemligheter skrivs aldrig ut.
- INGEN testsvit och ingen lokal server fore kontrollen (Macen omstartad 2026-10-31; sviten slar ut Chrome).
- Chrome mot produktion ALLTID med args=['--no-proxy-server'], channel='chrome', wait_until='domcontentloaded'.
- Fel: redovisa och foresla, ratta inte. Status OK bara nar det provats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. En bild ar bevis forst nar du oppnat den med Read och beskrivit den.
- Anvand aldrig ScheduleWakeup, Monitor eller run_in_background; avsluta aldrig turen medan nagot kor. Dod aldrig processer utanfor Playwrights egen Chromium. Commit och push utan fraga. Avsluta utan fragor.

## CZ — forkontroll
Baslinje enligt CLAUDE.md. git switch main, git pull --ff-only, HEAD = origin/main = 32793f7 (visa). output/ko/343/KLAR ska finnas. python3 -m scripts.chrome_preflight (EN gang; faller den: vanta 5 min och prova en gang till; faller den igen: STOPP, bara DB). Skriv BASLINJE.
Nyckelord: BASLINJE.

## DA — kontroll i produktion
1. e2e_prod.py utan --skicka mot produktionen for 0160 LAHÄLL 12:9, 0188 MARUM 8:32, 0115 HACKSTA 1:14, 0117 MARGRETELUND 13:4, 0162 MENJA :6, utdata till output/e2e_prod_344/{kod}/. Godkant per kommun: forhandsvisning: ok, fasadritning i zip, guide 1 sida (Danderyd hogst 2), sista sidan visar handlingarna. Foljer e2e_prod.py inte den nya faltordningen (falt-id ar oforandrade, sa det bor ga): redovisa.
2. Genom webbgranssnittet, iPhone 390x844 (filer i output/e2e_prod_344/extra/): eldstadsflodet steg 1 med kommun Norrtälje: bild steg1_eld_iphone.png (ordningen Kommun, Trakt, Enhet, Block uppifran/vanster till hoger). Skriv Trakt 'Uven', Enhet '3', Block tomt, sok: fastigheten hittas och kartsteget visas (steg2_uven3_iphone.png). Rivningsflodet steg 1 samma ordning (steg1_rv_iphone.png). Oppna alla bilder med Read och beskriv dem.
3. Dator 1280x900: eldstadsflodet steg 1 (steg1_eld_dator.png), samma ordning.
Nyckelord: e2e_prod_344.

## DB — avslut
STATUS.md: '## Session 344 (2026-10-31) — Kontroll av produktion efter deploy 343' overst med resultat per kommun och punkterna 2-3, 'Senast uppdaterad: 2026-10-31 (session 344)', under 20000 byte, test_docs_storlek passerar. Commit 'docs: kontroll av produktion (session 344)' + push main. python3 scripts/kontrollera_integritet.py, python3 scripts/spegla_docs.py, bash scripts/server.sh status (stoppad). Sist: python3 scripts/granska.py --session 344 --bas <HEAD fran CZ, alla 40 tecken kopierade>. Skriv darefter rapporten. VPS: ej kontrollerad.
Nyckelord: granska.
