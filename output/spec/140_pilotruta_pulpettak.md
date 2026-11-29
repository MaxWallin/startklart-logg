# Session 140 — Pilotrutan i kundflödet med Max godkända text, och pulpettak i spegelvänd gavelvy. Körs via kön. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna AG1–AG6, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md, STATUS.md, docs/ref/frontend.md, docs/ref/fasadritning_utredning.md och docs/ref/tester.md först. Hitta filer med grep.
- Sessionen körs av kön utan fönster. Ingen svarar på frågor.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except. HTML är UTF-8 med riktiga å, ä, ö i visningstext.
- All körning via bash scripts/k.sh, även git. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Rå utdata under varje beteckning, ordagrant ur logs/k.log.
- Högst 60 rader per Write eller Edit.
- Montörsflödet (KUNDFLODE=0) oförändrat, också dess pilotruta. kundguide_layout.py och data/byggr/*.json ändras inte.
- Pilotrutans text får inte ändras med ett enda tecken.
- Inget befintligt test får ändras, tas bort eller skippas. Inga egna nya tester får skippas.
- Installera ingenting. Inga riktiga mejl. Ingen deploy. Ingenting mot produktion. Mot Neon endast SELECT.
- Varje fallet kommando redovisas med tid, kommando och utdata (Fallkrav). Delvis gjort är AVVIKELSE. Status OK bara när resultatfilen visar det; skrivs exakt 'Status: OK'. En skärmbild är bevis först när du öppnat den med Read och beskrivit vad den visar.
- Ett STOPP är ett stopp. Gör inget utöver det som står här. Commit och push utan fråga. Avsluta efter rapporten.

## Bakgrund
Max beslutade 2026-10-12 20:55 att kundflödet ska ha en pilotruta som alltid syns, med exakt denna text:
'Du är en del av piloten för StartKlart. Under piloten tar vi fram alla handlingar som behövs till din anmälan, och du skickar själv in den till kommunen. Efter piloten blir StartKlart ombud: din installatör skapar och följer då anmälan här åt dig.'
Session 138 föreslog: pulpettak speglas inte i gavelvyn när vyn är spegelvänd (skorstenen flyttas men takfallet ritas åt fel håll).

## AG1 — baslinje
Läs head_efter ur output/ko/139/KLAR (finns den inte: STOPP). bash scripts/k.sh python3 scripts/baslinje.py --head <den> (BASLINJE OK, annars STOPP). git log --oneline -3.

## AG2 — pilotrutan
a) Visa (grep) dagens pilotruta(or) i static/ och hur KUNDFLODE styr vad som visas.
b) När KUNDFLODE=1 visas rutan med texten ovan på alla steg i kundflödet, inklusive sista sidan, och ersätter dagens pilotruta i kundflödet. Den kan inte stängas. Montörsflödet visar sin nuvarande pilotruta oförändrad.
c) Rutan följer sidans befintliga stil för informationsrutor (hitta en befintlig klass, skapa ingen ny färg). Läsbar i 390 px utan sidledes rullning.
d) Playwright-tester: med KUNDFLODE=1 finns exakt texten (jämför hela strängen) på steg 1, 2, 3 och sista sidan; med KUNDFLODE=0 finns den inte och montörsflödets ruta är oförändrad.

## AG3 — pulpettak i spegelvänd vy
a) Visa i fasadritning.py var vyn speglas och hur pulpettakets takfall ritas i gavelvyn.
b) Rätta så att pulpettakets höga sida följer speglingen. Lägg till ett fält i meta för vilken sida (vänster/höger) som är hög i gavelvyn.
c) Test: pulpettak med skorsten i varje hörn och båda orienteringarna från session 138; hög sida enligt regeln 'fasaden sedd utifrån, betraktarens vänster är vänster', räknad i testet utan att anropa ritkoden.

## AG4 — riktig körning
Starta servern med KUNDFLODE=1. Spara i output/e2e_140/: steg1_1280.png, steg1_390.png och sista_sidan_1280.png för 0160 (rutan synlig), samt fasadritning.png för 0160 med pulpettak och eldstaden i sydvästra hörnet (0160_pulpet_horn). Starta om servern utan KUNDFLODE och spara steg1_1280_montor.png. Öppna varje PNG med Read och beskriv vad den visar. Stoppa servern.

## AG5 — svit och dokument
Starta servern i standardmiljö. pytest-slutrad (inget fel, högst 1 skipped, tiden syns), grep -c efter 'ANVAND INTE PRODUKTIONS-DB UNDER TESTER' i logs/k.log, python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py. Stoppa servern. Dokumenten: STATUS.md (session 140 överst), docs/ref/frontend.md, docs/ref/fasadritning_utredning.md, docs/ref/tester.md.

## AG6 — commits, granskning, spegling
Kod + push, sedan 'docs: uppdatera CLAUDE.md och STATUS.md' + push. git status --short. python3 scripts/spegla_docs.py. git rev-parse HEAD origin/main. Sist av alla kommandon: python3 scripts/granska.py --session 140 --bas <HEAD från AG1>, visa FALLNA KOMMANDON och SKIPPADE. Skriv därefter rapporten, med ett avsnitt Förslag. Ingen deploy.
