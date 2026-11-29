# Session 292 — Rivning: varning pa sista sidan nar materialinventering saknas + startsidans tva pilotrutor blir en. Ingen deploy.

Max beslut 2026-10-27 (klickfragor 4 och 5, Godkanns):
- Rivning: resolvern kraver materialinventering men den saknas i zip nar materialsteget hoppats over (277 forslag 3). Sista sidan ska da visa texten exakt: 'Materialinventering saknas i paketet. Kommunen kräver den – gå tillbaka till steget Material i byggnaden.' (unicode-escapes i Python/JS; i HTML/JSON som tecken).
- Startsidan: i dag tva pilotrutor (kodrutan fran 285/286 + den aldre 'Under piloten skickar kunden...'). De blir EN ruta: kodrutan overst, den aldre texten under i samma ruta. Med giltig cookie: bara den aldre texten (som fore 285), ingen kodruta.

Las om den har filen efter varje kontextsammanfattning. Rapportera under WG, WH, WI, WJ, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md, output/spec/286_pilotkod_rattning.md, output/spec/277_rivning_situationsplan_e2e_falt.md och relevanta docs/ref forst. All korning via bash scripts/k.sh; servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Hogst 60 rader per Write/Edit. kundguide_layout.py andras inte. data/byggr/*.json och resolverns krav andras inte. Montorsflodet (KUNDFLODE=0) och eldstadsflodet oforandrade. Pilotsparren (cookie, felforsok, /pilotkoder) oforandrad utom rutans utseende. Inget befintligt test andras, tas bort eller skippas; kraver ett befintligt test den gamla tvarutorslayouten: STOPP for den delen, redovisa testets namn (Claude fragar Max). Nya tester i tests/test_rivning_varning_pilotruta_292.py. Anvand aldrig ScheduleWakeup eller Monitor; avsluta ALDRIG turen medan nagot kor. Dod aldrig processer utanfor Playwrights egen Chromium. Stang aldrig av TLS-verifiering. Radera eller gallra inget som specen inte namner. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Ospårade startklart/data/byggnad_*/ och fi_*/ ska vara ignorerade efter 290. Status OK bara nar det provats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fraga pa main. Avsluta utan fragor.

## WG — baslinje
Krav output/ko/291/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Visa med grep var rivningens zip byggs, var saknade handlingar raknas (saknade_handlingar) och var de tva pilotrutorna finns i static/. Skriv BASLINJE.

## WH — rivning: lista och varna
1. Nar resolvern kraver materialinventering och den inte kommer med i zip: saknade_handlingar (samma funktion som resultatsida, guide och mejl anvander) listar den, och sista sidan i rivningsflodet visar varningen ovan i gul ruta (samma stil som ovriga gula rutor) ovanfor nedladdningsknappen. Nar den finns i zip: ingen varning.
2. Bilder (lokal server, riktigt flode, inte mock): sista sidan med och utan materialsteget, dator + iPhone 390x844 -> output/korningar/292/*.png; las dem och beskriv.
Nyckelord: materialinventering.

## WI — en pilotruta
Startsidan: en ruta. Utan cookie: rubrik, kodfalt, Fortsatt och darunder den aldre texten, ovanfor korten. Med cookie: bara den aldre texten. Klick pa kort utan kod beter sig som efter 286. Bilder utan/med cookie, dator + iPhone (helsida) -> output/korningar/292/; las och beskriv.
Nyckelord: pilotruta.

## WJ — tester och avslut
tests/test_rivning_varning_pilotruta_292.py: varning visas exakt med texten nar materialinventering saknas, inte nar den finns; saknade_handlingar listar den; startsidan utan cookie har exakt en pilotruta med kodfalt och den aldre texten, med cookie ingen kodruta; dator och iPhone. Hela sviten mot nystartad server: starta 'bash scripts/k.sh bash -c "nohup python3 -m pytest tests/ -q > /tmp/svit_292.log 2>&1 & disown"', vanta med 'bash scripts/k.sh python3 -c "import time; time.sleep(500)"' + tail tills slutraden finns. Mal 0 fel; instabilt = AVVIKELSE med namnet. Commit med STATUS.md i SAMMA commit ('## ⏳ Session 292 (2026-10-27) — ...' overst, 'Senast uppdaterad: 2026-10-27 (session 292)'), under 20000 byte, test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 292 --bas <HEAD fran WG> sist; rapporten aven till output/korningar/292/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
