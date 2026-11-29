# Session 138 — Fasadritning: gavelvyn är spegelvänd, utanpåliggande skorsten på rätt fasad, avklippt text i 390 px. Körs via kön. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna AE1–AE6, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md, STATUS.md, docs/ref/fasadritning_utredning.md, docs/ref/frontend.md och docs/ref/tester.md först. Hitta filer med grep.
- Sessionen körs av kön utan fönster. Ingen svarar på frågor.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except.
- All körning via bash scripts/k.sh, även git. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Rå utdata under varje beteckning, ordagrant ur logs/k.log.
- Högst 60 rader per Write eller Edit.
- Montörsflödet (KUNDFLODE=0) oförändrat. kundguide_layout.py och data/byggr/*.json ändras inte. Bilderna i static/img/takform/ ändras inte.
- Inget befintligt test får ändras, tas bort eller skippas. Inga egna nya tester får skippas.
- Installera ingenting. Inga riktiga mejl. Ingen deploy. Ingenting mot produktion. Mot Neon endast SELECT.
- Varje fallet kommando redovisas med tid, kommando och utdata (Fallkrav). Delvis gjort är AVVIKELSE. Status OK bara när resultatfilen visar det; visa raden ur filen. Statusraden skrivs exakt 'Status: OK'. En skärmbild är bevis först när du öppnat den med Read och beskrivit vad den visar.
- Ett STOPP är ett stopp. Gör inget utöver det som står här. Commit och push utan fråga. Avsluta efter rapporten.

## Bakgrund
Granskning av output/e2e_136 (Claude i chatten). Takformsbilderna syns och 'Danderyds kommun' stämmer. Men:
1. Gavelvyn är spegelvänd. 0160_horn: eldstaden ligger i husets sydvästra hörn (planskissen visar det). I 'Fasad mot väster' står skorstenen till höger (söder), rätt. I 'Fasad mot söder', sedd söderifrån, ska väster vara till vänster, men skorstenen står till höger. 0160_utanp har samma fel: skorstenen vid östra väggen ritas till vänster i södervyn.
2. 0160_utanp: skorstenen står vid östra väggen, men ritningen visar 'Fasad mot väster' med skorstenen i hela höjden mitt på fasaden, som om den satt på västra väggen. Från väster syns den bara ovanför taket. Fasaden som skorstenen sitter på måste vara en av de två ritade vyerna.
3. I 390 px klipps knapptexterna 'Installation' och 'Jag vet taklutningen' av.

## AE1 — baslinje
bash scripts/k.sh python3 scripts/baslinje.py --head b845f02 (BASLINJE OK, annars STOPP). Kör granska_kort.py --session 136 och visa resultatet (136 fick ingen KLAR-fil eftersom Macen tappade anslutningen). git log --oneline -3.

## AE2 — vänster och höger i båda vyerna
a) Skriv ut regeln i koden och i docs/ref/fasadritning_utredning.md: en fasad ritas sedd utifrån mot fasaden; betraktarens vänster är vänster på ritningen. Mot söder: väster till vänster. Mot väster: norr till vänster. Mot norr: öster till vänster. Mot öster: söder till vänster.
b) Rätta gavelvyn (och långsidesvyn om den har samma fel för någon orientering).
c) Test med en rektangel orienterad norr–söder och en öster–väster, med skorstenen i varje hörn: meta ger skorstenens läge i båda vyerna, och testet räknar ut förväntad sida från regeln i a (inte från koden).

## AE3 — utanpåliggande skorsten på rätt fasad
a) Vid rokkanal utanpaliggande väljs vyerna så att fasaden skorstenen sitter på är en av dem (långsida eller gavel efter vilken vägg den står vid); den andra vyn är den angränsande fasaden. Rubrikernas väderstreck följer.
b) I vyn för väggen där skorstenen sitter ritas den från marken längs fasaden till toppen. I den angränsande vyn ritas den vid husets kant på rätt sida enligt AE2a. I en vy där skorstenen står bakom huset ritas bara delen ovanför taket.
c) Planskissens pilar A och B pekar mot de valda fasaderna.
d) Tester med meta för skorsten vid var och en av fyra väggar.

## AE4 — text i 390 px
Knapptexter i steg 2 får inte klippas i 390 px: radbryt eller kortare rader i samma knapp, ingen ändrad formulering. Playwright-test: för varje knapp i steg 2 är scrollWidth <= clientWidth i 390 px.

## AE5 — riktig körning
Starta servern med KUNDFLODE=1. Kör e2e_136.py (eller kopia e2e_138.py) till output/e2e_138/ för 0160 (mitten), 0160_horn (eldstaden i sydvästra hörnet) och fyra utanpåliggande fall 0160_utanp_n, _o, _s, _v (eldstaden vid norra, östra, södra respektive västra väggen). Spara fasadritning.png per fall och steg2_390.png för 0160. Öppna varje PNG med Read och beskriv: vilka fasader som är ritade, på vilken sida skorstenen står i varje vy, och om det stämmer med regeln i AE2a och planskissen. Stoppa servern.

## AE6 — svit, dokument, commits, granskning
Starta servern i standardmiljö. pytest-slutrad (inget fel, högst 1 skipped, tiden syns), grep -c efter 'ANVAND INTE PRODUKTIONS-DB UNDER TESTER' i logs/k.log, python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py. Stoppa servern. Dokumenten: STATUS.md (session 138 överst), docs/ref/fasadritning_utredning.md, docs/ref/tester.md. Kod + push, sedan 'docs: uppdatera CLAUDE.md och STATUS.md' + push. git status --short. python3 scripts/spegla_docs.py. git rev-parse HEAD origin/main. Sist av alla kommandon: python3 scripts/granska.py --session 138 --bas b845f02, visa FALLNA KOMMANDON och SKIPPADE. Skriv därefter rapporten, med ett avsnitt Förslag. Ingen deploy.
