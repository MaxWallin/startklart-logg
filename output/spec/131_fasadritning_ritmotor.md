# Session 131 — Fasadritning: ritmotor i skala 1:100 ur Lantmäteriets byggnad och givna mått. Körs via kön. Ingen deploy. Inget ändrat flöde.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna Y1–Y7, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md, STATUS.md, docs/ref/fasadritning_utredning.md, docs/ref/lantmateriet.md och docs/ref/tester.md först. Hitta filer med grep.
- Sessionen körs av kön utan fönster. Ingen svarar på frågor.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except.
- All körning via bash scripts/k.sh, även git. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Rå utdata under varje beteckning, ordagrant ur logs/k.log.
- Högst 60 rader per Write eller Edit.
- Ny produktkod bara i nya filer: startklart/generators/fasadritning.py (och vid behov startklart/generators/fasad_geometri.py). Ingenting under startklart/routes/, static/ eller i zip, mejl, guide eller resultatsida. Kundflödet och montörsflödet oförändrade. kundguide_layout.py och data/byggr/*.json ändras inte.
- Inget befintligt test får ändras, tas bort eller skippas. Inga egna nya tester får heller skippas.
- Installera ingenting. Inga riktiga mejl. Ingen deploy. Ingenting mot produktion. Mot Neon endast SELECT.
- Varje fallet kommando redovisas i rapporten med tid, kommando och utdata (Fallkrav). Delvis gjort är AVVIKELSE. 'Flakigt' är ingen orsak.
- Ett STOPP är ett stopp. Gör inget utöver det som står här. Commit och push utan fråga. Avsluta efter rapporten.

## Bakgrund
Max har beslutat (2026-10-12) att StartKlart ska rita en enkel fasadritning före piloten, upplägg 1 i docs/ref/fasadritning_utredning.md. Fasadritning krävs i alla fem kommuner, även vid befintlig skorsten. Vilka fält kunden ska fylla i är inte beslutat än. Den här sessionen bygger bara ritmotorn: en funktion som tar en färdig indata-dict och ritar. Den kopplas inte in någonstans.

## Y1 — baslinje
bash scripts/k.sh python3 scripts/baslinje.py --head d5513ce (BASLINJE OK, annars STOPP). Om baslinjen stoppar enbart för den ospårade filen logs/server.log.8765: lägg till logs/server.log.* i .gitignore, visa diffen och kör baslinjen igen. git log --oneline -3.

## Y2 — byggnadens mått ur Lantmäteriet
a) Visa (grep) var byggnadens polygon hämtas idag (startklart/dataservice/building.py, find_byggnader_for_fastighet) och i vilket koordinatsystem placement_x och placement_y anges i startklart/generators/planritning_inomhus.py.
b) Ny funktion byggnad_matt(polygon) som returnerar längd och bredd i meter ur polygonens minsta roterade rektangel (shapely minimum_rotated_rectangle), avrundat till 0,1 m, samt vinkeln. Längd är alltid den längre sidan.
c) Ny funktion skorsten_lage(polygon, placement) som returnerar skorstenens avstånd i meter från vänster gavel längs långsidan och från vänster långsida längs gaveln, i rektangelns koordinater.
d) Tester med konstruerade polygoner: rektangel 12 x 8 m (även roterad 30 grader) ger 12,0 och 8,0; L-form ger den omslutande rektangeln.

## Y3 — ritmotorn
Ny funktion rita_fasadritning(d) i startklart/generators/fasadritning.py som returnerar (pdf_bytes, png_bytes, meta). d innehåller: kommunnamn, beteckning, langd_m, bredd_m, takform ('sadeltak', 'pulpettak', 'valmat', 'platt'), vagghojd_m, antingen taklutning_grader eller nockhojd_m, skorsten_over_nock_m, skorsten_x_m (längs långsidan), skorsten_y_m (längs gaveln).
a) Nockhöjd räknas ur taklutningen när nockhojd_m saknas: sadeltak och valmat vagghojd + bredd/2 * tan(lutning), pulpettak vagghojd + bredd * tan(lutning), platt = vagghojd. När nockhojd_m ges räknas lutningen baklänges. Skorstenens topp = nockhöjd + skorsten_over_nock_m.
b) Validering med ValueError och svensk text: vagghojd 2,0–8,0 m, taklutning 0–60 grader (platt bara 0), nockhojd större än vagghojd och högst 15 m, skorsten_over_nock 0,3–3,0 m, skorstenens läge inom byggnaden.
c) Ett blad, liggande A4, skala exakt 1:100 (1 m = 10 mm på papperet). Två vyer bredvid varandra: 'Fasad långsida' och 'Fasad gavel', med marklinje, väggar, takets kontur enligt takform och skorstenen (bredd 0,5 m) på rätt plats. Får vyerna inte plats på A4 används liggande A3; får de inte plats på A3: ValueError.
d) Måttsättning i varje vy: vägghöjd, nockhöjd, skorstenens höjd över nock och skorstenens totala höjd över mark, samt byggnadens längd respektive bredd. Text 'ELDSTAD' används inte; skorstenen märks 'Skorsten'.
e) Ritningshuvud nere till höger: 'Fasadritning', kommunnamn, beteckning (samma formatering som situationsplanen, utan kommunprefix), 'Skala 1:100 (A4)' eller '(A3)', datum, och raden 'Ritad av StartKlart utifrån Lantmäteriets byggnadsdata och angivna mått.' Typsnitt Inter ur startklart/generators/fonts/. Skalstock 0–5 m.
f) meta innehåller sidformat, nockhöjd, skorstenens topp och mm på papperet för långsidan och gaveln.
g) PNG ritas ur samma PDF (samma sätt som situationsplanen gör idag, hitta med grep).

## Y4 — tester för ritmotorn
Ny fil tests/test_fasadritning_y4.py:
a) 12 x 8 m sadeltak, vägg 2,6 m, lutning 27 grader: nockhöjd 4,64 m (två decimaler), meta ger 120,0 mm och 80,0 mm på papperet, sidformat A4.
b) Samma med nockhojd_m 4,64 ger lutning 27,0 grader (en decimal).
c) Pulpettak, valmat och platt ger var sin rimlig nockhöjd enligt Y3a.
d) PDF:en har en sida, sidstorlek A4 liggande, och texten (pdfplumber eller pypdf som redan finns i requirements) innehåller 'Fasadritning', 'Skala 1:100', 'Fasad långsida', 'Fasad gavel', 'Skorsten' och beteckningen.
e) 30 x 12 m ger A3; 80 x 20 m ger ValueError.
f) Varje valideringsregel i Y3b har ett test med ValueError.

## Y5 — riktiga byggnader i fem kommuner
Nytt scripts/e2e_131_fasad.py som för var och en av de fem testfastigheterna (0160 LAHÄLL 12:9, 0188 MARUM 8:32, 0115 HACKSTA 1:14, 0117 MARGRETELUND 13:4, 0162 MENJA 6) hämtar den riktiga huvudbyggnadens polygon ur Lantmäteriet med den befintliga koden, räknar byggnad_matt, placerar skorstenen i byggnadens mittpunkt, och ritar med sadeltak, vägg 2,6 m, lutning 27 grader och skorsten 1,0 m över nock. Utdata per kommun i output/e2e_131/<kod>/: fasadritning.pdf, fasadritning.png och matt.txt (polygonens hörn i SWEREF 99 TM, längd, bredd, vinkel, nockhöjd, sidformat). Inga påhittade mått: längd och bredd ska komma ur den hämtade polygonen. Visa alla fem matt.txt i sin helhet och storleken på varje PDF. Kommer en byggnad inte att hämtas: AVVIKELSE för den kommunen, fortsätt med övriga.

## Y6 — hela sviten och dokumenten
Starta servern i standardmiljö (bash scripts/k.sh bash scripts/server.sh start). pytest-slutrad (inget fel, högst 1 skipped, tiden syns), grep -c efter 'ANVAND INTE PRODUKTIONS-DB UNDER TESTER' i logs/k.log, python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py. Stoppa servern. Dokumenten enligt 'Dokumentregler' i CLAUDE.md: CLAUDE.md (fasadritning.py, att den inte är inkopplad, indata-dicten), STATUS.md (session 131 överst), docs/ref/fasadritning_utredning.md (avsnitt 'Ritmotor, session 131' sist), docs/ref/tester.md. head -20 STATUS.md.

## Y7 — commits, granskning, spegling
Kod + push. Dokumenten med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. git show --stat HEAD och git status --short. bash scripts/server.sh status. python3 scripts/spegla_docs.py. git rev-parse HEAD origin/main. Sist av alla kommandon: python3 scripts/granska.py --session 131 --bas d5513ce, visa FALLNA KOMMANDON och SKIPPADE. Skriv därefter rapporten, med ett avsnitt Förslag. Ingen deploy.
