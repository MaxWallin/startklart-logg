# Session 102 — Parsern läser alla giltiga nummerformat, förslag till rättning av registret, kontroll och granskningssida med källrad, hook för STATUS.md, kommande utveckling. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna S1–S9, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md och STATUS.md först, och docs/ref/produktregister_dop.md före S2. Hitta filer med grep.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except. HTML-filer: UTF-8.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning, ordagrant ur logs/k.log. Skriv aldrig en platshållare i stället för utdata.
- Högst 60 rader per Write eller Edit.
- startklart/generators/kundguide_layout.py ändras inte.
- Inga riktiga mejl. Ingen deploy, inga kommandon på VPS. Mot Neon endast SELECT. Mot R2 endast läsning. Inget skript körs med --apply.
- Tester som bevisar en rättning får inte bygga på påhittade dictar. Värdet ska komma samma väg som i produkten.
- Kan en punkt inte göras: skriv EJ KÖRD med orsak. Hitta inte på utdata och byt inte ut punkten mot något annat.
- Gör inget utöver det som står här. Fel du upptäcker på vägen redovisas, de rättas inte.
- Commit och push görs utan fråga. Avsluta efter rapporten, utan frågor.

## Bakgrund (granskning av output/e2e_101/ efter session 101)
Godkänt: knappen 'Skickat' och länken 'Skicka igen' syns och fungerar på resultatsidan. De 50 föreslagna numren är rimliga. STATUS.md har session 100 och 101.
Fyra saker:
1. Parsern skrevs om i stället för att byggas ut. output/e2e_101/parser_mot_register.csv visar 22 rader där registret har ett riktigt nummer som parsern inte längre läser: 'C11-CPR-130614-SE-1' och tre till med tillägget -SE-1 eller -SE-2, 'Ci8/Ci8G-CPR-220901' (två rader), och Schiedels 'SE-DOP 0050/1.1', 'SE-DOP 0051/3.1', 'SE-DOP 0052/1.1', '030/b-DOP-2024-03-25' och '034/b-DOP-2024-03-25' (16 rader). Därför faller också tests/test_parser_dop_nummer.py::test_se_suffix.
2. Samma fil visar 72 rader där registret har ett värde som inte är utgåvans nummer: 'RRF-40' (29 rader) och 'RRF-15' (10) är provningsinstitutets rapport, '305/2011' (6) är EU-förordningens nummer, '300-ELAB-...' (9) och '30-13323-T-1' (1) är testrapporter, 'RISE' (2) och 'FSPS-Wa' (8) är inte nummer, 'C320T', 'C750' och 'F105' (7) är modellkoder. För åtta av dem hittar parsern nu det riktiga numret.
3. output/e2e_101/prod_logg_sokning.txt visar att den långa väntan i session 99 inte var en långsam sökning. Första försöket fick 404 på POST /fastighet/search, och anropet GET /api/actions/kommunkrav/0188 saknas före det: skriptet sökte innan kommunen var vald. Raden i STATUS.md under 'Kända rester' om att första sökningen kan ta över en minut är alltså fel.
4. Session 100 lade aldrig in sig själv i STATUS.md. Hooken upptäckte det inte.

## S1 — baslinje
bash scripts/k.sh --ny git status, git log --oneline -3 (HEAD ska vara ce44967, annars STOPP), pytest-slutrad (förväntat ett fallande test: test_se_suffix).

## S2 — parsern läser alla giltiga format
Visa först parserns funktion i dag och i 2ca60bb (git show 2ca60bb:startklart/dop/parser.py, bara funktionen för utgåvans nummer).
Giltiga format. Inget annat ger ett nummer:
- A: '<kod>-CPR-<sex siffror>', med ett valfritt tillägg '-<två bokstäver>-<en eller två siffror>' (till exempel -SE-2). Koden får innehålla bokstäver, siffror, mellanslag, & och /, högst 30 tecken. Raden börjar med 'Nr', 'Nr.' eller 'DoP'.
- B: 'CPR-<kod>-<åtta siffror>' efter 'Nr' eller 'Nr.'.
- C: 'SE-DOP <fyra siffror>/<siffra>.<siffra>', med valfria mellanslag runt bindestreck och snedstreck. Numret lagras som 'SE-DOP 0052/1.1'.
- D: '<tre siffror>/<bokstav>-DOP-<ÅÅÅÅ-MM-DD>'.
- En rad som innehåller 'Testrapport' eller 'Test report' läses aldrig. '305/2011' är aldrig ett nummer.
Datum:
- A: sex siffror är år, månad, dag. För varumärket Jøtul ger A inget datum (dokumenten blandar ordningen). Funktionen som räknar datum får varumärket som valfritt argument.
- B: åtta siffror är dag, månad, år. D: datumet står i numret. C: inget datum.
- Ett datum utanför 2011-01-01 till i dag ger inget datum.
Tester mot verkliga PDF-filer ur R2 (hämta sha256 ur parser_mot_register.csv): ett dokument för vart och ett av 'C11-CPR-130614-SE-1', 'Ci8/Ci8G-CPR-220901', 'SE-DOP 0052/1.1' och '030/b-DOP-2024-03-25' ger just det numret; de sex dokumenten från session 101 ger samma nummer som då; test_se_suffix är grönt utan att testet ändras.
Källrad: parsern lämnar också raden där numret lästes (fältet dop_nummer får nyckeln kallrad bredvid value och confidence). scripts/backfill_dop_nummer.py använder den i stället för egen kod. Test: Contura i8 ger en kallrad som börjar med 'Nr Ci8-CPR-251015'.

