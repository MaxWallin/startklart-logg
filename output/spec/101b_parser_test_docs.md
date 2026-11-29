# Session 101 — Rött test, nummerformat i parsern, dokumenten för session 100, synlig kontroll av knappen. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna R1–R8, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md och STATUS.md först, och docs/ref/produktregister_dop.md före R3. Hitta filer med grep.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except. HTML-filer: UTF-8.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning, ordagrant ur logs/k.log. Skriv aldrig en platshållare i stället för utdata.
- Högst 60 rader per Write eller Edit.
- startklart/generators/kundguide_layout.py ändras inte.
- Inga riktiga mejl. Ingen deploy. Mot Neon endast SELECT. Mot R2 endast läsning. Inget skript körs med --apply.
- De enda kommandona mot servern är de två läsande i R2, ordagrant som de står.
- Testadress är exakt info@startklart.ai.
- Tester som bevisar en rättning får inte bygga på påhittade dictar. Värdet ska komma samma väg som i produkten.
- Kan en punkt inte göras: skriv EJ KÖRD med orsak. Hitta inte på utdata och byt inte ut punkten mot något annat.
- Gör inget utöver det som står här. Fel du upptäcker på vägen redovisas, de rättas inte.
- Commit och push görs utan fråga. Avsluta efter rapporten, utan frågor.

## Bakgrund (granskning av output/e2e_100/ och output/docs/ efter session 100)
Godkänt: Overpass är borta och situationsplanerna är oförändrade byte för byte, fasadritningarna heter _1 och _2 i zip-filen, mejlet och guiden, de bantade dokumenten är på plats.
Fem brister:
1. tests/test_dop_meta_f3.py faller sedan numren skrevs till registret i session 99. Sviten ska vara grön före nästa deploy.
2. STATUS.md och filerna under docs/ref/ är oförändrade efter session 100. Session 100 saknas i STATUS.md och den nya koden är inte beskriven. Avsnittet 'Dokumentregler' följdes inte.
3. output/e2e_100/skickat.png visar första steget i guiden (fastighetssökningen), inte resultatsidan. Knappen 'Skickat' har alltså aldrig setts.
4. Mätningen i N6 gav 6,3 sekunder med tom cache. Det förklarar inte att sökningen i produktion tog över 60 sekunder i session 99. Orsaken är okänd.
5. output/e2e_100/dop_textrader.txt visar tre nummerformat som parsern inte läser:
- Contura med mellanslag eller & i modelldelen: 'Nr Ci8 B-CPR-250801', 'Nr Ci8 FS L&R-CPR-250801', 'Nr. Ci8 Cosi-CPR-220901'.
- Jøtul: 'Nr CPR-F170-21052025'. Datumet är dag, månad, år med åtta siffror.
- Jøtul, äldre dokument: 'DoP F602eco-CPR-280319', där mellanslag är tecknet \x03 och bindestreck är tecknet U+0372.

## R1 — baslinje
bash scripts/k.sh --ny git status, git log --oneline -3 (HEAD ska vara 2ca60bb, annars STOPP), pytest-slutrad (förväntat ett fallande test: test_dop_meta_f3).

## R2 — sökningen som tog över 60 sekunder (endast läsning)
Kör exakt detta och spara utdata i output/e2e_101/prod_logg_sokning.txt:
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 2026-10-07T10:36:00Z --until 2026-10-07T10:39:00Z web 2>&1'
Känner servern inte igen --until, kör i stället exakt:
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 2026-10-07T10:36:00Z web 2>&1 | head -300'
Visa raderna. Redovisa vad som hände mellan 10:36:33 och 10:37:33 UTC: kom anropet POST /fastighet/search fram, vilken status fick det, och hur lång tid tog det. Dra ingen slutsats som raderna inte visar. Är loggen tom för tiden: skriv det.

