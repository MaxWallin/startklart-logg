# Session 126 — Fasadkravet ur en funktion, Danderyds situationsplan i zip, källor för 0188/0115, bevakaren och PAGAR utan PID, gallring av output/. Körs via kön. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna T1–T8, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md, STATUS.md, docs/ref/eldstad_mejl.md, docs/ref/kommuner_byggr.md och docs/ref/tester.md först. Hitta filer med grep.
- Sessionen körs av kön utan fönster. Ingen svarar på frågor.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except. HTML och JS: riktig UTF-8.
- All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Rå utdata under varje beteckning, ordagrant ur logs/k.log.
- Högst 60 rader per Write eller Edit. startklart/generators/kundguide_layout.py ändras inte.
- Ett namn, fält-id eller alternativ lånas aldrig från en annan kommun. Kommunernas krav (startklart/data/byggr/*.json, lage, lage_kalla, fasad_rokkanal_typer) ändras inte i den här sessionen.
- Installera ingenting. Inga riktiga mejl. Ingen deploy. Ingenting mot produktion. Mot Neon endast SELECT. Inget skript med --apply eller --skicka.
- Tester som bevisar något får inte bygga på påhittad data eller mockade svar: värdet läses ur sidan i en riktig körning mot lokal server och sparas som textfil.
- Varje fallet kommando redovisas i rapporten med tid, kommando och utdata (Fallkrav). Använd bash scripts/server.sh status i stället för lsof för att visa att porten är fri.
- Ett STOPP är ett stopp. OK bara när det prövades. Delvis gjort är AVVIKELSE. EJ KÖRD med orsak. Orsaker visas med utdata, de antas inte.
- Gör inget utöver det som står här. Fel du hittar redovisas, de rättas inte.
- Commit och push utan fråga. Avsluta efter rapporten.

## Bakgrund
Session 125, S6 (befintlig skorsten, KUNDFLODE=1): för 0160 doldes fasadritningen i steg 2, men resultatsidan visade ändå 'Fasadritning saknas'. Två funktioner avgör samma sak. För 0188 och 0115 krävs fasadritning även med befintlig skorsten, i strid med beslutet för piloten (Täby, Norrtälje och Vallentuna kräver den inte när skorstenen redan finns). För 0115 står 'kommunen kräver oavsett rökkanal-typ'. Vilket som stämmer avgörs i chatten mot kommunernas egna sidor, inte här.
Danderyd 0162: sidan visar Situationsplan men zip-filen saknar den, eftersom startklart/data/byggr/0162.json har situationsplan med lage=ej_tillamplig och _plan_zip_entries (startklart/routes/eldstad.py:97-106) då lämnar den utanför. Beslut: situationsplanen ska med i zip för 0162.
Bevakaren skrev AVBRUTEN för 125 mitt i körningen, eftersom PAGAR skrevs av den gamla koden utan PID.

## T1 — baslinje
bash scripts/k.sh python3 scripts/baslinje.py --head c79625d (BASLINJE OK, annars STOPP). git log --oneline -3. df -h /. du -sh output.

## T2 — fasadkravet ur en funktion
a) Visa varje ställe som avgör om fasadritning krävs eller visas (fil och rad): steg 2 (static/js), saknade_handlingar, resultatsidan, guiden, mejlet.
b) Ett ställe i Python avgör det (en funktion, med kommun, rökkanal och övriga svar som indata). Resultatsidan, guiden, mejlet och /api/actions/kommunkrav eller motsvarande läser därifrån. Steg 2 visar eller döljer fältet utifrån samma svar från servern, inte en egen regel i JS.
c) Resultatet ska för varje kommun och rökkanal bli detsamma som i dag på resultatsidan (kommunernas krav ändras inte). Gör en tabell före ändringen: kommun x rökkanal (befintlig, invandig, utanpaliggande) med 'krävs' eller 'krävs inte' ur nuvarande saknade_handlingar. Samma tabell efter ändringen ur den nya funktionen. De ska vara lika. Skillnad: AVVIKELSE, visa den.
d) Tester: för varje kommun och rökkanal stämmer steg 2 (fältet synligt eller dolt, läst ur sidan i riktig körning för minst 0160 befintlig och 0117 befintlig) med Observera på resultatsidan.

## T3 — källor för 0188 och 0115
Bara redovisning. För 0188 och 0115: visa ur startklart/data/byggr/<kod>.json och startklart/rules/kommunkrav.py allt som gör att fasadritning krävs vid befintlig skorsten, ordagrant med fil och rad, och varje källhänvisning (lage_kalla, url, datum, citat) som står där. Står ingen källa: skriv 'ingen källa'.

## T4 — Danderyds situationsplan i zip
a) För 0162 tas Situationsplan med i zip-filen. Mejlets bilagor är fortfarande exakt zip-filens medlemmar. Inga andra kommuners zip ändras: visa zip-listan för alla fem kommuner före och efter med befintlig skorsten.
b) Guiden för 0162: visa var situationsplanen nämns. Har 0162.json ett fält för övriga bilagor: guiden pekar dit. Har den inget sådant fält: AVVIKELSE med utdata ur 0162.json, och guiden ändras inte.
c) Resultatsidan, mejlet och guiden visar samma filer som zip (saknade_handlingar och upload.py som källa). Test.

## T5 — bevakaren och PAGAR utan PID
a) En PAGAR utan PID räknas som pågående så länge en claude-process med cwd i ~/startklart finns, eller claude.jsonl i körmappen ändrats de senaste 10 minuterna. Först när inget av det gäller skrivs AVBRUTEN.
b) KLAR och AVBRUTEN skrivs aldrig båda för samma körning. Skriver bevakaren KLAR för en körning som har AVBRUTEN: AVBRUTEN döps om till AVBRUTEN_FEL.
c) Byt namn på output/ko/125/AVBRUTEN till AVBRUTEN_FEL (125 blev klar). 124 behåller AVBRUTEN.
d) Bevakaren skriver efter KLAR filen output/korningar/<NNN>/forslag.md: en rad per förslag ur rapportens avsnitt Förslag, utan numrering. Finns inget avsnitt: tom fil.
e) Tester för a, b och d med falsk claude.

## T6 — gallring av output/
a) du -sh output och ls output | wc -l före.
b) Ta bort mappar under output/ som börjar med eldstad_, rivning_, solceller_ eller lahall_ och är äldre än 2 dagar, och mappar e2e_<N> (inte e2e_prod_) med N mindre än 120. Behåll alltid: e2e_prod_*, spec, docs, granskning, korningar, ko, pilotklart, mockups.
c) Skriv först listan över det som tas bort till output/gallring_126.txt med storlek per mapp, visa den, ta sedan bort.
d) du -sh output, ls output | wc -l och df -h / efter.

## T7 — körning, hela sviten och dokumenten
a) Servern med KUNDFLODE=1 MEJL_AKTIV=0. e2e_prod.py --rokkanal befintlig --ut output/e2e_126/<kod> för alla fem. Visa för varje: falt_steg2.txt (fasadraden), Observera ur resultatsida_text.txt, zip.txt. Förväntat: steg 2 och Observera säger samma sak i alla fem; 0162 har Situationsplan i zip.
b) pytest-slutrad med servern igång (inget fel, högst 1 skipped, tiden syns), grep -c efter 'ANVAND INTE PRODUKTIONS-DB UNDER TESTER' i logs/k.log (0), python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py. Stoppa servern.
c) Dokumenten enligt 'Dokumentregler' i CLAUDE.md: CLAUDE.md (fasadkravets funktion, forslag.md), STATUS.md (session 126 överst; Kända rester: 0188 och 0115 fasadkrav vid befintlig skorsten väntar på kontroll mot källa), docs/ref/eldstad_mejl.md (Danderyd), docs/ref/tester.md. head -20 STATUS.md.

## T8 — commits, granskning, spegling
Kod + push. Dokumenten med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. git show --stat HEAD och git status --short. bash scripts/server.sh status. python3 scripts/spegla_docs.py. git rev-parse HEAD origin/main. Sist av alla kommandon: python3 scripts/granska.py --session 126 --bas c79625d och visa FALLNA KOMMANDON ur output/granskning/126.md. Skriv därefter rapporten, med ett avsnitt Förslag. Ingen deploy.