## S3 — parsern mot registret och förslag till rättning (endast läsning)
Nytt skript scripts/ratta_dop_nummer.py efter mönstret i scripts/backfill_dop_nummer.py. Utan flagga läser det bara.
- För varje rad som har dop_nummer och ett dokument i R2: läs numret med parsern och jämför.
- Skriv output/e2e_102/ratta_dop_nummer.csv: produkt_id, varumarke, modell, en_standard, sha12, registrets_nummer, parserns_nummer, atgard, kallrad, registerrad.
- atgard: LIKA; ERSATT när parsern ger ett giltigt nummer och registret har ett annat värde; RENSA när registrets värde inte har något giltigt format och parsern inte hittar något nummer; GRANSKA i alla andra fall.
- kallrad är raden i dokumentet där parsern läste numret. registerrad är den första raden i dokumentet som innehåller registrets värde.
- --apply --bekrafta N skriver ERSATT och RENSA i en transaktion (RENSA tar bort nyckeln dop_nummer), sparar det gamla värdet i specs.manuella_andringar på det sätt som redan används, och avbryter om N inte är exakt antalet. GRANSKA skrivs aldrig. Körs inte i den här sessionen.
- Tester med ersatt databas och lagring: utan --apply skrivs inget, fel N avbryter, GRANSKA skrivs aldrig.
Visa antal per atgard och varumarke, alla rader med GRANSKA, och exakt N. Förväntat ungefär: LIKA 160, ERSATT 8, RENSA 64, GRANSKA 0.
Kör också python3 scripts/backfill_dop_nummer.py utan flaggor till output/e2e_102/dop_nummer_forslag.csv och visa antal per utfall och exakt N (förväntat 50).

## S4 — ny kontroll i kontrollera_integritet.py
Kontroll 18, parsern mot registret: för varje rad med dop_nummer och dokument i R2 läses numret med parsern.
- FEL när registrets värde har ett giltigt format men parsern ger något annat eller inget. Det betyder att parsern har tappat ett format. FEL ger exit 1 som övriga kontroller.
- VARNING när registrets värde inte har något giltigt format. Det är gamla felaktiga värden som väntar på rättningen i S3. VARNING ändrar inte exit-koden.
- Kontrollen skriver antal FEL och VARNING och de tio första av varje.
Test med ersatt databas och lagring: tappat format ger FEL, värde utan giltigt format ger VARNING, lika ger OK. Visa hela utdata från kontrollen. Förväntat: 0 FEL och ungefär 72 VARNING.

## S5 — granskningssidan visar källraden
Visa först med grep hur static/admin_dop.html får och visar fälten för en prestandadeklaration.
Regel: under utgåvans nummer på granskningssidan står raden där numret lästes, i mindre grå text. Saknas källrad (äldre skördade poster) visas ingenting extra och sidan fungerar som förut.
Test i webbläsaren där köns svar byggs av parse_dop på den verkliga PDF-filen för Contura i8 (ur R2), inte av en påhittad dict: källraden syns under numret. Testet sparar output/e2e_102/admin_kallrad.png och output/e2e_102/admin_kallrad_text.txt (numret och källraden, lästa ur sidan).

## S6 — hooken kontrollerar STATUS.md
Regel: börjar promptens första rad med 'Session <nummer>' (till exempel 'Session 102' eller 'Session 98b') och sessionen har en avslutsrapport, ska STATUS.md i arbetsmappen ha en rubrikrad som börjar med '## ' och innehåller 'Session <nummer>'. Annars exit 2 med texten 'STATUS.md saknar Session <nummer>'. Tester: rubriken finns ger 0, rubriken saknas ger 2, prompt utan 'Session' på första raden ger 0, 'Session 10' får inte godkännas av en rubrik för 'Session 100'.

## S7 — dokumenten
Följ 'Dokumentregler' i CLAUDE.md. I STATUS.md dessutom:
- Nytt avsnitt 'Kommande utveckling' efter 'Kända rester', med punkten: '**Kartbakgrunden i webbgränssnittet** hämtas i dag från openstreetmap.org (static/js/map.js). Den byts mot Lantmäteriets data (flygbild inzoomat, översiktlig webbkarta utzoomat) i samband med att fastighetsinformationen från Lantmäteriet uppdateras, bland annat fastighetsgränserna. Tills dess: OpenStreetMap lovar ingen tillgänglighet och kan stänga åtkomsten utan förvarning.'
- Under 'Kända rester': ta bort raden om att första fastighetssökningen kan ta över en minut. Skriv i stället: 'Skript som kör webbläsaren mot produktion måste vänta på svaret från /api/actions/kommunkrav/{kod} innan de söker fastighet. I session 99 sökte skriptet i fel kommun och fick 404.'
- Under 'Nästa': punkten om numren ska nämna både de 50 nya numren och rättningen av registret, med rätt antal ur S3.
Visa head -40 STATUS.md och wc -c för CLAUDE.md, STATUS.md och filerna under docs/ref/.

## S8 — hela sviten
Var och en med egen utdata: pytest-slutrad med lokal server igång (inget test får falla), python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py (förväntat RESULTAT: OK med varningar från kontroll 18).

## S9 — commits, spegling, städning
Kod + push. Därefter dokumenten med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Visa git show --stat HEAD. Sedan python3 scripts/spegla_docs.py, cat output/docs/git_log.txt och lsof -ti:8000, som ska vara tom. Ingen deploy.