## R3 — nummerformaten
Visa först parserns funktion för utgåvans nummer och extrahera_dop_datum.
Regel:
- Före läsning byts \x03 mot mellanslag och U+0372 mot bindestreck.
- 'Nr' eller 'Nr.' följt av '<kod>-CPR-<sex siffror>' i slutet av raden, där koden får innehålla bokstäver, siffror, mellanslag och & (högst 30 tecken). Datumet är år, månad, dag, som i dag.
- 'Nr' eller 'Nr.' följt av 'CPR-<kod>-<åtta siffror>' i slutet av raden. Datumet är dag, månad, år.
- Formatet 'DoP <kod>-CPR-<sex siffror>' ger numret men inget datum.
- En rad som innehåller 'Testrapport' läses aldrig som utgåvans nummer.
- Ett datum som inte är ett giltigt datum mellan 2013-07-01 och i dag ger inget datum.
Tester mot de verkliga PDF-filerna ur R2: cab3b532ad89 ger 'Ci8 B-CPR-250801' och 2025-08-01; 0bfa799158bf ger 'Ci8 FS L&R-CPR-250801'; c03434384052 ger 'Ci8 Cosi-CPR-220901' och 2022-09-01; a01add003ce3 ger 'CPR-F170-21052025' och 2025-05-21; d4871550c9ad ger 'CPR-F620-16072025' och 2025-07-16; bfacc2c5223b (Contura i8) ger fortfarande 'Ci8-CPR-251015' och 2025-10-15.
Kontroll mot registret, endast läsning: för varje rad som redan har dop_nummer och ett dokument i R2, läs numret med den nya parsern och jämför. Skriv output/e2e_101/parser_mot_register.csv (produkt_id, varumarke, modell, en_standard, sha12, registrets nummer, parserns nummer, lika). Visa antal lika och olika, och alla olika rader. Olika rader ändras inte.
Kör sedan python3 scripts/backfill_dop_nummer.py utan flaggor, med csv-filen i output/e2e_101/dop_nummer_forslag.csv. Visa antal per utfall, orsak och varumarke, och exakt N. Förväntat ungefär 49 FORSLAG (7 Contura, 42 Jøtul).

## R4 — det röda testet
tests/test_dop_meta_f3.py ska hålla oavsett om registret har numret: (a) den verkliga raden för Contura i8 ger dop_datum '2025-10-15'; (b) samma rad med dop_nummer borttaget ur en kopia ger '2025-10-15' ur den verkliga PDF-filen. Visa testet grönt.

## R5 — knappen 'Skickat' på den synliga resultatsidan
Kör webbläsaren lokalt för 0160 LAHÄLL 12:9 fram till resultatsidan (MEJL_AKTIV=1, Contura i8, invändig, samma kund och montör som förut). Ersätt svaret från /api/mejl/skicka i webbläsaren, så att inget mejl skickas. Tryck på förhandsvisa och på Skicka. Spara i output/e2e_101/webb_0160/: efter_utskick.png (hela sidan), efter_utskick_text.txt (knappens text och tillstånd, kvittot, länken 'Skicka igen'), och efter ett tryck på 'Skicka igen': skicka_igen.png och skicka_igen_text.txt. Förväntat: knappen 'Skickat' är inaktiv och syns i bilden, länken syns, och efter trycket är knappen aktiv med texten 'Skicka underlaget till kunden'. Visa textfilerna. Stämmer det inte: skriv AVVIKELSE, rätta inte.

## R6 — dokumenten
Följ 'Dokumentregler' i CLAUDE.md:
- STATUS.md får avsnitt för session 100 och session 101, senast överst. De äldsta flyttas till docs/status_arkiv.md, överst, så att tre sessioner står kvar (101, 100, 99). Uppdatera 'Nästa' och 'Kända rester' så att de stämmer.
- Det som session 100 och 101 lade till beskrivs i rätt fil under docs/ref/: scripts/varm_kartdata.py, scripts/dop_textrader.py, knappen efter utskick, fasadritningarnas namn, att Overpass är borttaget, nummerformaten i parsern, och de nya testfilerna i docs/ref/tester.md.
- CLAUDE.md ändras bara om en arbetsregel ändras.
Visa: head -14 STATUS.md, wc -c för CLAUDE.md, STATUS.md och filerna under docs/ref/, och git diff --stat för dokumenten.

## R7 — hela sviten
Var och en med egen utdata: pytest-slutrad med lokal server igång (inget test får falla), python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py.

## R8 — commits, spegling, städning
Kod + push. Därefter dokumenten med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Visa git show --stat HEAD (STATUS.md ska finnas med). Sedan python3 scripts/spegla_docs.py, cat output/docs/git_log.txt och lsof -ti:8000, som ska vara tom. Ingen deploy.
