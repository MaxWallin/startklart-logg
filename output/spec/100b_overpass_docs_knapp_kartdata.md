# Session 100 — Overpass bort, fasadritningarnas namn, bantade dokument, knappen efter utskick, kartdata, textrader ur prestandadeklarationer. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna N1–N10, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md och STATUS.md först. Hitta filer med grep.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except. HTML-filer: UTF-8.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning, ordagrant ur logs/k.log. Skriv aldrig en platshållare i stället för utdata.
- Högst 60 rader per Write eller Edit.
- startklart/generators/kundguide_layout.py ändras inte.
- Inga riktiga mejl. Ingen deploy, inga kommandon på VPS. Mot Neon endast SELECT. Mot R2 endast läsning. Inget skript körs med --apply.
- Testadress är exakt info@startklart.ai.
- Tester som bevisar en rättning får inte bygga på påhittade dictar. Värdet ska komma samma väg som i produkten.
- Kan en punkt inte göras: skriv EJ KÖRD med orsak. Hitta inte på utdata och byt inte ut punkten mot något annat.
- Gör inget utöver det som står här. Fel du upptäcker på vägen redovisas, de rättas inte.
- Commit och push görs utan fråga. Avsluta efter rapporten, utan frågor.

## Bakgrund (granskning efter session 99)
Deployen är godkänd: produktion kör 136265a, 66 nummer för Contura står i registret, och den skarpa körningen för Norrtälje gav ett utskick med fem bilagor.
Kvar:
1. logs/k.log från session 98b visar ett anrop till overpass.kumi.systems (OpenStreetMap) med avstängd certifikatkontroll när situationsplanen ritas, och raden 'vagar=0'. OpenStreetMaps licens passar inte tjänsten.
2. Med två fasadritningar heter filerna '3_Fasadritning.pdf' och '4_Fasadritning_2.pdf'. Resultatsidan säger 'Fasadritning 1' och 'Fasadritning 2'.
3. CLAUDE.md är 102 860 bytes och STATUS.md 102 775 bytes. Båda läses i varje session.
4. efter_utskick.png från produktion visar kvittot 'Skickat 2026-10-07 12:38', men knappen 'Skicka underlaget till kunden' är fortfarande aktiv. Montören kan skicka dubbelt av misstag.
5. Första körningen mot produktion efter deployen stannade efter 60 sekunder vid fastighetssökningen för Norrtälje. Andra försöket gick direkt. Trolig orsak: kartdata hämtas på nytt efter varje ombyggnad.
6. Utgåvans nummer saknas för 43 rader från Jøtul, 7 från Contura och 2 som delar nummer. Parsern ska inte ändras förrän textraderna är granskade.

## N1 — baslinje
bash scripts/k.sh --ny git status, git log --oneline -3 (HEAD ska vara 11ef6ee, annars STOPP), pytest-slutrad.

## N2 — Overpass och OpenStreetMap bort ur situationsplanen
Visa först med grep: var Overpass anropas, var vägarna ritas, och alla förekomster av 'overpass', 'openstreetmap' och 'osm' i startklart/ och static/. Visa också hur många vägsegment anropet ger i dag för de fem testfastigheterna (config/testfastigheter.csv).
Regel:
- Produkten anropar aldrig Overpass eller någon annan tjänst med data från OpenStreetMap. Ta bort anropet och den kod som bara finns för det.
- Situationsplanen ritas i övrigt som i dag. Flygbilden, fastighetsgränsen, byggnaderna och eldstadens markering ändras inte.
- Kartbakgrunden i webbgränssnittet (static/js/map.js) ändras inte i den här sessionen. Redovisa bara vilken källa den använder.
Tester: inget i startklart/ innehåller 'overpass'; generate ger 200 och en situationsplan när alla anrop till andra värdar än Lantmäteriets är spärrade i testet.

## N3 — fasadritningarnas namn
Regel: en fasadritning heter som i dag ('3_Fasadritning.pdf'). Flera heter '3_Fasadritning_1.pdf', '4_Fasadritning_2.pdf' och så vidare. Namnen kommer ur samma funktion för zip-filen, mejlet och guiden. Resultatsidans rader ändras inte. Test för en, två och tre fasadritningar.

