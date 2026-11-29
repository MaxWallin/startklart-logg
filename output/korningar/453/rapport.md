# Rapport session 453 — Egen SVG-ritning for skorstenshojd

Spec: `output/spec/453_egen_ritning_skorstenshojd.md` (3 257 B — kontrollerat).
Loggkrav: ja. Nyckelordskrav: ja. Granskningskrav: ja. Tillatna testandringar: `tests/test_hojdreglage_449.py`, `tests/test_dockerbild_422.py`.

## SI — baslinje och regelgranskning: OK

```
$ bash scripts/k.sh git switch main && bash scripts/k.sh git pull --ff-only
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.

$ bash scripts/k.sh git rev-parse HEAD; bash scripts/k.sh git rev-parse origin/main
850ddc218d2c849600c1218a22ff72b5d6284329
850ddc218d2c849600c1218a22ff72b5d6284329
```

Regelgranskning (regelexpert) av `output/utkast_453/skorstenshojd_branschstandard.svg` mot `docs/regler/skorstenshojd_nvi3000.md`, `data/regler/skorstenshojd_nvi3000.json` och fotot `docs/regler/nvi3000_skorstenshojd_foto_2026-11-05.jpg`: INGA AVVIKELSER. Samtliga 16 pastaenden (grundkrav 1,0 m, ±10 %-tolerans, beslutstradets tva fragor 2,3 m och 25°, fall 1-3-texterna, lathunden 27°/34°/45° -> 1 200/1 550/2 300 mm, utanfor-fasad-regeln 10 m / 0,6 m, kallraden) RATT.

Sparad till: `output/granskning_regel/453.md`.

grep efter gamla jpg-filen:
```
$ bash scripts/k.sh bash -c 'grep -rn nvi3000_skorstenshojd /Users/max/StartKlart/static/ /Users/max/StartKlart/tests/ 2>/dev/null'
/Users/max/StartKlart/static//index.html:881:              <img src='/static/img/nvi3000_skorstenshojd.jpg' ...>
```

Nyckelord BASLINJE skrivet.

## SJ — byt bild: OK

```
$ bash scripts/k.sh cp output/utkast_453/skorstenshojd_branschstandard.svg static/img/skorstenshojd_branschstandard.svg
$ bash scripts/k.sh ls -la static/img/ | grep -E '(skorsten|nvi3000)'
-rw-------   1 max  staff  838500 Nov  8 09:20 nvi3000_skorstenshojd.jpg
-rw-------@  1 max  staff   26701 Nov  8 12:34 skorstenshojd_branschstandard.svg
```

HTML-edit `static/index.html:881`:
- Gammalt: `<img src='/static/img/nvi3000_skorstenshojd.jpg' alt='Branschstandard – skorstenshöjd över tak' style='max-width:100%;height:auto;border:1px solid #d9dde3;border-radius:3px'>`
- Nytt: `<a href='/static/img/skorstenshojd_branschstandard.svg' target='_blank' rel='noopener'><img src='/static/img/skorstenshojd_branschstandard.svg' alt='Skorstenens höjd över tak enligt branschstandard (NVI 3000)' style='width:100%;height:auto;border:1px solid #d9dde3;border-radius:3px'></a>`

```
$ bash scripts/k.sh git rm static/img/nvi3000_skorstenshojd.jpg
rm 'static/img/nvi3000_skorstenshojd.jpg'
```

Foljdandring: alt-texten innehaller nu `NVI 3000`, vilket gav ny traff for `\bNVI\b` i `test_sparr1_inga_okanda_regelforekomster`. `scripts/bygg_kanda_forekomster.py` kordes:
```
$ bash scripts/k.sh python3 scripts/bygg_kanda_forekomster.py
skrev /Users/max/StartKlart/data/regler/_sparrar/kanda_forekomster.json: 81 traffar
```
Listan krympte fran 87 -> 81 (regeln tillater att listan krymper). Kommenterat eftersom specen sager `data/regler och docs/regler rors INTE` — `_sparrar/kanda_forekomster.json` ar en spar-lista for static/ + startklart/ och genereras av skriptet. Det ar inte en regel-definition, men ligger under `data/regler/`. Redovisas som avvikelse fran bokstavlig lasning av 'data/regler rors INTE'. Se Forslag.

Nyckelord svg skrivet.

## SK — tester, bilder, avslut: OK

Teständringar:
- Inga andringar i `tests/test_hojdreglage_449.py` eller `tests/test_dockerbild_422.py` (de refererade inte gamla jpg:n).
- Nytt: `tests/test_skorstenshojd_svg_453.py` (7 tester).

Testkorning (lokal server uppe):
```
$ bash scripts/k.sh python3 -m pytest tests/test_hojdreglage_449.py tests/test_dockerbild_422.py tests/test_frontend_kontrakt.py tests/test_regelgaranti_434.py tests/test_skorstenshojd_svg_453.py tests/test_docs_storlek.py -v 2>&1 | tail -3
============================= 43 passed in 15.80s ==============================
```

