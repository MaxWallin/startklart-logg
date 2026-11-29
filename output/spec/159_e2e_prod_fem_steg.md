# Session 159 — Kontroll i fem kommuner efter deploy 158: e2e_prod.py följer kundflödets fem steg, utredning av fasadsteget vid befintlig skorsten. Inom Claudes gräns (verktyg och kontroll).

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna BD, BE, BF, BG, exakt de och inga andra.

## Regler
- Läs CLAUDE.md, STATUS.md, output/korningar/158/rapport.md och scripts/e2e_prod.py, scripts/e2e_150.py, scripts/e2e_152.py, scripts/e2e_156.py först. All körning via bash scripts/k.sh. Rå utdata under varje beteckning, ordagrant ur logs/k.log.
- Ingen produktkod ändras (startklart/, data/, tester). Bara scripts/e2e_prod.py ändras, under BD. kundguide_layout.py och data/byggr/*.json ändras inte.
- Ingen deploy, inga kommandon mot servern via ssh. Mot produktionssidan bara GET och scripts/e2e_prod.py utan --skicka. Mot Neon bara SELECT. Inga mejl.
- Varje fallet kommando redovisas med utdata och tid. Orsak bara när utdata visar den, annars 'orsaken är inte fastställd'. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. En skärmbild är bevis först när du öppnat den med Read och beskrivit den. Timeout höjs inte som lösning utan att orsaken visats.
- Commit och push utan fråga. Avsluta efter rapporten, utan frågor.

## Bakgrund
Deploy 158 gjord, produktion f4c9d18. AZ föll: e2e_prod.py väntade förgäves på .doc-item i alla fem kommuner. Skriptet är skrivet före sessionerna 150–156 (fasadsteget blev steg 4, fem steg i kundflödet) och klickar #eld-btn-gen direkt efter kartan med fasadfälten i steg 2. Det är inte fastställt om felet sitter i skriptet eller i produktionen.

## BD — e2e_prod.py följer fem steg
Kör först e2e_prod.py mot localhost (server i standardmiljö, KUNDFLODE=1) för 0160 och visa att det faller på samma sätt; spara skärmbild vid felet och beskriv den. Ändra sedan e2e_prod.py så att det följer kundflödets steg som e2e_150/152/156 gör: steg 2 med installatörens företagsnamn 'Testfirma AB', fasadsteget (takform, vägghöjd, lutning, skorsten över nock) i steg 4, sedan generering. Fånga och skriv ut svar från /api/ med status >= 400 under körningen. Kör 0160 mot localhost tills .doc-item syns. Commit 'fix(session159): e2e_prod.py följer kundflödets fem steg'.

## BE — kontroll i fem kommuner mot produktionen
Kör AZ ur output/spec/158_deploy_149_157.md i sin helhet med det ändrade skriptet, till output/e2e_prod_159/{kod}/, med samma parametrar och samma godkännandekrav. Visa allt som AZ kräver per kommun. Öppna steg2.png och steg4.png för 0160 och sista_sidan.png för 0162 med Read och beskriv dem. Faller en kommun i produktionen men inte lokalt: visa API-svaren och skärmbilden, rätta inget, skriv 'PRODUKTIONSFEL' överst i rapporten.

## BF — fasadsteget vid befintlig skorsten
Max beslut: fasadritning krävs i alla fem kommuner även vid befintlig skorsten. 158 Förslag 3 såg att /api/actions/kommunkrav/0160 ger fasad_rokkanal_typer ['invandig','utanpaliggande'] utan 'befintlig'. Visa var i koden fasad_rokkanal_typer bestäms (grep, filnamn och rader), om fasadsteget visas och om N_Fasadritning.pdf hamnar i zip med rokkanal befintlig (ur BE:s zip.txt för alla fem). Utredning, inga ändringar. Avvikelse mot Max beslut: skriv vad som skulle behöva ändras, som Förslag.

## BG — avslut
STATUS.md: session 159 överst enligt dokumentreglerna. Commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py, python3 scripts/spegla_docs.py, bash scripts/server.sh status (stoppad). Sist: python3 scripts/granska.py --session 159 --bas f4c9d18. Skriv därefter rapporten.
