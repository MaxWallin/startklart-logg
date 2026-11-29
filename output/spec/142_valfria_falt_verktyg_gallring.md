# Session 142 — Varning för valfria fält, granskningsverktygen, loggrotation, miljö i tester, e2e-flaggor och gallring av gamla projektmappar. Körs via kön. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna AI1–AI8, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md, STATUS.md, docs/ref/tester.md och docs/ref/frontend.md först. Hitta filer med grep.
- Sessionen körs av kön utan fönster. Ingen svarar på frågor.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except.
- All körning via bash scripts/k.sh, även git. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Rå utdata under varje beteckning, ordagrant ur logs/k.log.
- Högst 60 rader per Write eller Edit.
- Montörsflödet (KUNDFLODE=0) oförändrat. kundguide_layout.py och data/byggr/*.json ändras inte. Pilotrutans text ändras inte.
- Inget befintligt test får ändras, tas bort eller skippas. Inga egna nya tester får skippas.
- Installera ingenting. Inga riktiga mejl. Ingen deploy. Ingenting mot produktion. Mot Neon endast SELECT.
- Ingenting raderas med rm. Gallringen i AI6 flyttar mappar, enligt AI6.
- Varje fallet kommando redovisas med tid, kommando och utdata. Delvis gjort är AVVIKELSE. Status OK bara när resultatfilen visar det; skrivs exakt 'Status: OK'.
- Ett STOPP är ett stopp. Gör inget utöver det som står här. Commit och push utan fråga. Avsluta efter rapporten.

## Bakgrund
Session 141 deployade 120–140 (produktion och main på d2854f9). Granskningen av output/e2e_prod_141 visade: Vallentuna 0115 får 'Fält "Fasadritningar med marklinjer" saknar handling' fast fältet är valfritt (Max beslut 2026-10-14: fältet fylls inte). Max godkände 2026-10-14 07:04 att gamla projektmappar output/eldstad_* gallras.

## AI1 — baslinje
bash scripts/k.sh git rev-parse --short HEAD ska ge d2854f9 och vara lika med origin/main (annars STOPP). bash scripts/k.sh python3 scripts/baslinje.py --head d2854f9 (BASLINJE OK, annars STOPP). git log --oneline -3.

## AI2 — varning för valfria fält
a) Visa (grep) var texten 'saknar handling' byggs och hur fältets lage (kravs/valfri) läses ur data/byggr/<kod>.json.
b) Ett fält med lage=valfri som saknar handling ger ingen varning. Fält med lage=kravs varnar som förut. Resultatsida, mejl och guide får varningen ur samma funktion som i dag (ingen ny parallell väg).
c) Tester: 0115 med fasadfält ger ingen 'saknar handling' för 'Fasadritningar med marklinjer'; ett krävt fält utan handling varnar fortfarande (hitta ett befintligt fall eller bygg ett med testdata i testet, ändra ingen json).

## AI3 — granskningsverktygen
a) granska_kort: COMMITS ska fyllas även när KLAR ännu inte finns (läs head_fore/head_efter ur argument eller git, inte bara ur KLAR). STATUS PER BETECKNING ska känna igen 'Status: **OK**' och 'Status: OK'. TESTÄNDRINGAR ska ta med Edit/MultiEdit även på testfiler som skapats i sessionen.
b) scripts/produktionskommando.py, funktionen kommando_ordagrant_i_prompter: normalisera både kommandot och promptraden med shlex, så att ett kommando som står ordagrant i prompten matchar utan extra citattecken runt hela raden (session 141 behövde en udda variant).
c) Tester för varje punkt i a och b. Kör python3 scripts/granska_kort.py --session 140 och visa att COMMITS och STATUS PER BETECKNING inte är tomma.

## AI4 — loggrotation och miljö i tester
a) output/ko/vakt.log och output/ko/bevakare.log: när en fil passerar 1 MB döps den om till <namn>.1 (en tidigare .1 skrivs över) och en ny fil påbörjas. Gör det där loggen skrivs (scripts/ko/). Test med en temporär katalog.
b) tests/conftest.py: en autouse-fixtur sparar os.environ före varje test och återställer den efter (session 139 läckte STARTKLART_REPO och gav 50 skipped). Test som visar att en variabel som sätts i ett test är borta i nästa.

## AI5 — e2e-flaggor och pilotrutans markör
a) scripts/e2e_prod.py får valfria flaggor för fasadfälten: --takform, --vagghojd, --taklutning, --skorsten-over-nock (samma fält som scripts/e2e_138.py fyller). Utan flaggor beter sig skriptet som i dag. Skriptet körs inte mot produktion i den här sessionen; prova det mot den lokala servern med --bas-url till localhost.
b) Pilotrutans element i både #pilot-info och #eld-pilot-info får attributet data-pilotbox="1" (ingen synlig ändring). e2e-skripten läser rutan via [data-pilotbox] på steg 1 och sista sidan.

## AI6 — gallring av gamla projektmappar
a) Lista alla kataloger output/eldstad_* med storlek (du -sh) och ändringstid till output/gallring_142.txt (samma format som output/gallring_126.txt, med antal och total storlek sist).
b) Behåll en mapp om dess namn förekommer i tests/, scripts/, docs/, CLAUDE.md, STATUS.md eller output/spec/ (grep -rl på hela mappnamnet), eller om den ändrats de senaste 24 timmarna. Skriv de behållna med skäl i gallring_142.txt.
c) Flytta övriga med mv till ~/.Trash/startklart_gallring_142/. Om mv dit nekas (Operation not permitted): flytta i stället till /Users/max/StartKlart/gallrat_142/ och skriv det i rapporten. Visa antal mappar output/eldstad_* före och efter, och antal i målmappen.
d) Kör hela sviten efter flytten (AI8) så att inget test berodde på en flyttad mapp.

## AI7 — riktig körning
Starta servern med KUNDFLODE=1. Kör eldstadsflödet med fasadfälten (sadeltak, vägg 2,6, taklutning 27, skorsten över nock 1,0, befintlig skorsten) för 0115 och 0160 med e2e_prod.py mot localhost och spara i output/e2e_142/<kod>/: resultatsida_text.txt, zip.txt, pilotruta.txt och sista_sidan.png. 0115 ska sakna raden 'saknar handling'; pilotruta.txt ska ha samma text på STEG1 och SISTA. Skriv också antal sidor i kundguiden för 0162 (pdfinfo) till output/e2e_142/0162_guidesidor.txt, och samma siffra ur output/e2e_140/ eller output/e2e_138/ om en guide för 0162 finns där. Ändra ingenting i guiden. Öppna varje PNG med Read och beskriv den. Stoppa servern.

## AI8 — svit, dokument, commits, granskning
Starta servern i standardmiljö. pytest-slutrad (inget fel, högst 1 skipped, tiden syns), grep -c efter 'ANVAND INTE PRODUKTIONS-DB UNDER TESTER' i logs/k.log, python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py. Stoppa servern. Dokument: STATUS.md (session 142 överst), docs/ref/tester.md, CLAUDE.md bara om Kön-avsnittet behöver raden om loggrotation (håll filen under 30 000 byte). Kod + push, sedan 'docs: uppdatera CLAUDE.md och STATUS.md' + push. git status --short. python3 scripts/spegla_docs.py. git rev-parse HEAD origin/main. Sist av alla kommandon: python3 scripts/granska.py --session 142 --bas d2854f9, visa FALLNA KOMMANDON och SKIPPADE. Skriv därefter rapporten, med ett avsnitt Förslag. Ingen deploy.
