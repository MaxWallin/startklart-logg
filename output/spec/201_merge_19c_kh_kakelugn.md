# Session 201 — Grenen natt/2026-10-19c in i main + konstruktionshandling för kakelugnar (EN 15250) utan känd vikt

Max beslut 2026-10-19 (i chatten): (3) grenen natt/2026-10-19c (259b303, session 200, bara docs) slås ihop med main; (2) värmelagrande eldstäder enligt EN 15250 (kakelugnar, massugnar) utan känd vikt räknas som tunga, så konstruktionshandling begärs. Övriga regler oförändrade: konstruktionshandling vid utanpåliggande skorsten eller KÄND vikt > 400 kg; okänd vikt för andra eldstäder = inget krav (Max 2026-10-16). Ingen deploy (kräver Max i chatten), inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT, ingen ändring i DB eller data/byggr/*.json.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under IA, IB, IC, ID, exakt de och inga andra.

## IA — baslinje och fast-forward
git switch main, git pull --ff-only, arbetskatalogen ren, HEAD = origin/main = 3f6c8fd och origin/natt/2026-10-19c = 259b303, annars STOPP. python3 scripts/baslinje.py --head 3f6c8fd. git merge --ff-only natt/2026-10-19c (går det inte: STOPP). Ingen push ännu. Skriv BASLINJE.

## IB — regeln för EN 15250 utan vikt
- Hitta med grep var kravet på konstruktionshandling beräknas (session 165/166: utanpåliggande skorsten eller vikt > 400 kg) i server och frontend, och var EN-standarden finns (specs en_standard).
- Ny regel: en_standard börjar med 'EN 15250' OCH vikt saknas → konstruktionshandling krävs, med samma handling och samma flöde som vid > 400 kg. Känd vikt för EN 15250 följer 400 kg-gränsen som förut.
- Texter: ledtexten (eld-kh-hint) blir 'Krävs vid utanpåliggande skorsten, när eldstaden väger mer än 400 kg eller när en kakelugn eller annan värmelagrande eldstad saknar viktuppgift'. Bannern i steg 3 för detta fall: 'Konstruktionshandling tillkommer — eldstaden är värmelagrande (EN 15250) och vikten är okänd.' (unicode-escape i JS/Python). Inga andra texter ändras.
- Server och frontend ska ge samma svar (samma funktion om sådan finns).
- Ny testfil tests/test_kh_en15250_201.py: EN 15250 utan vikt → krav; EN 15250 med 300 kg → inget krav; EN 15250 med 450 kg → krav; EN 16510 utan vikt → inget krav (oförändrat); utanpåliggande → krav (oförändrat). Använd verkliga produkter ur registret via SELECT om de finns (lista dem), annars fixturer.
- Befintliga tester ska passera oförändrade. Faller ett befintligt test enbart för att det använder en EN 15250-produkt utan vikt och förväntar inget krav: det är Max beslut som ändrar förväntan. Tillatna testandringar: bara sådana asserts, och varje ändring redovisas med fil, testnamn, gammal och ny rad. Alla andra fallerande tester: STOPP.
Nyckelord: EN 15250.

## IC — skärmbild
Lokal server KUNDFLODE=1, Täby LAHÄLL 12:9, välj en EN 15250-produkt utan vikt (ur listan i IB): skärmbild output/e2e_201/kh_kakelugn.png av steg 3 med bannern och av uppladdningsfältet för konstruktionshandling; öppna med Read och beskriv. Samma för en vanlig kamin utan vikt (ingen banner).
Nyckelord: kh_kakelugn.png.

## ID — svit, push och avslut
- Hela sviten (standardserver): 2293 + nya passed, 1 skipped.
- Commit 'feat(session201): konstruktionshandling for EN 15250 utan kand vikt' med STATUS.md i SAMMA commit: '## ⏳ Session 201 (2026-10-19) — ... (ej deployad)' överst och 'Senast uppdaterad: 2026-10-19 (session 201)', Session 200 markeras ihopslagen; test_docs_storlek passerar.
- Grön: git push origin main. Röd: git reset --hard 3f6c8fd och STOPP.
- spegla_docs.py. Servern stoppad. granska.py --session 201 --bas 3f6c8fd --inga-arkiv sist, rapporten efter. VPS: ej kontrollerad (inga serverkommandon). Skriv ordet granska.
