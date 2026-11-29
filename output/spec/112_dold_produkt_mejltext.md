# Session 112 — Dölj Contura 810 Classic, servern lämnar ut mejlets exakta text. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna D1–D6, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md och STATUS.md först, docs/ref/produktregister_dop.md före D2 och docs/ref/eldstad_mejl.md före D3. Hitta filer med grep.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning, ordagrant ur logs/k.log. Skriv aldrig en platshållare i stället för utdata.
- Högst 60 rader per Write eller Edit.
- startklart/generators/kundguide_layout.py ändras inte.
- Ingen ny migration och ingen ny miljövariabel.
- Inga riktiga mejl. Ingen deploy. Ingen ssh. Ingenting körs mot produktion. Mot Neon endast SELECT. Mot R2 endast läsning. Inget skript körs med --apply.
- Kundens namn och e-post lagras inte. Loggen har bara maskerad adress. Det gäller även den nya texten i svaren.
- Tester som bevisar en rättning får inte bygga på påhittade dictar. Befintliga tester ändras inte för att bli gröna.
- Skriv 'OK' bara när det som skulle prövas faktiskt prövades.
- Kan en punkt inte göras: skriv EJ KÖRD med orsak. Hitta inte på utdata och byt inte ut punkten mot något annat.
- Gör inget utöver det som står här. Fel du upptäcker på vägen redovisas, de rättas inte.
- Commit och push görs utan fråga. Avsluta efter rapporten, utan frågor.

## Bakgrund
Beslut av Max:
1. Contura 810 Classic (produkt_id 2d7d7e82-65c4-4f25-adaa-a3485bba0ef1) döljs. Produkten går inte att hitta hos tillverkaren, och dess prestandadeklaration anger andra värden än 810:s (4,0 kW, 82 %, 320 °C, annat provningsorgan) under samma nummer C810-CPR-251015. Raden och dess dokument ligger kvar i registret.
2. Servern lämnar ut mejlets exakta text/plain, så att scripts/e2e_prod.py kan spara den i stället för att bygga om den. Rekonstruktionen från session 111 (_dokument_fran_arcnames, rökkanal 'invandig' hårdkodad) tas bort.

## D1 — baslinje
bash scripts/k.sh --ny git status, git log --oneline -3 (HEAD ska vara f3567eb, annars STOPP), pytest-slutrad.

## D2 — dold produkt
a) Visa med grep alla ställen där montören kan få se eller välja en produkt: listor över varumärken och modeller, sökningar, val av produkt_id i generate och i mejlet. Visa var status 'verifierad' filtreras i dag.
b) En produkt är dold när specs har nyckeln 'dold' med ett datum och en orsak. Dolda produkter visas inte i någon lista eller sökning för montören. Skickas produkt_id för en dold produkt till generate: samma svar som för en okänd produkt. Admin-sidan visar dem som dolda.
c) scripts/backfill_dop_nummer.py och nummerkontrollerna i scripts/kontrollera_integritet.py räknar inte dolda rader när de letar efter delade nummer. Visa vad det ger för Contura 810 (produkt_id 6933380c-e10c-4f87-84c7-4710fedbab09) i en torrkörning när 810 Classic räknas som dold: förväntat FORSLAG med C810-CPR-251015. Simulera inte genom att skriva i databasen: använd en parameter i skriptet för torrkörningen, eller visa det med test.
d) Nytt skript scripts/dolj_produkt.py --produkt-id <id> --orsak <text>. Utan --apply läser det bara och visar raden och vad som skulle skrivas. --apply --bekrafta 1 skriver specs.dold i en transaktion och avbryter om raden redan är dold eller inte finns. Körs inte i den här sessionen.
e) Tester genom routerna med TestClient: en dold produkt syns inte i listorna eller sökningen, och generate avvisar den. Test för skriptet: utan --apply skrivs inget, fel N avbryter.
Visa torrkörningen av dolj_produkt.py för 2d7d7e82-65c4-4f25-adaa-a3485bba0ef1 med orsaken 'Produkten finns inte hos tillverkaren; prestandadeklarationen skiljer sig från 810 under samma nummer'.

## D3 — mejlets exakta text
a) /api/mejl/forhandsvisa och /api/mejl/skicka lämnar båda ut 'text_plain': exakt den text/plain-del som bygg_mejl bygger för utskicket. Samma funktion, ingen egen sammansättning i routen. Ingenting av texten lagras eller loggas.
b) Test genom routerna: text_plain i förhandsvisningen är lika med text/plain-delen i det meddelande som skickas, för samma ärende (transporten ersatt så att inget mejl går iväg).
c) scripts/e2e_prod.py: mejl_fulltext.txt sparas ur förhandsvisningens text_plain. Efter utskick sparas skickas text_plain i mejl_skickad_text.txt, och skriptet skriver om de två är lika. _dokument_fran_arcnames och den hårdkodade rökkanalen tas bort.
d) Kör scripts/e2e_prod.py lokalt (http://localhost:8000, MEJL_AKTIV=1, utan --skicka) för 0160 LAHÄLL 12:9 till output/e2e_112/lokalt_0160/. Visa hela mejl_fulltext.txt.

## D4 — hela sviten
Var och en med egen utdata: pytest-slutrad med lokal server igång (inget test får falla), python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py.

## D5 — dokumenten
Följ 'Dokumentregler' i CLAUDE.md. STATUS.md: session 112 överst. docs/ref/produktregister_dop.md: hur en produkt döljs. docs/ref/eldstad_mejl.md: text_plain i svaren. Visa head -20 STATUS.md.

## D6 — commits, spegling, städning
Kod + push. Därefter dokumenten med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Visa git show --stat HEAD och git status --short. Sedan python3 scripts/spegla_docs.py, cat output/docs/git_log.txt och lsof -ti:8000, som ska vara tom. Ingen deploy.
