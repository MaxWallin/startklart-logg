# Session 494 — Omkorning av klicktest 492 (bara lasning) i produktion efter deploy 491 (kod 150a86c), nu med https://unpkg.com i Playwright-origins (493) och datasessionerna 490b-490f: Lahall 12:9 med eldstaden mot ostra vaggen genom riktiga klick, fasadsteget 'Fasad mot öster', skorstensregistret i kundflodet. Ingen deploy. Max 2026-11-11 14:45 B-492 'ja' (kor om klicktestet). 492 foll i steg 1 pa 'L is not defined' (unpkg saknades).

Las om den har filen efter varje kontextsammanfattning. Rapportera under YK, YL, YM, exakt de och inga andra.

## Regler
- Som output/spec/460_kontroll_prod_lasande.md ## Regler (las den) med 494 i stallet for 460, MED ETT UNDANTAG: ingen chrome_preflight (den har fallit sedan 446). Forkontrollen ar i stallet requests GET https://startklart.ai/health (200) och att Playwrights Chromium (inte Chrome-kanalen) kan oppna https://startklart.ai/ med wait_until='domcontentloaded' inom 30 s. Prova Chrome-kanalen forst med --no-proxy-server; gar den inte: Playwrights egen Chromium, redovisa vilken.
- Ingen generering utover hogst en (/api/generate/eldstad via UI-flodets Nasta-knappar), inga mejl.

## YK — forkontroll
git switch main, git pull --ff-only, HEAD = origin/main (40 tecken). output/ko/493 har KLAR och config/playwright_mcp.json innehaller https://unpkg.com (grep). Forkontrollen enligt Regler. Faller den: vanta 5 min, prova en gang till; faller igen: STOPP, bara YM ('Omstart av Macen behovs'). Skriv BASLINJE.
Nyckelord: BASLINJE.

## YL — klick i produktion
Eldstadsflodet (KUNDFLODE som i produktion), Taby LAHÄLL 12:9, invandig rokkanal, bilder till output/e2e_prod_494/:
1. Dator 1440x900: pilotkod (ur lokal_hemligt/pilotkod_e2e.txt, visas aldrig, bilder forst efter pilotrutan), sok adressen, valj byggnaden pa kartan (steg 1 — 'Vald byggnad' med fastighetstyp och 'Hämtat automatiskt från Lantmäteriet.'), Nasta. Steg 2: varumarke/modell eldstad (samma som tests/test_skorsten_sida_484.py), skorsten Premodul 150 ur registret -> lasraden 'Ur registret: innerdiameter 150 mm ...' och inga manuella skorstensfalt (steg2_skorsten.png). Oppna skorstenslistan och lista alla synliga skorstensmodeller: NVI 3000 T450 och NVI 3000 T450 Combi ska finnas (valj NVI 3000 T450 -> lasraden ska visa innerdiameter 125 mm), PERMETER 25 och PERMETER SMOOTH AIR ska INTE finnas (steg2_lista.png). Steg 3: placera eldstaden med ett klick mot ostra ytterväggen (samma lage som 484:s test), visa planritningen (steg3_placering.png). Steg 4/fasadsteget: forhandsvisningen ska visa 'Fasad mot öster' och skorstenen pa ostra sidan (steg4_fasad.png). Ga till sista sidan och generera EN gang; fasadritningen ur zip till PNG 120 dpi (fasad_prod.png).
2. iPhone 390x844: samma flode till fasadsteget, bilder steg3_iphone.png och steg4_iphone.png (ingen generering).
Varje bild oppnas med Read och beskrivs (aktivt steg i stegmataren, texter, overlapp, avklippt text, skorstenens sida).
Nyckelord: e2e_prod_494.

## YM — avslut
STATUS.md: '## Session 494 (2026-11-11) — Klicktest i produktion efter deploy 491 (omkorning)' overst med resultat per punkt, 'Senast uppdaterad: 2026-11-11 (session 494)', under 20000 byte, test_docs_storlek passerar. Commit 'docs: klicktest i produktion (session 494)' + push main. python3 scripts/spegla_docs.py, bash scripts/server.sh status (stoppad). Sist: python3 scripts/granska.py --session 494 --bas <HEAD fran YK, 40 tecken>. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
