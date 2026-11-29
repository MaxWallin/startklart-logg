# Session 202 — Hämta vikter från Conturas och Jøtuls egna sidor för eldstäder utan vikt (ingen inläsning i DB)

Max beslut 2026-10-19: vikterna för de 48 produkterna i grupp B2 (Contura 36, Jøtul 12) i docs/ref/eldstad_vikt_saknas.md hämtas från tillverkarnas egna sidor. Claude granskar resultatet; inläsning i DB är ett separat beslut av Max och görs INTE här. Även de 24 i B1 (flera värden) får försökas om samma hämtning ger en entydig vikt per modell. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT, ingen ändring i DB eller data/byggr/*.json. OpenStreetMap/Overpass irrelevant här.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under IE, IF, IG, IH, exakt de och inga andra.

## IE — baslinje
git switch main, git pull --ff-only, arbetskatalogen ren, HEAD = origin/main. Kontrollera att output/ko/201/KLAR finns (201 är klar eller stoppad; båda är OK för denna session). python3 scripts/baslinje.py --head <HEAD>. Läs docs/ref/eldstad_vikt_saknas.md och listan B1/B2 (SELECT för att få produkt-id, tillverkare, modell, en_standard). Skriv BASLINJE.

## IF — hämtning
- Använd befintliga verktyg (scripts/skorda_anvisning.py, startklart/dop/anvisning.py, scripts/hamta_saknad_vikt.py med _jotul_produktsida_vikt) i stället för nya där de räcker. Lägg till www.jotul.com och documents.jotulgroup.com i config/playwright_origins_bas.txt om det krävs; robots.txt respekteras (verktyget kollar), högst ett anrop per sekund, bara tillverkarnas egna domäner (contura.eu/www.contura.eu, jotul.com, documents.jotulgroup.com).
- Resultat till nya filer: inbox/dop/contura_anvisning_202.jsonl och inbox/dop/jotul_vikt_202.csv (befintliga inbox-filer skrivs inte över). Varje rad: produkt-id, modell, vikt_kg, källans URL, sida/fält där vikten står, hämtningstid.
- För EN 15250-produkterna (kakelugnar) särskilt: vikt från produktblad eller anvisning om den finns.
Nyckelord: vikt_kg.

## IG — granskning av resultatet
- docs/ref/eldstad_vikt_saknas.md får ett nytt avsnitt 'Hämtning 2026-10-19 (session 202)': antal med entydig vikt, antal fortfarande utan, tabell (modell, vikt, källa), alla > 400 kg markerade, och rimlighetskontroll mot samma serie med känd vikt i DB (avvikelse > 30 % flaggas).
- Fem stickprov: öppna källan igen (sparad PDF/text) och visa raden där vikten står.
Nyckelord: Hämtning 2026-10-19.

## IH — avslut
- Nya tester bara om verktygen ändras; befintliga tester oförändrade. Kör hela sviten om något i scripts/ eller startklart/ ändrats.
- Commit 'data(session202): vikter hamtade fran tillverkarna, ej inlasta' med STATUS.md i SAMMA commit ('## ⏳ Session 202 (2026-10-19) — ...' överst, 'Senast uppdaterad: 2026-10-19 (session 202)'); test_docs_storlek passerar. Push main.
- spegla_docs.py. Servern stoppad. granska.py --session 202 --bas <HEAD från IE> --inga-arkiv sist, rapporten efter. VPS: ej kontrollerad (inga serverkommandon). Skriv ordet granska.
