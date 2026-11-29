# Session 115 — Full disk på Macen, och tester som skriver i produktionens databas. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna G1–G6, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md och STATUS.md först, docs/ref/tester.md och docs/ref/mappstruktur.md före G3. Hitta filer med grep.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except.
- All körning via bash scripts/k.sh, utom i G2 a om disken är full (se där). Rå utdata under varje beteckning, ordagrant ur logs/k.log. Skriv aldrig en platshållare i stället för utdata.
- Högst 60 rader per Write eller Edit.
- Det enda som raderas på datorn är det som G2 säger. Ingenting annat tas bort.
- Inga riktiga mejl. Ingen deploy. Ingen ssh. Ingenting körs mot produktion. Mot Neon endast SELECT. Inget skript körs med --apply.
- Kundens namn och e-post lagras inte. Visa aldrig mottagaradresser omaskerade.
- Ett test får ändras bara om det skriver i Neon (G4), och då står det i rapporten vad som ändrades och varför.
- Skriv 'OK' bara när det som skulle prövas faktiskt prövades.
- Kan en punkt inte göras: skriv EJ KÖRD med orsak. Hitta inte på utdata och byt inte ut punkten mot något annat.
- Gör inget utöver det som står här. Fel du upptäcker på vägen redovisas, de rättas inte.
- Commit och push görs utan fråga. Avsluta efter rapporten, utan frågor.

## Bakgrund (granskning efter session 114)
Godkänt: orsaken till det röda testet och regeln om stopp före deploy.
Två allvarliga fynd:
1. Disken på Macen blev full under session 114. output/ har minst 2000 körmappar från lokala körningar och tester (till exempel 346 slutbesked_lahall_12_9_*, 293 eldstad_taby_lahall_12_9_*, 244 eldstad_norrtalje_marum_8_32_*). Varje körmapp med flygbild är flera MB.
2. Testet från session 112 skrev tre rader med status 'skickad' och run_id 'eldstad_run_42' i mejl_utskick i Neon. Neon är produktionens databas. Testrader i mejl_utskick kan räknas mot gränsen per dygn och stoppa riktiga utskick, och de är falska uppgifter om utskick. Fler tester kan göra samma sak.

## G1 — baslinje och mätning
Om disken är full och k.sh inte kan skriva: gör G2 a först, och G1 därefter.
bash scripts/k.sh --ny git status, git log --oneline -3 (HEAD ska vara 3629f26, annars STOPP). df -h för den volym där repot ligger. du -sh för output, logs, .venv, venv, .pytest_cache, inbox, data och ~/.claude. Antal körmappar i output/ per prefix och deras sammanlagda storlek. Storleken på logs/k.log.

## G2 — frigör utrymme
a) Radera i output/ endast mappar vars namn matchar ^(eldstad|slutbesked)_.+_[0-9a-f]{8}$ och som ligger direkt i output/. Mappar under output/e2e_*, output/e2e_prod_*, output/spec, output/docs och output/pilotklart rörs inte. Är disken full så att k.sh inte kan skriva: kör raderingen direkt med find och rm, och skriv kommandot och antalet raderade mappar i rapporten i efterhand.
b) Är logs/k.log större än 50 MB: flytta den till logs/k_<datum>.log.gz komprimerad och starta en ny. Hooken ska fortfarande fungera (visa det med en kort körning).
c) Visa df -h och du -sh output efteråt, och antalet raderade mappar.

## G3 — att det inte växer igen
a) Visa var körmapparna skapas (konfiguration för utdatamappen) och vilka tester som skapar körmappar i output/.
b) Under pytest skrivs körmappar till en tillfällig mapp som tas bort efter sviten, inte till output/. Gör det i tests/conftest.py, utan att ändra vad testerna prövar.
c) Nytt skript scripts/gallra_lokalt.py: raderar körmappar i output/ som matchar mönstret i G2 a och är äldre än två dygn, utan flagga bara en lista, med --radera på riktigt. Lägg till i CLAUDE.md under sessionens slut: 'Kör python3 scripts/gallra_lokalt.py --radera.'
d) Visa att en hel svit inte lägger några nya körmappar i output/: antal före och efter.

## G4 — tester skriver aldrig i Neon
a) SELECT ur mejl_utskick: alla rader vars run_id inte matchar ^(eldstad|slutbesked)_[a-z0-9_]+_[0-9a-f]{8}$, och alla rader med run_id 'eldstad_run_42'. Visa run_id, status, tid och antal. Maskerad mottagare får visas, aldrig omaskerad. Visa också hur gränsen per dygn räknas (koden) och om sådana rader räknas med.
b) Gör samma kontroll för produkt och dokument: rader som ser ut att komma från tester (till exempel modellnamn eller varumärken som bara finns i testerna). Visa vad du hittar.
c) tests/conftest.py stoppar varje skrivning till den riktiga databasen under pytest: execute och transaction i startklart/db.py ger fel om testet inte själv har ersatt dem. Kör hela sviten. Varje test som faller av det skriver i Neon: rätta testet så att det ersätter skrivningen, och lista testerna i rapporten.
d) Nytt skript scripts/rensa_testrader.py: utan flagga listar det raderna från a (och från b om några finns) med id, run_id, status och tid. --apply --bekrafta N raderar exakt dessa i en transaktion och avbryter om N är fel. Körs inte i den här sessionen. Visa torrkörningen och exakt N.

## G5 — hela sviten
Var och en med egen utdata: pytest-slutrad med lokal server igång (inget test får falla), python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py. Visa antal körmappar i output/ efter sviten.

## G6 — dokumenten, commits, städning
Följ 'Dokumentregler' i CLAUDE.md. STATUS.md: session 115 överst, och under 'Kända rester' en rad om testraderna i mejl_utskick tills de är borttagna. docs/ref/tester.md: att tester aldrig skriver i Neon och hur det stoppas. Visa head -20 STATUS.md.
Kod + push. Därefter dokumenten med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Visa git show --stat HEAD och git status --short. Sedan python3 scripts/spegla_docs.py, cat output/docs/git_log.txt, df -h och lsof -ti:8000, som ska vara tom. Ingen deploy.
