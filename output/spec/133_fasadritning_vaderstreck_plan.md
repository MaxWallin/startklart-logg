# Session 133 — Fasadritning: väderstreck, planskiss med skorsten, beteckningens skrivsätt, skorstenens beskrivning, formvarning. Körs via kön. Ingen deploy. Inget ändrat flöde.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna AA1–AA7, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md, STATUS.md, docs/ref/fasadritning_utredning.md (Ritmotor, session 131 och 132) och docs/ref/tester.md först. Hitta filer med grep.
- Sessionen körs av kön utan fönster. Ingen svarar på frågor.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except.
- All körning via bash scripts/k.sh, även git. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Rå utdata under varje beteckning, ordagrant ur logs/k.log.
- Högst 60 rader per Write eller Edit.
- Ändringar bara i startklart/generators/fasadritning.py (och fasad_geometri.py om den finns), scripts/e2e_131_fasad.py och en ny testfil. Ingenting under startklart/routes/, static/ eller i zip, mejl, guide eller resultatsida. kundguide_layout.py och data/byggr/*.json ändras inte.
- Inget befintligt test får ändras, tas bort eller skippas, inte heller tests/test_fasadritning_y4.py och tests/test_fasadritning_z5.py. Inga egna nya tester får skippas.
- Installera ingenting. Inga riktiga mejl. Ingen deploy. Ingenting mot produktion. Mot Neon endast SELECT.
- Varje fallet kommando redovisas i rapporten med tid, kommando och utdata (Fallkrav). Delvis gjort är AVVIKELSE. 'Flakigt' är ingen orsak. Status OK får bara skrivas när resultatfilen visar det; visa raden ur filen.
- Ett STOPP är ett stopp. Gör inget utöver det som står här. Commit och push utan fråga. Avsluta efter rapporten.

## Bakgrund
Granskning av output/e2e_132 (Claude i chatten): tak, skorsten och måttlinjer är rätt. Men ritningshuvudet står fortfarande 'LAHÄLL 12:9' trots Z4d (rapporten sa OK; testet använde gemener som indata, riktiga körningen får versaler från Lantmäteriet). Kommunerna namnger fasader efter väderstreck, och Danderyd vill se alla fasader som påverkas; i dag syns inte vilken fasad som är ritad. Österåker vill se skorstenens utseende. Hus som inte är rektangulära (L-form, utbyggnader) ritas som sin omslutande rektangel utan varning.

## AA1 — baslinje
bash scripts/k.sh python3 scripts/baslinje.py --head cf8c7b7. BASLINJE OK, annars STOPP. git log --oneline -3.

## AA2 — beteckningens skrivsätt
a) Visa hur situationsplanen och kundguiden får 'Lahäll 12:9' ur 'LAHÄLL 12:9' (grep full_beteckning, _bet_utan_kommun, title-case).
b) fasadritning.py använder samma funktion (importera den, kopiera inte). Indata 'LAHÄLL 12:9', 'TÄBY LAHÄLL 12:9' och 'MENJA 6' ger 'Lahäll 12:9' respektive 'Menja 6' i huvudet.
c) Bevis ur riktig körning: pdftotext på output/e2e_133/0160/fasadritning.pdf, visa raden.

## AA3 — väderstreck
a) Ny funktion fasad_vaderstreck(vinkel_grader, sida) som ur rektangelns vinkel (byggnad_matt) ger det väderstreck den ritade fasaden vetter mot, i åtta steg (norr, nordost, öster, sydost, söder, sydväst, väster, nordväst). Den ritade långsidan är den som vetter mest mot söder; gaveln den som vetter mest mot öster eller väster. Visa i rapporten hur vinkeln i byggnad_matt är definierad (grader från vilken axel, vilken riktning) och att funktionen följer den.
b) Vyernas rubriker blir 'Fasad mot söder' respektive 'Fasad mot väster' (exempel), med 'långsida' respektive 'gavel' inom parentes.
c) Tester med vinklar 0, 45, 90, 135 och 180 grader.

## AA4 — planskiss
a) En liten planskiss (skala 1:200, märkt så) i bladets nedre del: byggnadens verkliga polygon (inte rektangeln) roterad så att norr är uppåt, en norrpil, skorstenens läge som fylld kvadrat, och två pilar med texten 'A' och 'B' mot de ritade fasaderna. Vyernas rubriker får '(A)' respektive '(B)'.
b) rita_fasadritning tar valfritt polygon (lista av hörn i SWEREF 99 TM) och skorsten_punkt (SWEREF 99 TM). Saknas de ritas ingen planskiss och inga väderstreck, och allt annat är som i 132.
c) Allt får plats på A4 för de fem testfastigheterna; annars A3 enligt Y3c.

## AA5 — skorstenens beskrivning och formvarning
a) Valfri nyckel skorsten_beskrivning (text, högst 80 tecken, t.ex. 'Stålskorsten, svart, Ø 150 mm'). Finns den skrivs den under 'Skorsten' i båda vyerna och i huvudet. Saknas den skrivs ingenting.
b) meta['formavvikelse'] = 1 - polygonens area / rektangelns area (två decimaler), och meta['form_varning'] = True när den är större än 0,15. Ingen text på ritningen. Inget i flödet.
c) Tester för a och b, med en L-formad polygon för b.

## AA6 — riktiga byggnader
scripts/e2e_131_fasad.py skickar polygon och skorsten_punkt (centroiden). Kör för alla fem till output/e2e_133/<kod>/ och för 0160 med skorsten_beskrivning 'Stålskorsten, svart, Ø 150 mm' till output/e2e_133/0160_beskrivning/. Visa för var och en: rubrikerna ur pdftotext (väderstreck), formavvikelse och form_varning, sidformat och PNG-storlek.

## AA7 — svit, dokument, commits, granskning
Starta servern i standardmiljö. pytest-slutrad (inget fel, högst 1 skipped, tiden syns), grep -c efter 'ANVAND INTE PRODUKTIONS-DB UNDER TESTER' i logs/k.log, python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py. Stoppa servern. Dokumenten enligt 'Dokumentregler' i CLAUDE.md: STATUS.md (session 133 överst), docs/ref/fasadritning_utredning.md (Ritmotor, session 133), docs/ref/tester.md. Kod + push, sedan 'docs: uppdatera CLAUDE.md och STATUS.md' + push. git status --short. python3 scripts/spegla_docs.py. git rev-parse HEAD origin/main. Sist av alla kommandon: python3 scripts/granska.py --session 133 --bas cf8c7b7, visa FALLNA KOMMANDON och SKIPPADE. Skriv därefter rapporten, med ett avsnitt Förslag. Ingen deploy.
