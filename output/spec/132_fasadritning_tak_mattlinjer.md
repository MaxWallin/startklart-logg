# Session 132 — Fasadritning: taket i långsidan, skorstenen ur takytan, riktiga måttlinjer. Körs via kön. Ingen deploy. Inget ändrat flöde.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna Z1–Z7, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md, STATUS.md, docs/ref/fasadritning_utredning.md (avsnittet Ritmotor, session 131) och docs/ref/tester.md först. Hitta filer med grep.
- Sessionen körs av kön utan fönster. Ingen svarar på frågor.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except.
- All körning via bash scripts/k.sh, även git. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Rå utdata under varje beteckning, ordagrant ur logs/k.log.
- Högst 60 rader per Write eller Edit.
- Ändringar bara i startklart/generators/fasadritning.py (och fasad_geometri.py om den finns), scripts/e2e_131_fasad.py och nya testfilen. Ingenting under startklart/routes/, static/ eller i zip, mejl, guide eller resultatsida. kundguide_layout.py och data/byggr/*.json ändras inte.
- Inget befintligt test får ändras, tas bort eller skippas, inte heller tests/test_fasadritning_y4.py. Ändras ett mått så att ett Y4-test faller är det koden som är fel. Inga egna nya tester får skippas.
- Installera ingenting. Inga riktiga mejl. Ingen deploy. Ingenting mot produktion. Mot Neon endast SELECT.
- Varje fallet kommando redovisas i rapporten med tid, kommando och utdata (Fallkrav). Delvis gjort är AVVIKELSE. 'Flakigt' är ingen orsak.
- Ett STOPP är ett stopp. Gör inget utöver det som står här. Commit och push utan fråga. Avsluta efter rapporten.

## Bakgrund
Granskning av output/e2e_131/0160/fasadritning.png (Claude i chatten): skalan stämmer (12,4 m = 124 mm) och måtten stämmer mot polygonen, men
1. Fasad långsida saknar taket. Väggen slutar på 2,60 m, nocken på 4,82 m ritas inte, och skorstenen står direkt på takfoten så att den ser 3,2 m hög ut över taket.
2. I Fasad gavel står skorstenen med högerkanten i nockpunkten och benen slutar i luften i stället för i takytan.
3. Måtten är lösa texter långt från ritningen ('Sk över nock 1.00 m', 'Total 5.82 m') utan måttlinjer, och med decimalpunkt.
4. Skalstocken ritas två gånger. Beteckningen står 'LAHÄLL 12:9' och kommunen 'Täby'.

## Z1 — baslinje
bash scripts/k.sh python3 scripts/baslinje.py --head 3f67404 (BASLINJE OK, annars STOPP). git log --oneline -3.

## Z2 — taket i långsidan
Långsidesvyn ritar taket sett från långsidan:
a) sadeltak: takfotslinje på vägghöjd och nocklinje på nockhöjd över hela längden, gavlarnas kanter lodräta mellan dem.
b) valmat: nocklinjen är längd minus bredd lång (minst 0) och centrerad; takfallen går från takfotens hörn till nockens ändar. Gavelvyn för valmat visar samma triangel som sadeltak.
c) pulpettak: långsidan visar en rektangel upp till nockhöjden (högsidan), gaveln en sned linje från vägghöjd till nockhöjd.
d) platt: bara väggarna.
e) Visa ur meta att nocklinjens höjd på papperet i mm är nockhöjd x 10.

## Z3 — skorstenen ur takytan
a) Funktionen takyta_hojd(takform, bredd, vagghojd, nockhojd, y) ger takytans höjd i meter på avståndet y från vänster långsida (sadeltak och valmat: linjärt upp till nocken mitt på bredden och ner igen; pulpettak: linjärt från vägghöjd till nockhöjd; platt: vägghöjd).
b) I båda vyerna börjar skorstenen i takytan på sin plats (takyta_hojd vid skorsten_y_m) och slutar i skorstenens topp. I gavelvyn är skorstenen centrerad på skorsten_y_m. I långsidesvyn ritas den delen av skorstenen som syns ovanför takets kontur.
c) meta får skorstenens nederkant och topp i meter och i mm på papperet för båda vyerna.

## Z4 — måttlinjer, text och huvud
a) Riktiga måttlinjer med tvärstreck eller pilar vid varje vy: vägghöjd och nockhöjd från marklinjen på vänster sida, skorstenens topp över mark och skorstenens höjd över nock på höger sida intill skorstenen, längd respektive bredd under vyn. Texten står mitt på sin måttlinje och överlappar ingen annan linje eller text.
b) Texter: 'Vägg 2,60 m', 'Nock 4,82 m', 'Skorsten över nock 1,00 m', 'Skorstenens topp 5,82 m', '12,4 m'. Decimalkomma överallt.
c) En enda skalstock 0–5 m.
d) Ritningshuvudet: kommunnamn som 'Täby kommun' och beteckningen formaterad med samma funktion som situationsplanen och kundguiden använder (grep, t.ex. full_beteckning eller _bet_utan_kommun), så att det står 'Lahäll 12:9'.
e) Allt innanför sidans marginal (minst 10 mm).

## Z5 — tester
Ny fil tests/test_fasadritning_z5.py:
a) takyta_hojd för alla fyra takformer på y = 0, y = bredd/4 och y = bredd/2.
b) Sadeltak 12 x 8 m: meta ger nocklinjen i långsidan på 46,4 mm (4,64 m) och skorstenens nederkant i gavelvyn lika med takytans höjd vid skorsten_y_m.
c) Skorsten på y = 2,0 m (inte i nocken) ger nederkant 2,6 + 2,0 x tan(27°) m.
d) Valmat 12 x 8 m ger nocklinje 4,0 m lång i meta; valmat 7 x 8 m ger 0.
e) PDF-texten innehåller 'Skorsten över nock 1,00 m', 'Vägg 2,60 m', 'Täby kommun' och 'Lahäll 12:9', och ingen decimalpunkt i måtten (regex på '\d\.\d+ m').
f) Ordet 'Skala 1:100' förekommer i skalstocken högst en gång.

## Z6 — riktiga byggnader igen
scripts/e2e_131_fasad.py får --ut. Kör för alla fem kommuner till output/e2e_132/<kod>/ som i 131. Kör dessutom tre varianter för 0160 till output/e2e_132/0160_varianter/: valmat.png, pulpettak.png och sadeltak_skorsten_sida.png (skorstenen på y = bredd/4). Visa alla matt.txt, storleken på varje PNG och meta för de tre varianterna.

## Z7 — svit, dokument, commits, granskning
Starta servern i standardmiljö. pytest-slutrad (inget fel, högst 1 skipped, tiden syns), grep -c efter 'ANVAND INTE PRODUKTIONS-DB UNDER TESTER' i logs/k.log, python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py. Stoppa servern. Dokumenten enligt 'Dokumentregler' i CLAUDE.md: STATUS.md (session 132 överst), docs/ref/fasadritning_utredning.md (Ritmotor, session 132), docs/ref/tester.md. Kod + push, sedan 'docs: uppdatera CLAUDE.md och STATUS.md' + push. git status --short. python3 scripts/spegla_docs.py. git rev-parse HEAD origin/main. Sist av alla kommandon: python3 scripts/granska.py --session 132 --bas 3f67404, visa FALLNA KOMMANDON och SKIPPADE. Skriv därefter rapporten, med ett avsnitt Förslag. Ingen deploy.
