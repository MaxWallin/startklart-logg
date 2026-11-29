# Session 135 — Fasadritning i steg 2 för kunden: bildkort för takform och tre mått. Körs via kön. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna AC1–AC7, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md, STATUS.md, docs/ref/frontend.md, docs/ref/kommuner_byggr.md, docs/ref/fasadritning_utredning.md och docs/ref/tester.md först. Hitta filer med grep.
- Sessionen körs av kön utan fönster. Ingen svarar på frågor.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except. HTML är UTF-8 med riktiga å, ä, ö i visningstext.
- All körning via bash scripts/k.sh, även git. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Rå utdata under varje beteckning, ordagrant ur logs/k.log.
- Högst 60 rader per Write eller Edit.
- Montörsflödet (KUNDFLODE=0) oförändrat: den nya delen syns bara när KUNDFLODE=1. kundguide_layout.py och data/byggr/*.json ändras inte. JS har ingen egen regel för om fasadritning krävs; den följer serverns svar (fasadritning_niva) som dagens uppladdningsfält gör.
- Bilderna ritas inte om: kopiera de fyra SVG-filerna med cp från /Users/max/StartKlart/output/spec/134_takform/ till static/img/takform/ och visa cmp. Referens för utseendet: /Users/max/StartKlart/output/spec/134_takform/referens_steg2.png (godkänd av Max).
- Inget befintligt test får ändras, tas bort eller skippas. Inga egna nya tester får skippas.
- Installera ingenting. Inga riktiga mejl. Ingen deploy. Ingenting mot produktion. Mot Neon endast SELECT.
- Varje fallet kommando redovisas med tid, kommando och utdata (Fallkrav). Delvis gjort är AVVIKELSE. Status OK bara när resultatfilen visar det; visa raden ur filen. Statusraden skrivs exakt 'Status: OK' (utan fetstil).
- Ett STOPP är ett stopp. Gör inget utöver det som står här. Commit och push utan fråga. Avsluta efter rapporten.

## Bakgrund
Max har godkänt (2026-10-13) fälten i steg 2: takform (sadeltak, pulpettak, valmat, platt) med en exempelbild per takform, vägghöjd, taklutning eller nockhöjd, och skorstenens höjd över nock (förifylld 1,0). Session 134 gjorde backend. Granskning av 134 (Claude i chatten): fasadritningen ur API:t har 'TÄBY kommun' i huvudet, och de nya fälten läses via request._form för att kringgå tests/test_frontend_kontrakt.py.

## AC1 — baslinje
bash scripts/k.sh python3 scripts/baslinje.py --head 2d87603 (BASLINJE OK, annars STOPP). git log --oneline -3.

## AC2 — kommunnamnet i huvudet
Kommunnamnet i fasadritningens huvud skrivs med samma funktion som kundguidens sidhuvud ('Täby kommun' även när Lantmäteriet ger 'TÄBY'). Test genom API:t för 0160 och 0188 (pdftotext på fasadritningen ur zip).

## AC3 — riktiga formulärfält
Ta bort request._form. Fälten takform, vagghojd_m, taklutning_grader, nockhojd_m, skorsten_over_nock_m blir vanliga Form-parametrar i /api/generate/eldstad, och frontend skickar dem (AC4), så att tests/test_frontend_kontrakt.py passerar oförändrad. skorsten_beskrivning finns kvar i API:t men får inget fält i webben (Max har inte godkänt ett sådant fält).

## AC4 — steg 2 i kundflödet
När KUNDFLODE=1 och servern säger att fasadritning krävs eller är valfri visas en del 'Fasadritning' i steg 2, med ledtexten 'StartKlart ritar fasadritningen åt dig. Svara på frågorna nedan.':
a) 'Vilken takform har huset?' — fyra klickbara kort med bilderna och texterna 'Sadeltak', 'Pulpettak', 'Valmat tak', 'Platt tak' som i referensbilden: knappar (type='button', aria-pressed), vald får blå ram, tangentbord fungerar. Inget förval.
b) 'Vägghöjd (meter)' — sifferfält, ledtext 'Från marken till takfoten, där taket börjar.'
c) Val mellan 'Jag vet taklutningen' (grader) och 'Jag vet nockhöjden' (meter, ledtext 'Från marken till takets högsta punkt.'). Döljs vid Platt tak.
d) 'Skorstenens höjd över nock (meter)' förifylld med 1,0.
e) Länken 'Jag har en egen fasadritning' visar dagens uppladdningsfält; laddar kunden upp en fil skickas inte fälten.
f) Fel från servern (400) visas vid rätt fält med serverns text. Ingen egen validering i JS utöver att alla fält är ifyllda.
g) Komma som decimaltecken accepteras ('2,6').
h) Mobil 390 px: korten två och två, inget sidledes rullande.

## AC5 — tester
Playwright-tester (servern i standardmiljö där det räcker, KUNDFLODE=1 bara via e2e): korten finns och aria-pressed växlar vid page.click; Platt tak döljer taklutning/nockhöjd; montörsflödet (KUNDFLODE=0) visar inte delen; formuläret skickar de fem fälten (fånga anropet med page.route och visa body).

## AC6 — riktig körning i webbläsaren
Starta servern med KUNDFLODE=1 (bash scripts/k.sh bash scripts/server.sh start KUNDFLODE=1). Kör ett skript scripts/e2e_135.py (förlaga e2e_prod.py, --bas http://localhost:8000, inga mejl) för 0160 och 0162 med rokkanal befintlig, där kunden klickar Sadeltak, skriver vägg '2,6', lutning 27 och behåller 1,0. Spara i output/e2e_135/<kod>/: steg2_1280.png och steg2_390.png (fälten ifyllda, sidhuvudet icke-fast via page.add_style_tag), resultatsida.png, resultatsida_text.txt, zip.txt och fasadritningen ur zip. Visa resultatsida_text.txt och zip.txt, och pdftotext-raderna med 'kommun' ur fasadritningen. Stoppa servern.

## AC7 — svit, dokument, commits, granskning
Starta servern i standardmiljö. pytest-slutrad (inget fel, högst 1 skipped, tiden syns), grep -c efter 'ANVAND INTE PRODUKTIONS-DB UNDER TESTER' i logs/k.log, python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py. Stoppa servern. Dokumenten enligt 'Dokumentregler' i CLAUDE.md: CLAUDE.md, STATUS.md (session 135 överst), docs/ref/frontend.md, docs/ref/tester.md. Kod + push, sedan 'docs: uppdatera CLAUDE.md och STATUS.md' + push. git status --short. python3 scripts/spegla_docs.py. git rev-parse HEAD origin/main. Sist av alla kommandon: python3 scripts/granska.py --session 135 --bas 2d87603, visa FALLNA KOMMANDON och SKIPPADE. Skriv därefter rapporten, med ett avsnitt Förslag. Ingen deploy.