## N4 — bantade dokument
Färdiga filer finns i output/spec/100_docs/. De är gjorda så här: varje avsnitt i dagens CLAUDE.md finns kvar ordagrant, antingen i nya CLAUDE.md eller i en fil under docs/ref/. Nya CLAUDE.md har tre nya avsnitt: 'Regler i produkten som inte får brytas', 'Dokumentregler' och 'Referensfiler'. Nya STATUS.md har de tre senaste sessionerna ordagrant och nya avsnitt 'Nästa' och 'Kända rester'. Äldre sessioner ligger ordagrant i docs/status_arkiv_75_97b.md.
Gör så här:
- Kontrollera först: shasum -a 256 CLAUDE.md ska börja på fc07a42b752b och STATUS.md på 17eeca3a6d69. Annars STOPP.
- Kontrollera storlekarna i output/spec/100_docs/: CLAUDE.md 18663 bytes, STATUS.md 9025 bytes. Annars STOPP.
- Kopiera med cp: CLAUDE.md och STATUS.md till repots rot, docs/ref/*.md till docs/ref/, docs/status_arkiv_75_97b.md till docs/. Skriv inte om filerna. Visa git check-ignore för de nya sökvägarna (ingen får vara ignorerad).
- Nytt test tests/test_docs_storlek.py: CLAUDE.md är högst 30 000 bytes, STATUS.md högst 20 000 bytes, och varje fil som nämns i tabellen 'Referensfiler' finns.
- scripts/spegla_docs.py: lägg till docs/ref/*.md i listan.
- Faller ett befintligt test för att text har flyttats: visa testet och peka om det till rätt fil. Ändra inte texten.
- Följ avsnittet 'Dokumentregler' från och med nu: det som session 100 lägger till om kod skrivs i rätt fil under docs/ref/, och i STATUS.md flyttas den äldsta sessionen till docs/status_arkiv.md när session 100 läggs till.
Visa: wc -c för CLAUDE.md, STATUS.md och filerna under docs/ref/, och pytest för det nya testet.

## N5 — knappen efter utskick
Visa först med grep var kvittot visas efter ett lyckat utskick och vad som händer med knappen.
Regel:
- Efter ett lyckat utskick är knappen inaktiv och har texten 'Skickat'. Under den står länken 'Skicka igen', som gör knappen aktiv igen med sin vanliga text.
- Ändrar montören kundens namn, e-post eller meddelandet efter utskicket blir knappen också aktiv igen.
- Kvittot och serverns spärrar (högst tre utskick per ärende) ändras inte.
Test i webbläsaren med svaret från /api/mejl/skicka ersatt (inget riktigt mejl): efter utskick är knappen inaktiv med texten 'Skickat'; ett tryck på 'Skicka igen' gör den aktiv. Testet sparar output/e2e_100/skickat.png och output/e2e_100/skickat_text.txt (knappens text och tillstånd, läst ur sidan).

## N6 — kartdata efter deploy
Visa först: var kartdata (GeoPackage) sparas, om mappen följer med i Docker-bilden eller ligger utanför (Dockerfile, .dockerignore), och vilken kod som hämtar filerna vid en fastighetssökning. Mät sedan lokalt, med en tom tillfällig mapp som cache (rör inte den riktiga): tiden för första sökningen på MARUM 8:32 i 0188 och för en andra sökning direkt efter.
- Nytt skript scripts/varm_kartdata.py: hämtar kartdata för kommunerna som har en fil i startklart/data/byggr/, med samma funktioner som sökningen använder. Skriver en rad per kommun med tid och storlek. Redan hämtad kommun hoppas över. Skriptet läser bara från Lantmäteriet och skriver bara i cachemappen.
- Test med Lantmäteriets klient ersatt: skriptet anropar hämtningen en gång per kommun och hoppar över en kommun som redan finns.
- Ändra inget på servern och inget i Docker-filerna. Stämmer inte förklaringen (första sökningen är snabb även med tom cache): skriv AVVIKELSE och redovisa vad som i stället tar tid.

## N7 — textrader ur prestandadeklarationerna (endast läsning)
Parsern ändras inte. Skriv output/e2e_100/dop_textrader.txt: för varje dokument bland raderna med utfall AVVISAD i output/e2e_97b/dop_nummer_forslag.csv (ett block per sha12, med varumarke och modeller): de 25 första textraderna, och därefter alla rader som innehåller 'CPR', 'Nr', 'No.', 'DoP', 'Prestandadeklaration', 'Declaration' eller 'Testrapport'. Visa antal dokument per varumarke och de tre första blocken.

## N8 — riktiga körningar, utan utskick
a) Webbläsaren för 0160 LAHÄLL 12:9 till output/e2e_100/webb_0160/, lokal server med MEJL_AKTIV=1, Contura i8, invändig, två fasadritningar (output/e2e_98b/webb_0160/fasad_hus.jpg och fasad_pdf.pdf), samma kund och montör som förut. Tryck på förhandsvisa. Tryck inte på Skicka. Spara resultatsida.png, forhandsvisning.png, resultatsida_text.txt (märke, Observera, rubriken på kortet, BILAGOR före och efter, raderna under Genererade handlingar), kundguide.pdf, mejl_text.txt, zip.txt och 1_Situationsplan.pdf ur zip-filen.
b) curl för fem kommuner som i session 98b till output/e2e_100/{kod}/, och dessutom 1_Situationsplan.pdf (eller den numrerade situationsplanen) ur varje zip-fil.
Visa: cat resultatsida_text.txt, cat zip.txt, raderna under BILAGOR i mejl_text.txt, guidens rader i steget 'Ladda upp handlingar' (pypdf), storleken på varje situationsplan jämfört med samma fil i output/e2e_98b/ (zip.txt), och grep -c overpass i serverns logg för körningarna (ska vara 0). Saknas någon fil: STOPP.

## N9 — hela sviten
Var och en med egen utdata: pytest-slutrad med lokal server igång, python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py.

## N10 — commits, spegling, städning
Kod + push. Därefter dokumenten enligt 'Dokumentregler' med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Sedan python3 scripts/spegla_docs.py, visa ls -laR output/docs/ och cat output/docs/git_log.txt. Sist lsof -ti:8000, som ska vara tom. Ingen deploy.
