# Session 384 — Kartlaggning (ingen andring): rokrorsdiametern i eldstadens faktaruta, och sektionen med rokrorsvalen bort. Dagtid pa main. Ingen deploy, ingen kodandring, inget skrivs till Neon.

Max 2026-11-04 (byggs i 385 och framat):
- Contura bekraftar (inbox/dop/contura_svar_2026-11-04.md): rokrorets innerdiameter ar 150 mm for ALLA Contura-modeller med 150 mm stos. Registret ska darfor ha 150 mm som riktig uppgift for dessa (inte bara 'utvandigt stosmatt', 282).
- Rokrorsdiametern visas i modellens faktaruta (rutan med effekt, verkningsgrad, rokgastemperatur, provad enligt, DoP-nummer, vikt; Max 2026-10-18) precis som vikt och effekt.
- Sektionen under med rokrorsvalen (forifylld rad + Justera fran 282, ledtext om stosen fran 219, rokrorsfaltet fran 273) tas bort.

Las om den har filen efter varje kontextsammanfattning. Rapportera under IE, IF, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md, docs/ref/ko.md, docs/ref/rokror_contura_invandigt.md och output/spec/282_contura_stos150_forifyllning.md forst. All korning via bash scripts/k.sh. INGEN fil andras utom STATUS.md, docs/status_arkiv.md (rotation) och output/spec/384_kartlaggning_resultat.md. Bilder far tas mot LOKAL server (bash scripts/k.sh bash scripts/server.sh start|stop) med hjalpskript under output/kartlaggning_384/; oppna dem med Read. Inga tester behover koras, hela sviten kors inte. Ingen deploy, inga mejl, inga kommandon mot startklart.ai, mot Neon bara SELECT. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Status OK bara nar det provats, exakt 'Status: OK'. Commit och push utan fraga pa main. Avsluta utan fragor.

## IE — kartlaggning
git switch main, git pull --ff-only, HEAD = origin/main (visa alla 40 tecken). Baslinje enligt CLAUDE.md. Krav output/ko/383/KLAR.
1. Registret (SELECT, visa fragorna): per tillverkare antal verifierade produkter totalt, med riktig rokrorsdiameter, med bara utvandigt stosmatt (282-flaggan), utan varde. For Contura: lista modell | stos | flagga | kalla. For Jotul och ovriga: lista dem som saknar varde. Hur och var rokrorsdiametern och flaggan lagras (tabell/kolumn/specs-nyckel, kalltext) och hur tidigare inlasningar gjordes (209/210 'Deploy av data', migrations/). Foreslå exakt hur Contura-150 blir riktig uppgift med kalla 'Contura 2026-11-04' (SQL/skript, dry-run).
2. Faktarutan: fil:rad och funktion som bygger rutan (JS och route/API), hur vikt visas med '(tillverkarens uppgift)', och hur en rad 'Rökrörsdiameter 150 mm' laggs till pa samma satt.
3. Sektionen med valen: alla id/klasser/texter (#eld-rokror-wrap, stosraden, Justera, ledtexten, manuellt lage), fd.append-falt och routes som tar emot vardet, och var vardet anvands i handlingar (PDF-text, guide, mejl, per kommun, 0188 utan rokror). Vad hander med modeller UTAN varde och i manuellt lage (tillverkare/modell inskrivet for hand) om sektionen tas bort — visa vilka och hur manga, och foreslå alternativ (t.ex. faltet kvar bara nar varde saknas).
4. Bilder FORE (lokal server, KUNDFLODE=1, 0160 LAHÄLL 12:9, dator 1440x900 + iPhone 390x844): steg 2 med Contura 510 Style, med Jotul F 305 och med en modell utan varde. Beskriv.
5. Testfiler i tests/ som lasar nuvarande beteende — grep efter id, klasser OCH synliga texter ('Rökrörsdiameter', 'anslutningsstos', 'Justera', 'rokror', ledtexten) och ord i PDF-kontroller, typ: (a) fyller/klickar UI som forsvinner, (b) kontrollerar text/synlighet/antal, (c) beror inte. Kom ihag test_frontend_kontrakt.py och scripts/e2e_prod.py.
Skriv resultatet till output/spec/384_kartlaggning_resultat.md: tabell per punkt (fil | rad | typ a/b/c | vad som maste andras), forslag pa byggsessioner (data, faktaruta, sektionen bort, tester) om hogst 5 beteckningar vardera med ordning, och per session exakt rad 'Tillatna testandringar: <filer, kommaseparerade>'. Skriv KARTLAGGNING.
Nyckelord: KARTLAGGNING.

## IF — avslut
STATUS.md: '## Session 384 (2026-11-04) — Kartläggning: rökrörsdiameter i faktarutan' overst, 'Senast uppdaterad: 2026-11-04 (session 384)', under 20000 byte (rotera aldsta sessionen vid behov), test_docs_storlek passerar. Commit 'docs(session384): kartlaggning rokror faktaruta' + push main. spegla_docs.py. Server stoppad. granska.py --session 384 --bas <HEAD vid start, alla 40 tecken> sist; rapporten aven till output/korningar/384/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
