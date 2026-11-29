# Session 156 — Fasadsteget: reglagens spår syns, förhandsvisningen kan förstoras. Rest från granskningen av 152 (inom Claudes gräns, skissen godkänd av Max 2026-10-14). Körs via kön. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna AV1–AV5, exakt de och inga andra.

## Bakgrund
output/e2e_152/0160/steg4_1280.png: reglagen för vägghöjd och taklutning visas som en ruta med en blå punkt, utan synligt spår (skissen output/mockups/mockup_fasadsteg.png visar ett spår med fylld del till vänster om punkten). Förhandsvisningen är läsbar i full upplösning (forhandsvisning_utsnitt.png) men småstil i sidan på 1280 px.

## Regler
- Läs CLAUDE.md, STATUS.md, docs/ref/frontend.md (steg 4) och docs/ref/tester.md. Öppna skissen och steg4_1280.png med Read. All körning via bash scripts/k.sh.
- Bara steg 4 i KUNDFLODE=1, bara CSS/HTML/JS. Inga ändrade värden, gränser eller API. Befintliga tester får inte ändras, tas bort eller skippas, utom det enda testet i AV5.
- JS enkla citattecken. Högst 60 rader per Write eller Edit. Inga riktiga mejl, ingen deploy, ingenting mot produktion. Delvis gjort = AVVIKELSE. Status OK bara när det syns i bilden, exakt 'Status: OK'. Commit och push utan fråga, avsluta utan frågor.

## AV1 — baslinje
Baslinje enligt CLAUDE.md. git status, git log --oneline -3.

## AV2 — reglagen
input type='range' får synligt spår (grått) med fylld del (samma blå som knapparna) fram till punkten, i Chrome och Safari (WebKit-prefix), utan ram runt reglaget. Spåret ligger på samma rad som sifferfältet som i skissen.

## AV3 — förstora förhandsvisningen
Klick på förhandsvisningen (och en liten knapp 'Förstora' i kortets hörn) öppnar bilden i full storlek i ett lager över sidan med stängknapp och Esc; inget nytt anrop till servern. Fungerar på 390 px (bilden kan panoreras/zoomas med fingrarna eller visas i full bredd).

## AV4 — körning, svit, avslut
Server med KUNDFLODE=1: kör scripts/e2e_150.py (utöka vid behov) för 0160 till output/e2e_156/0160/: steg4_1280.png, steg4_390.png, forstorad_1280.png (lagret öppet). Öppna bilderna med Read och jämför reglagen mot skissen. Stoppa servern. Hela sviten i standardmiljö (inget fel, högst 1 skipped). STATUS.md (session 156 överst), docs/ref/frontend.md. Commit 1 'fix(session156): reglagens spar och forstorad forhandsvisning', commit 2 'docs: uppdatera CLAUDE.md och STATUS.md', push. python3 scripts/spegla_docs.py, bash scripts/server.sh status (stoppad). Sist: python3 scripts/granska.py --session 156 --bas <HEAD före sessionen>. Skriv därefter rapporten, med ett avsnitt Förslag.

## AV5 — sidantalstest 0162 (beslut i chatten 2026-10-15 18:50)
I tests/test_kundflode_installator.py ändras test_aq_sidantal_0162_tva_sidor till att kräva högst 2 sidor (assert len(...) <= 2) och byter namn till test_aq_sidantal_0162_hogst_tva_sidor. Skäl: session 154 kortade Danderyds tabell efter kartläggningen så guiden ryms på 1 sida; Max beslut 2026-10-14 är att guiden FÅR vara 2 sidor, inte måste. AV5 görs före hela sviten och granska i AV4. Detta är den enda teständring som är tillåten i sessionen; visa före/efter-rad. Hela sviten ska därefter ge inget fel.
