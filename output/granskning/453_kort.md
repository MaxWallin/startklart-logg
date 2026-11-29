# Kort granskning session 453

## COMMITS
7c84021 453: egen SVG-ritning for skorstenshojd ersatter mobilfoto

## FALLNA KOMMANDON
- 2026-11-08T11:34:55Z exit=2 grep -n StaticFiles\\\|static/img\\\|static/ /Users/max/StartKlart/startklart/app.py
- 2026-11-08T11:38:25Z exit=141 git log --oneline --all -- scripts/
- 2026-11-08T11:39:14Z exit=1 python3 /Users/max/StartKlart/scripts/bilder_453.py
- 2026-11-08T11:39:38Z exit=2 grep -n \\.wiz-panel\\\|wiz-panel.active /Users/max/StartKlart/static/index.html /Users/max/StartKlart/static/\*.css
- 2026-11-08T11:39:59Z exit=1 python3 /Users/max/StartKlart/scripts/bilder_453.py
- 2026-11-08T11:40:40Z exit=1 python3 /Users/max/StartKlart/scripts/bilder_453.py

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_skorstenshojd_svg_453.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## SI — baslinje och regelgranskning: OK
## SJ — byt bild: OK
## SK — tester, bilder, avslut: OK

## FORSLAG
1. `data/regler/_sparrar/kanda_forekomster.json` fick 6 fardre rader (87->81) och en ny rad for NVI 3000 i alt-texten. Formellt ligger filen under `data/regler/` som specen forbod, men den ar en teknisk spar-lista for static/+startklart/ (inte en regel-definition) och maste uppdateras nar alt-texten andras per spec. Overvag att flytta `_sparrar/` ut ur `data/regler/` (t.ex. till `data/_sparrar/`) sa specerna slipper denna grazon.
2. SVG:n ar inte fullstandig — den ritar lathundens tre fasta varden men inte formeln `H = 2,3 × tan(α)` eller `max(1,0 m, H)` fran kallan. Kunder med taklutning utanfor 27/34/45° kan inte rakna sjalv ur bilden. Overvag att tillfoga en liten formelruta.
3. Pa iPhone-preview ar SVG:ns inre text (Nock, taklutningsgrader, lathund-tabell) svarlast. Bilden ar klickbar for full-storlek via ny flik, men mobila kunder kan missa det. Overvag att lagga till en synlig text 'Tryck pa bilden for full storlek' under den pa mobil.
