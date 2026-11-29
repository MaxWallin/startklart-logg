# Session 124 — Nytt flöde under piloten, del 1: inställningen KUNDFLODE, sista sidan, fälten i steg 2. Fallkrav i Stop-hooken. Körs via kön. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna R1–R8, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md, STATUS.md, docs/ref/frontend.md, docs/ref/eldstad_mejl.md, docs/ref/kommuner_byggr.md och docs/ref/tester.md först. Hitta filer med grep.
- Sessionen körs av kön utan fönster. Ingen svarar på frågor.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except. HTML och JS: riktig UTF-8.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning, ordagrant ur logs/k.log. Aldrig platshållare i stället för utdata.
- Högst 60 rader per Write eller Edit.
- startklart/generators/kundguide_layout.py ändras inte.
- Fält tas inte bort ur koden, de döljs. Montörsflödet ska fungera som i dag med KUNDFLODE=0.
- Ett namn, fält-id eller alternativ lånas aldrig från en annan kommun. Kundens namn och e-post lagras inte. OpenStreetMap/Overpass används inte.
- Installera ingenting. Inga riktiga mejl. Ingen deploy. Ingenting mot produktion. Mot Neon endast SELECT. Inget skript med --apply eller --skicka.
- Tester som bevisar något får inte bygga på påhittad data eller mockade svar: värdet läses ur sidan i en riktig körning mot lokal server och sparas som textfil.
- Varje kommando som faller redovisas i rapporten med tid, kommando och utdata, även när ett nytt försök lyckas. Fr.o.m. R2 kontrollerar Stop-hooken detta.
- Ett STOPP är ett stopp. OK bara när det prövades. Delvis gjort är AVVIKELSE. EJ KÖRD med orsak. Orsaker till fel ska visas med utdata, inte antas.
- Gör inget utöver det som står här. Fel du hittar redovisas, de rättas inte.
- Commit och push utan fråga. Avsluta efter rapporten.

## Bakgrund
Under piloten gör kunden allt själv på startklart.ai, gärna tillsammans med montören vid platsbesöket. Sista sidan: kunden laddar ner handlingarna och guiden. Mejlsteget och bekräftelsen före utskick döljs (sidan utan mejl finns redan bakom MEJL_AKTIV=0). Kunden skriver in firman själv. Piloten börjar med ärenden där skorstenen redan finns. Texterna till 'du' kommer i session 125.

## R1 — baslinje och PROJ_DATA
a) bash scripts/k.sh python3 scripts/baslinje.py --head beec70d (BASLINJE OK, annars STOPP). git log --oneline -3.
b) scripts/k.sh: när PROJ_DATA saknas och /usr/local/lib/python3.14/site-packages/pyogrio/proj_data/proj.db finns, exporteras PROJ_DATA till den katalogen. Hitta sökvägen med python3 -c och pyogrio, hårdkoda den inte om det går att undvika. Test i tests/.
c) Visa att lokal server startar via k.sh utan att PROJ_DATA sätts för hand: curl mot http://localhost:8000/health ger 200.

## R2 — Fallkrav i Stop-hooken
I scripts/hooks/kontrollera_rapport.py, påslaget av samma markör som i dag ('Granskningskrav: ja'): för varje post under FALLNA KOMMANDON i output/granskning/<NNN>.md ska postens tidsstämpel (formen 2026-10-12T07:15:34Z) stå i rapporten. Saknas någon: exit 2 med texten 'Rapporten saknar fallna kommandon:' och tidsstämplarna. Befintliga kontroller ändras inte. Tester: alla tider med släpps; en saknad spärras; '(inga)' släpps.

## R3 — inställningen KUNDFLODE
a) Ny miljövariabel KUNDFLODE (1 eller 0) läst på samma sätt som MEJL_AKTIV. Saknas den: 0, så att produktion är oförändrad tills deploy bestämmer annat.
b) KUNDFLODE=1: sista sidan är sidan med nedladdning av handlingarna och guiden, oavsett MEJL_AKTIV. Mejlsteget och bekräftelsen före utskick visas inte. /api/mejl/skicka och /api/mejl/forhandsvisa svarar 404 med KUNDFLODE=1.
c) Uppladdningen i Observera-rutan (session 120) finns kvar i båda lägena.
d) Tester för a–c i båda lägena.