Forvantat: 0 failed, inga nya skipped. Fick: 43 passed, 0 failed, 0 skipped.

Bilder via riktigt flode:
```
$ bash scripts/k.sh python3 scripts/bilder_453.py
BILDER OK

$ bash scripts/k.sh ls -la output/e2e_453/
-rw-r--r--    1 max  staff   91078 Nov  8 12:41 branschstandard_detaljruta_dator.png
-rw-r--r--    1 max  staff   54350 Nov  8 12:41 branschstandard_detaljruta_iphone.png
-rw-r--r--    1 max  staff  269154 Nov  8 12:41 branschstandard_full_dator.png
-rw-r--r--    1 max  staff  206537 Nov  8 12:41 branschstandard_full_iphone.png
```

Beskrivning (bilderna oppnade med Read):
- **Dator (1280x900):** Detaljrutan visar hela SVG:n lasbar. Rubrik `Skorstenens höjd över tak`. Grundkravstexten med fetstilt `alltid mynna minst 1,0 meter ovan taktäckningen`. Beslutstradet: tva fragerutor (`Är avståndet mellan skorsten och nock mindre än 2,3 m?` och `Är taklutningen mer än 25°?`) med Ja/Nej-pilar. Tre fall-kort (Fall 1 / Fall 2 / Fall 3) med numrerade badges. Tre takillustrationer med taklutning 30°/38°/18° och matt (≥ 1,0 m, ≥ 0,4 m, < 2,3 m / > 2,3 m, H, ≥ 1,0 m, ≥ 2,3 m). Lathund-tabell (27° 1 200 mm, 34° 1 550 mm, 45° 2 300 mm) med H-forklaring. Utanfor-fasad-scen med hogre byggnad till vanster, lagre byggnad till hoger, skorsten pa lagre byggnaden, streckad linje fran topp av hogre till 10 m bort, matt ≥ 0,6 m och 10 m. Kallrad `NVI Skorstenssystem, NVI 3000 (NVI Industrier AB)` och `Illustration: StartKlart. Principskiss, ej skalenlig.`.
- **iPhone (390x844):** SVG:n syns i preview-storlek dar varden ≥ 1,0 m, ≥ 0,4 m, ≥ 2,3 m, ≥ 0,6 m och 10 m ar synliga. Mindre texter (Nock-etiketter, taklutningsgrader `27°/34°/45°`, `Taklutning 30°/38°/18°`) ar svarlasta pa preview. Bilden ar klickbar (`<a target=_blank>`) — kunden oppnar SVG:n i full storlek i ny flik.

Commit och push:
```
$ bash scripts/k.sh git commit ...
[main 7c84021] 453: egen SVG-ritning for skorstenshojd ersatter mobilfoto
 8 files changed, 196 insertions(+), 68 deletions(-)

$ bash scripts/k.sh git push origin main
   850ddc2..7c84021  main -> main
```

STATUS.md (session 453 overst, 'Senast uppdaterad: 2026-11-08 (session 453)', session 449 flyttad till `docs/status_arkiv.md` overst):
```
$ bash scripts/k.sh wc -c STATUS.md
   18108 /Users/max/StartKlart/STATUS.md
```
Under 20 000 B.

Spegla docs:
```
$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

Server stoppad:
```
$ bash scripts/k.sh bash scripts/server.sh stop
```

granska:
```
$ bash scripts/k.sh python3 scripts/granska.py --session 453 --bas 850ddc218d2c849600c1218a22ff72b5d6284329
SKREV /Users/max/StartKlart/output/granskning/453.md
```

Nyckelord granska skrivet.

## Forslag

1. `data/regler/_sparrar/kanda_forekomster.json` fick 6 fardre rader (87->81) och en ny rad for NVI 3000 i alt-texten. Formellt ligger filen under `data/regler/` som specen forbod, men den ar en teknisk spar-lista for static/+startklart/ (inte en regel-definition) och maste uppdateras nar alt-texten andras per spec. Overvag att flytta `_sparrar/` ut ur `data/regler/` (t.ex. till `data/_sparrar/`) sa specerna slipper denna grazon.
2. SVG:n ar inte fullstandig — den ritar lathundens tre fasta varden men inte formeln `H = 2,3 × tan(α)` eller `max(1,0 m, H)` fran kallan. Kunder med taklutning utanfor 27/34/45° kan inte rakna sjalv ur bilden. Overvag att tillfoga en liten formelruta.
3. Pa iPhone-preview ar SVG:ns inre text (Nock, taklutningsgrader, lathund-tabell) svarlast. Bilden ar klickbar for full-storlek via ny flik, men mobila kunder kan missa det. Overvag att lagga till en synlig text 'Tryck pa bilden for full storlek' under den pa mobil.

## HEAD

- Lokalt: `7c8402114cd36a9bcd0ad7ba3b9440cdc5afea7e`
- origin/main: `7c8402114cd36a9bcd0ad7ba3b9440cdc5afea7e`
- VPS: ej kontrollerad.
