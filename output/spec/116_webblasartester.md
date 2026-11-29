# Session 116 — Webbläsartesterna gröna igen. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna H1–H4, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md och STATUS.md först, docs/ref/tester.md före H2. Hitta filer med grep.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning, ordagrant ur logs/k.log. Skriv aldrig en platshållare i stället för utdata.
- Högst 60 rader per Write eller Edit.
- Inga riktiga mejl. Ingen deploy. Ingen ssh. Ingenting körs mot produktion. Mot Neon endast SELECT. Inget skript körs med --apply.
- Ändra inte vad något test prövar. Rör inte Neon-vakten i tests/conftest.py.
- Skriv orsaken bara när utdata visar den. Annars: 'orsaken är inte fastställd'. Skriv 'OK' bara när det som skulle prövas faktiskt prövades.
- Kan en punkt inte göras: skriv EJ KÖRD med orsak. Hitta inte på utdata och byt inte ut punkten mot något annat.
- Gör inget utöver det som står här. Fel du upptäcker på vägen redovisas, de rättas inte.
- Commit och push görs utan fråga. Avsluta efter rapporten, utan frågor.

## Bakgrund (granskning efter session 115)
Godkänt: 3390 körmappar raderade (output/ från 2,1 GB till 124 MB), körmappar under pytest går till en tillfällig mapp, gallra_lokalt.py, Neon-vakten i tests/conftest.py, de tre testraderna borttagna ur mejl_utskick.
Kvar: hela sviten gav 20 failed och 32 errors och tog 64 minuter (session 114: grön på 4–5 minuter). Alla fel kommer från pw.chromium.launch(channel='chrome', ...) med 'Failed parsing extensions' eller TimeoutError. Max har startat om datorn före den här sessionen. Så länge de testerna inte körs är det inte visat att de inte skriver i Neon.
Disken hade 33 GB ledigt när session 115 började, så det är inte fastställt vad som fyllde den i session 114.

## H1 — baslinje
bash scripts/k.sh --ny git status, git log --oneline -3 (HEAD ska vara b51d193, annars STOPP), df -h för repots volym, versionen av Google Chrome och av playwright.

## H2 — webbläsartesterna
a) Kör ett av de test som föll, ensamt. Visa slutraden och felutskriften om det faller.
b) Faller det fortfarande: ta reda på varför. Visa hur testerna startar webbläsaren (grep på chromium.launch) och om det finns en gemensam fixture. Pröva att starta Chrome på samma sätt i ett litet skript, och visa felet. Skriv orsaken bara om utdata visar den.
c) Rätta så att testerna kan starta en webbläsare igen. Tillåtet: en gemensam startfunktion i tests/conftest.py som använder Playwrights egen Chromium när channel='chrome' inte går att starta, och som skriver i loggen vilken webbläsare som användes. Inte tillåtet: hoppa över tester eller markera dem som förväntade fel.
d) Kör de tester som föll i session 115 igen. Visa slutraden.

## H3 — hela sviten
Var och en med egen utdata: pytest-slutrad med lokal server igång (inget test får falla, och tiden ska synas), grep efter Neon-vaktens felsträng i loggen för körningen (ska vara 0), python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py, df -h och antal körmappar i output/.

## H4 — dokumenten, commits, städning
Följ 'Dokumentregler' i CLAUDE.md. STATUS.md: session 116 överst, med vad H2 visade. docs/ref/tester.md: hur testerna startar webbläsaren. Visa head -20 STATUS.md.
Kod + push. Därefter dokumenten med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Visa git show --stat HEAD och git status --short. Sedan python3 scripts/gallra_lokalt.py --radera, python3 scripts/spegla_docs.py, cat output/docs/git_log.txt och lsof -ti:8000, som ska vara tom. Ingen deploy.
