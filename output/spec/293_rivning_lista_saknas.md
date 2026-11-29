# Session 293 — Rattning efter 292: rivningens sista sida listar Materialinventering som 'Klar / Ladda ner' fast den saknas i zip. Ingen deploy.

Claudes granskning 2026-10-27 av output/korningar/292/sistasidan_utan_material_dator.png: varningen 'Materialinventering saknas i paketet...' visas och zip har 4 filer, men listan GENERERADE HANDLINGAR visar samtidigt raden Materialinventering med 'Klar' och 'Ladda ner'. Sidan motsager sig sjalv. Regel i produkten: resultatsida, mejl och guide visar samma filer ur samma funktioner (saknade_handlingar, upload.py). Detta ar en rattning mot godkant krav (Max 2026-10-27 punkt 4).

Las om den har filen efter varje kontextsammanfattning. Rapportera under WK, WL, WM, exakt de och inga andra.

## Krav
1. Listan pa rivningens sista sida byggs ur samma kalla som zip-filens medlemmar och saknade_handlingar. En handling som inte ligger i zip visas aldrig som 'Klar' och har ingen 'Ladda ner'-lank. Materialinventering som saknas: raden visas med status 'Saknas' (gul/varningsfarg som ovriga varningar) utan lank, eller tas bort ur listan om det ar sa ovriga saknade handlingar visas i dag — valj det som redan galler for andra saknade handlingar och redovisa valet.
2. Ladda ner-lanken for materialinventering ska inte heller ge en fil nar den saknas (ingen 200 med gammal/tom fil).
3. Varningen fran 292 och allt annat i 292 oforandrat. Med materialsteget gjort: som i dag (5 filer, raden Klar).

## Regler
Som 292_rivning_varning_pilotruta.md ## Regler (las den). Inget befintligt test andras, tas bort eller skippas (inte heller 292:s); nya tester i tests/test_rivning_lista_293.py. Bilder ur riktigt flode (samma vag som output/korningar/292/skarmbilder.py, utan_material via det satt kunden kan hoppa over steget; redovisa vilket).

## WK — baslinje
Krav output/ko/292/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Visa med grep var listan pa sista sidan byggs (static/js/rivning.js) och varifran den far sina rader. Skriv BASLINJE.

## WL — listan ur samma kalla
Krav 1-2. Bilder sista sidan med/utan materialsteget, dator + iPhone 390x844 -> output/korningar/293/*.png; las och beskriv (antal rader, status, lankar, antal filer i zip). Nyckelord: Saknas.

## WM — tester och avslut
tests/test_rivning_lista_293.py: utan materialsteget har raden Materialinventering ingen Ladda ner och inte texten Klar, zip saknar filen, listans 'Klar'-rader = zip-medlemmarna; med materialsteget 5 Klar-rader. Hela sviten mot nystartad server: 'bash scripts/k.sh bash -c "nohup python3 -m pytest tests/ -q > /tmp/svit_293.log 2>&1 & disown"', vanta med 'bash scripts/k.sh python3 -c "import time; time.sleep(500)"' + tail tills slutraden finns. Mal 0 fel; instabilt = AVVIKELSE med namnet. Commit med STATUS.md i SAMMA commit ('## ⏳ Session 293 (2026-10-27) — ...' overst, 'Senast uppdaterad: 2026-10-27 (session 293)'), under 20000 byte, test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 293 --bas <HEAD fran WK> sist; rapporten aven till output/korningar/293/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
