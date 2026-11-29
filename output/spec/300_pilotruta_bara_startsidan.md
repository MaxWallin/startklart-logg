# Session 300 — Rattning efter 292 (i produktion sedan deploy 298): startsidans pilotruta visas ocksa overst i floden. Ingen deploy.

Claudes granskning 2026-10-27 av output/e2e_prod_298/0160/steg4.png (produktion 331d4fe): i eldstadsflodet visas overst en ruta med texten 'Du ar en del av piloten for StartKlart...' och direkt under den flodets egen ruta 'Pilot' med samma text — dubbel pilotruta. Fore 292 (output/e2e_prod_283/0160/steg4.png) fanns bara flodets egen ruta. Samma sak syns i rivningsflodet i 292:s och 293:s bilder (rutan 'Under piloten skickar kunden...' overst). Max beslut 2026-10-27 punkt 5 gallde startsidan, inte floden. Detta ar en rattning mot godkant krav.

Ersatter 299 (AVBRUTEN 17:45Z: Max startade om datorn mitt i korningen). Andringar som 299 lamnat okommitterade i arbetskatalogen far tas over: visa git status och git diff --stat i XG, granska dem och fortsatt fran dem eller aterstall med git checkout -- <fil> (redovisa vilket). Inget annat okommitterat far finnas (STOPP).

Las om den har filen efter varje kontextsammanfattning. Rapportera under XG, XH, XI, exakt de och inga andra.

## Krav
1. Startsidans pilotruta (pilot-kodruta + pilot-info fran 292) visas bara pa startsidan. I eldstads- och rivningsflodet (och /pilotkoder) som fore 292: ingen startsideruta overst; flodets egen ruta oforandrad.
2. Startsidan oforandrad mot 292 (en ruta utan kod, bara texten med kod). Pilotsparren oforandrad.
3. Bilder (lokal server med PILOTSPARR=1 och testkod, riktigt flode): startsidan utan/med kod, eldstad steg 4 och rivning sista sidan med kod, dator + iPhone 390x844 -> output/korningar/300/*.png; las och beskriv (antal pilotrutor per sida).

## Regler
Som 292_rivning_varning_pilotruta.md ## Regler (las den). Inget befintligt test andras, tas bort eller skippas (inte heller 292:s); nya tester i tests/test_pilotruta_bara_startsidan_300.py. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT.

## XG — baslinje
git switch main, git status, git diff --stat (se ovan), git pull --ff-only, HEAD = origin/main (visa). python3 -m scripts.chrome_preflight en gang (redovisa; datorn ar nyss omstartad). Baslinje enligt CLAUDE.md. Visa med grep var pilot-info/pilot-kodruta ligger i static/index.html (inne i startsidans vy eller utanfor alla vyer) och hur pilot.js visar/doljer dem. Skriv BASLINJE.

## XH — rutan bara pa startsidan
Krav 1-3. Nyckelord: pilot-info.

## XI — tester och avslut
tests/test_pilotruta_bara_startsidan_300.py (Playwright, PILOTSPARR=1, testkod): startsidan har exakt en synlig startsideruta; i eldstadsflodet och rivningsflodet ar pilot-info och pilot-kodruta inte synliga och flodets egen pilotruta finns en gang; dator och iPhone. Hela sviten mot nystartad server: 'bash scripts/k.sh bash -c "nohup python3 -m pytest tests/ -q > /tmp/svit_300.log 2>&1 & disown"', vanta med 'bash scripts/k.sh python3 -c "import time; time.sleep(500)"' + tail tills slutraden finns. Mal 0 fel; instabilt = AVVIKELSE med namnet. Commit med STATUS.md i SAMMA commit ('## ⏳ Session 300 (2026-10-27) — ...' overst, 'Senast uppdaterad: 2026-10-27 (session 300)'), under 20000 byte, test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 300 --bas <HEAD fran XG> sist; rapporten aven till output/korningar/300/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
