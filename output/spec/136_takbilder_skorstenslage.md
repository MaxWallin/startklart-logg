# Session 136 — Rättningar efter 135: takformsbilderna visas inte, skorstenens läge följer eldstaden, utanpåliggande skorsten längs väggen, kommunnamn, mobilbredd. Körs via kön. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna AD1–AD7, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md, STATUS.md, docs/ref/frontend.md, docs/ref/fasadritning_utredning.md och docs/ref/tester.md först. Hitta filer med grep.
- Sessionen körs av kön utan fönster. Ingen svarar på frågor.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except. HTML är UTF-8 med riktiga å, ä, ö i visningstext.
- All körning via bash scripts/k.sh, även git. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Rå utdata under varje beteckning, ordagrant ur logs/k.log.
- Högst 60 rader per Write eller Edit.
- Montörsflödet (KUNDFLODE=0) oförändrat. kundguide_layout.py och data/byggr/*.json ändras inte. Bilderna i static/img/takform/ ritas inte om; de får bara ersättas med cp från /Users/max/StartKlart/output/spec/134_takform/ eller rensas från metadata utan att polygonerna ändras.
- Inget befintligt test får ändras, tas bort eller skippas (inte heller tests/test_fasad_steg2.py). Inga egna nya tester får skippas.
- Installera ingenting. Inga riktiga mejl. Ingen deploy. Ingenting mot produktion. Mot Neon endast SELECT.
- Varje fallet kommando redovisas med tid, kommando och utdata (Fallkrav). Delvis gjort är AVVIKELSE. Status OK bara när resultatfilen visar det; visa raden ur filen. Statusraden skrivs exakt 'Status: OK' (utan fetstil). En skärmbild räknas som bevis först när du har öppnat den med Read och beskrivit vad den visar.
- Ett STOPP är ett stopp. Gör inget utöver det som står här. Commit och push utan fråga. Avsluta efter rapporten.

## Bakgrund
Granskning av output/e2e_135/0160/steg2_1280.png och steg2_390.png (Claude i chatten): de fyra takformskorten visar trasiga bildikoner i stället för husen, trots att rapporten sa Status OK. Rökrördiameterns knapprad går utanför skärmen i 390 px ('Annat' syns inte). Fasadritningen för Danderyd säger 'Danderyd kommun'; kommunens namn är 'Danderyds kommun' (och 'Österåkers kommun'). Max har beslutat (2026-10-13) att skorstenen ritas där eldstaden placeras på planritningen (ingen egen punkt). Det är inte visat att skorstenen flyttar sig när eldstaden flyttas. Utanpåliggande skorsten ritas i dag genom taket; den står utanför ytterväggen.

## AD1 — baslinje
bash scripts/k.sh python3 scripts/baslinje.py --head db0d9e7 (BASLINJE OK, annars STOPP). git log --oneline -3.

## AD2 — takformsbilderna
a) Ta reda på varför bilderna inte visas: HTTP-status och Content-Type för /static/img/takform/sadeltak.svg från servern, img-elementens src i HTML, och om filerna innehåller en metadata-del (c2pa) som stör. Visa utdata.
b) Rätta orsaken. Bilderna ska se ut som i /Users/max/StartKlart/output/spec/134_takform/referens_steg2.png.
c) Playwright-test: för alla fyra kort är img.complete sant och naturalWidth större än 0.

## AD3 — mobilbredd
I 390 px får ingen rad i steg 2 gå utanför skärmen (document.documentElement.scrollWidth <= 390). Rökrördiameterns knappar radbryts. Playwright-test för steg 2 i 390 px med KUNDFLODE=1 och KUNDFLODE=0.

## AD4 — kommunnamnet
a) Visa var kommunnamnet till sidhuvuden kommer ifrån (kundguide, fasadritning) och vad det blir för alla fem kommuner.
b) Rätta så att det blir 'Täby kommun', 'Norrtälje kommun', 'Vallentuna kommun', 'Österåkers kommun', 'Danderyds kommun' i kundguiden och fasadritningen. En tabell på ett ställe, ingen kopia. Test för alla fem.

## AD5 — skorstenens läge och utanpåliggande skorsten
a) Test genom API:t: två anrop för 0160 med samma fält men olika placement_x/placement_y ger olika skorsten_x_m eller skorsten_y_m i fasadritningens meta och skorstenen på olika ställen i fasadritningen (visa båda värdena). Lägg meta i svaret eller i projektmappen så att testet läser det som produkten räknat.
b) Vid rokkanal utanpaliggande ritas skorstenen längs den yttervägg som ligger närmast eldstadens punkt: i vyn för den fasaden från marken längs väggen upp till skorstenens topp, i den andra vyn vid väggens kant. Planskissen visar skorstenen vid väggen. Test med meta.

## AD6 — riktig körning
Starta servern med KUNDFLODE=1. scripts/e2e_135.py (eller kopia e2e_136.py) för 0160 och 0162 till output/e2e_136/<kod>/ som i 135, plus 0160 med eldstaden i ett annat hörn till output/e2e_136/0160_horn/ och 0160 med rökkanal utanpåliggande till output/e2e_136/0160_utanp/. Öppna steg2_1280.png, steg2_390.png och fasadritningarna (som PNG) med Read och beskriv dem. Visa resultatsida_text.txt, zip.txt och kommunraden ur fasadritningarna. Stoppa servern.

## AD7 — svit, dokument, commits, granskning
Starta servern i standardmiljö. pytest-slutrad (inget fel, högst 1 skipped, tiden syns), grep -c efter 'ANVAND INTE PRODUKTIONS-DB UNDER TESTER' i logs/k.log, python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py. Stoppa servern. Dokumenten enligt 'Dokumentregler' i CLAUDE.md: STATUS.md (session 136 överst), docs/ref/frontend.md, docs/ref/fasadritning_utredning.md, docs/ref/tester.md. Kod + push, sedan 'docs: uppdatera CLAUDE.md och STATUS.md' + push. git status --short. python3 scripts/spegla_docs.py. git rev-parse HEAD origin/main. Sist av alla kommandon: python3 scripts/granska.py --session 136 --bas db0d9e7, visa FALLNA KOMMANDON och SKIPPADE. Skriv därefter rapporten, med ett avsnitt Förslag. Ingen deploy.