## R4 — fälten i steg 2 med KUNDFLODE=1
a) Döljs: Org.nr, montörens e-post, Foton. Typ av eldstad när modellen kommer ur registret. Rökrörsdiameter när registret har den.
b) Tilluftsintag på grannhus: visa var värdet räknas ut i koden (fil och rad). Finns ingen uträkning: fältet visas som i dag och punkten är AVVIKELSE. Gissa inte en uträkning.
c) Antal våningar, Eldstaden placeras på, Konstruktion, Förbränningsluft: gör först en tabell med en rad per fält och en kolumn per kommun (0160, 0188, 0115, 0117, 0162) som visar var svaret används: fält-id i startklart/data/byggr/<kod>.json, eller handling och funktion som läser det. Varje cell med källa (fil och rad) eller 'används inte'. Fältet visas bara för kommuner där det används.
d) Behålls oförändrade: Kommun, Trakt, Block, Enhet, Inom detaljplan (bara vid utanpåliggande skorsten), Åtgärd, Byggnadstyp, Varumärke, Modell, Rökkanal, Rum och placering, Företagsnamn, Kontaktperson, Telefon. Redan villkorade fält ändras inte.
e) Ett dolt fält som en handling eller e-tjänsten behöver får aldrig skickas tomt: värdet ska komma ur registret eller räknas ut. Test som kör /api/generate/eldstad för varje kommun med KUNDFLODE=1 och kontrollerar att handlingarna är kompletta (samma saknade handlingar som med KUNDFLODE=0).

## R5 — körning mot lokal server, alla fem kommuner
Lokal server med KUNDFLODE=1 och MEJL_AKTIV=0. scripts/e2e_prod.py --bas http://localhost:8000 --kommun <kod> --ut output/e2e_124/<kod> för 0160, 0188, 0115, 0117 och 0162 (anpassa skriptet till sista sidan utan mejl om det behövs). Per kommun sparas: skärmbilder av steg 2 och sista sidan, synliga fält i steg 2 som text (falt_steg2.txt, läst ur sidan), sidans text (resultatsida_text.txt), zip.txt och kundguide.pdf. Visa falt_steg2.txt för alla fem.

## R6 — uppladdning mot riktig server
För 0117 (fasadritning krävs alltid): ladda upp en riktig PDF (ta en befintlig PDF ur tests/ eller output/ och redovisa vilken) via knappen i Observera-rutan på sidan, i webbläsaren mot lokal server, inga page.route eller fulfill. Spara zip.txt före och efter i output/e2e_124/0117_upload/. Förväntat: fasadritningen finns i zip efter, och Observera-raden för den är borta. Skärmbild efter.

## R7 — hela sviten och dokumenten
pytest-slutrad med lokal server igång (inget fel, högst 1 skipped, tiden syns), grep -c efter Neon-vaktens felsträng (0), python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py. Sedan dokumenten enligt 'Dokumentregler' i CLAUDE.md: KUNDFLODE och Fallkrav i CLAUDE.md, session 124 överst i STATUS.md, docs/ref/frontend.md (fälten och tabellen från R4 c), docs/ref/tester.md. Visa head -20 STATUS.md.

## R8 — commits, granskning, spegling, städning
Kod + push. Därefter dokumenten med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. git show --stat HEAD och git status --short. Sedan python3 scripts/granska.py --session 124 --bas beec70d och visa FALLNA KOMMANDON och KÖRMAPPAR (bara fillistorna) ur output/granskning/124.md. Skriv därefter rapporten, så att Fallkrav kan kontrolleras. python3 scripts/gallra_lokalt.py --radera, python3 scripts/spegla_docs.py, git rev-parse HEAD origin/main. Stoppa servern. Ingen deploy.
