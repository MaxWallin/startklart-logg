# Session 286 — Rattning efter 285: startsidan med korten syns utan kod (kodrutan overst), Kod-kolumn pa /pilotkoder. Ingen deploy.

Max beslut 2026-10-26 (klickval): 'Startsidan + kodruta' — startsidan med korten syns for alla, allt bakom korten kraver kod. 285:s bilder (output/korningar/285/startsidan_utan_cookie_*.png) visar bara kodrutan utan kort, och /pilotkoder visar inte koderna (285b-spec krav 3: lista med namn, kod, aktiv, senast anvand, antal). Detta ar en rattning mot godkanda krav.

Las om den har filen efter varje kontextsammanfattning. Rapportera under VH, VI, VJ, VK, exakt de och inga andra.

## Krav
1. Utan giltig cookie (PILOTSPARR PA): startsidan visas som med cookie — sidhuvud, rubriker och alla kort (Eldstad, Rivning, ovriga 'Kommer snart') — med pilotrutan fran 285 (rubrik, text, falt, Fortsatt) overst, ovanfor korten. Klick pa Eldstad- eller Rivning-kortet utan cookie: kodrutan far fokus och en kort rad 'Ange pilotkod for att fortsatta.' (fortsätta) visas i rutan; flodet oppnas inte. Efter ratt kod: rutan dold och klicket pa kortet fungerar direkt utan omladdning.
2. Med giltig cookie: startsidan som fore 285 (ingen ruta).
3. /pilotkoder: kolumnen Kod (den normaliserade koden) mellan Namn och Aktiv. Sidan anvander samma sidhuvud och stil som startsidan (StartKlart-loggan, typsnitt, knappfarg). iPhone 390x844: tabellen far inte flyta utanfor skarmen (radvis kort-layout eller horisontell rullning inom tabellen).
4. Inget annat i 285 andras (sparren, cookie, felforsok, migration, adminkod, loggar).

## Regler
Som 285b_pilotkod.md ## Regler (las den). Befintliga tester andras inte (inte heller 285:s), sparrar kringgas aldrig; nya tester i tests/test_pilotkod_ratt_286.py. Koder skrivs aldrig ut utom testkoder i testerna. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Hela sviten med nohup + disown och sleep 500 + tail i forgrunden.

## VH — baslinje
Krav output/ko/285/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Visa varfor korten doljs utan cookie i dag (grep). Skriv BASLINJE.

## VI — startsidan med kort och kodruta
Krav 1-2. Bilder (PILOTSPARR=1 lokalt): utan cookie dator + iPhone (helsida), efter klick pa Eldstad utan cookie, efter ratt testkod -> output/korningar/286/*.png; las dem och beskriv. Nyckelord: korten.

## VJ — adminsidan
Krav 3. Bilder /pilotkoder dator + iPhone med testdata. Nyckelord: pilotkoder.

## VK — tester och avslut
tests/test_pilotkod_ratt_286.py: utan cookie syns korten och rutan ovanfor (y-ordning) pa dator och iPhone; klick pa Eldstad utan cookie oppnar inte flodet och visar raden; ratt kod -> klick oppnar flodet; med cookie ingen ruta; /pilotkoder har kolumnen Kod och ingen horisontell sidrullning pa iPhone (document.scrollingElement.scrollWidth <= 390). Hela sviten mot nystartad server, mal 0 fel. Commit med STATUS.md i SAMMA commit ('## Session 286 (2026-10-26) — ...' overst, 'Senast uppdaterad: 2026-10-26 (session 286)'); test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 286 --bas <HEAD fran VH> sist; rapporten aven till output/korningar/286/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
