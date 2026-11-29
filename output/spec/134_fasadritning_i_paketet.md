# Session 134 — Fasadritning: rättningar i planskissen, och fasadritningen in i paketet via API:t (backend). Körs via kön. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna AB1–AB7, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md, STATUS.md, docs/ref/fasadritning_utredning.md (Ritmotor 131–133), docs/ref/kommuner_byggr.md, docs/ref/eldstad_mejl.md och docs/ref/tester.md först. Hitta filer med grep.
- Sessionen körs av kön utan fönster. Ingen svarar på frågor.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except.
- All körning via bash scripts/k.sh, även git. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Rå utdata under varje beteckning, ordagrant ur logs/k.log.
- Högst 60 rader per Write eller Edit.
- Ingen ändring i static/ (frontend görs i nästa session). Montörsflödet (KUNDFLODE=0) oförändrat: utan de nya fälten i anropet blir allt exakt som i dag. kundguide_layout.py och data/byggr/*.json ändras inte (guidens texter byts via d['texter']).
- Regler i produkten gäller: zip = mejlets bilagor, resultatsida/mejl/guide ur samma funktioner (saknade_handlingar, upload.py), filnamn efter innehåll, kunden får alltid PDF.
- Inget befintligt test får ändras, tas bort eller skippas. Inga egna nya tester får skippas.
- Installera ingenting. Inga riktiga mejl. Ingen deploy. Ingenting mot produktion. Mot Neon endast SELECT.
- Varje fallet kommando redovisas med tid, kommando och utdata (Fallkrav). Delvis gjort är AVVIKELSE. Status OK bara när resultatfilen visar det; visa raden ur filen. Statusraden skrivs exakt 'Status: OK' (utan fetstil) så att granska_kort hittar den.
- Ett STOPP är ett stopp. Gör inget utöver det som står här. Commit och push utan fråga. Avsluta efter rapporten.

## Bakgrund
Max har godkänt (2026-10-13) fälten i steg 2 för kundflödet: takform (sadeltak, pulpettak, valmat, platt), vägghöjd, taklutning eller nockhöjd, skorstenens höjd över nock (förifylld 1,0). Den här sessionen gör backend: API:t tar emot fälten och StartKlart ritar fasadritningen och lägger den i paketet. Frontend med bildkort kommer i session 135.
Granskning av output/e2e_133/0160_beskrivning (Claude i chatten): planskissen är inte i 1:200 (långsidan 12,4 m mäter cirka 27 mm på A4, borde vara 62 mm), A/B-pilarna är korta streck som pekar bort från huset, norrpilen och texten 'Planskiss 1:200' står långt från skissen, och skorstensbeskrivningen i gavelvyn går in i måttlinjen 'Skorsten över nock'.

## AB1 — baslinje
bash scripts/k.sh python3 scripts/baslinje.py --head f888a5f (BASLINJE OK, annars STOPP). git log --oneline -3.

## AB2 — planskissen och textkrock
a) Planskissen i exakt 1:200 (1 m = 5 mm). meta får planskissens långsida i mm; test att 12,4 m ger 62,0 mm (±0,5).
b) Norrpilen och texten 'Planskiss 1:200' står direkt intill skissen (inom 15 mm från dess omslutande ruta).
c) A och B ritas som pilar med pilspets som pekar mot mitten av respektive fasad, från utsidan, med bokstaven vid pilens början.
d) Skorstensbeskrivningen krockar inte med någon måttlinje eller annan text: kontrollera med textens och linjernas omslutande rutor i meta (test).
e) Flytta raden om fasadritning.py från 'Regler i produkten som inte får brytas' i CLAUDE.md till ett eget avsnitt eller docs/ref/fasadritning_utredning.md (den är ingen produktregel). CLAUDE.md under 30 000 byte.

## AB3 — API:t tar emot fälten
a) Visa (grep) hur /api/generate/eldstad tar emot fält i dag och var 'fasad' (kundens uppladdade fasadritning) hanteras, var saknade_handlingar räknar 'fasad', och var _HANDLINGSNAMN/_plan_zip_entries sätter filnamnen.
b) Nya valfria formulärfält: takform, vagghojd_m, taklutning_grader, nockhojd_m, skorsten_over_nock_m (standard 1,0), skorsten_beskrivning. Validering i servern med samma regler som rita_fasadritning (felet ger 400 med svensk text och fältets namn). Skickas varken takform eller vagghojd_m är allt som i dag.
c) Finns fälten och ingen uppladdad fasadritning: servern hämtar byggnadens polygon (samma väg som planritningen), räknar skorstenens punkt ur placement_x/placement_y på samma sätt som planritningen, och ritar med rita_fasadritning (polygon och skorsten_punkt med). PDF:en blir dokumentet 'fasad' i projektet. Laddar kunden upp en egen fasadritning gäller den, och fälten ignoreras.
d) Filnamnet efter innehåll: 'Fasadritning' i _HANDLINGSNAMN, numrerat i samma ordning som övriga handlingar.
e) meta['form_varning'] läggs i svaret som varning: 'Huset är inte rektangulärt. Fasadritningen visar huset förenklat som en rektangel. Kontrollera ritningen eller ladda upp en egen.' Varningen visas med befintlig varningsväg på resultatsidan (ingen ny frontendkod).

## AB4 — samma källa överallt
a) När fasadritningen är ritad: saknade_handlingar räknar den inte som saknad; resultatsidan, mejlets bilagelista, guidens tabell och zip visar samma fil ur samma funktioner.
b) Tester: anrop med fälten för 0160 och 0188 ger fasadritningen i zip, i upload_rader och inte i saknade_handlingar; anrop utan fälten ger exakt samma zip-lista och saknade_handlingar som före sessionen (jämför med en körning på baslinjen sparad som textfil, inga påhittade förväntningar); uppladdad fasad vinner över fälten; ogiltig vägghöjd ger 400.

## AB5 — riktig körning
Starta servern i standardmiljö. Ett skript scripts/e2e_134_fasad.py (curl eller requests mot http://localhost:8000, inga mejl) kör för alla fem testfastigheterna med rokkanal befintlig, sadeltak, vägg 2,6 m, lutning 27 grader, skorsten 1,0 m, och sparar per kommun i output/e2e_134/<kod>/: zip.txt (medlemmar och storlek), saknade.txt, varningar.txt och fasadritningen ur zip. Plus 0160 utan fälten till output/e2e_134/0160_utan/ (zip.txt och saknade.txt ska vara som före sessionen). Visa alla zip.txt och saknade.txt.

## AB6 — svit och dokument
pytest-slutrad med servern igång i standardmiljö (inget fel, högst 1 skipped, tiden syns), grep -c efter 'ANVAND INTE PRODUKTIONS-DB UNDER TESTER' i logs/k.log, python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py. Stoppa servern. Dokumenten enligt 'Dokumentregler' i CLAUDE.md: CLAUDE.md (nya fält i API:t), STATUS.md (session 134 överst), docs/ref/kommuner_byggr.md (API-fälten), docs/ref/fasadritning_utredning.md, docs/ref/tester.md.

## AB7 — commits, granskning, spegling
Kod + push. 'docs: uppdatera CLAUDE.md och STATUS.md' + push. git status --short. python3 scripts/spegla_docs.py. git rev-parse HEAD origin/main. Sist av alla kommandon: python3 scripts/granska.py --session 134 --bas f888a5f, visa FALLNA KOMMANDON och SKIPPADE. Skriv därefter rapporten, med ett avsnitt Förslag. Ingen deploy.
