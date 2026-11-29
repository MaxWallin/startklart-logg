# Session 122 — Kö utan inklistrande: output/ko/ och en bevakare på Macen. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna P1–P7, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md (avsnittet Hooks), STATUS.md och docs/ref/tester.md först. Läs https://code.claude.com/docs/en/headless och https://code.claude.com/docs/en/cli-reference innan du skriver bevakaren, och visa i P2 vilka flaggor du använder och var de står. Gissa inte.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning, ordagrant ur logs/k.log. Aldrig platshållare i stället för utdata.
- Högst 60 rader per Write eller Edit.
- Ingen produktkod ändras: ingenting under startklart/ eller static/. Bara scripts/, tests/, .claude/, CLAUDE.md, STATUS.md, docs/ och filen i ~/Library/LaunchAgents/ som P4 anger.
- Installera inga paket. Inga riktiga mejl. Ingen deploy. Ingen ssh. Ingenting mot produktion. Inget --apply eller --skicka.
- Varje kommando som faller redovisas med utdata och antal försök.
- Ett STOPP är ett stopp. OK bara när det prövades. Delvis gjort är AVVIKELSE. EJ KÖRD med orsak.
- Gör inget utöver det som står här. Fel du hittar redovisas, de rättas inte.
- Commit och push utan fråga. Avsluta efter rapporten, utan frågor.

## Bakgrund
Max ska inte klistra in prompter. Claude i chatten skriver output/ko/<NNN>/prompt.md och, när Max skriver 'kör', filen output/ko/<NNN>/KOR. En bevakare på Macen startar då Claude Code utan fönster. Kön får aldrig deploya, köra ssh eller skicka mejl.

## P1 — baslinje
bash scripts/k.sh python3 scripts/baslinje.py --head 398a6c0 (ska ge BASLINJE OK, annars STOPP). git log --oneline -3. claude --version. which claude.

## P2 — scripts/ko/bevakare.py
Körs en gång per anrop (launchd startar den varje minut) och gör:
a) Avslutar direkt om output/ko/LAS finns och är yngre än 4 timmar. Annars skapas LAS, och tas bort när körningen är klar, även vid fel.
b) Väljer den lägsta mappen output/ko/<NNN>/ som har KOR men varken PAGAR, KLAR eller AVVISAD. Finns ingen: avsluta.
c) Avvisar (skriver AVVISAD med orsak, kör inget) om prompt.md saknas, inte börjar med 'Session <NNN>', eller innehåller något av: 'ssh ', 'scp ', 'rsync ', '--skicka', '--apply', 'https://startklart.ai', '89.167.47.25', 'docker compose'.
d) Annars: skriver PAGAR med starttid, kör bash scripts/k.sh --ny, och startar i ~/startklart: claude -p med innehållet i prompt.md, --dangerously-skip-permissions och --output-format stream-json (med de flaggor dokumentationen kräver). Utdata till output/korningar/<NNN>/claude.jsonl.
e) Faller körningen med API-fel eller avbrott: återuppta samma konversation (session-id ur claude.jsonl, --resume) med texten i output/ko/<NNN>/fortsatt.md, högst tre gånger. Varje försök får egen fil claude_<n>.jsonl.
f) Efteråt: kopierar logs/k.log till output/korningar/<NNN>/k.log, kör python3 scripts/granska.py --session <NNN> --bas <HEAD vid start>, och skriver KLAR med sluttid, exit-kod, antal försök och HEAD efter.
g) Ett eget logglager: output/ko/bevakare.log, en rad per anrop (tid, vad som valdes, utfall).
h) Hemligheter och miljövariabler skrivs aldrig till någon fil.

## P3 — tester
tests/test_ko_bevakare.py med claude ersatt av ett falskt skript i PATH (det är tillåtet här och ska stå i rapporten): KOR utan prompt ger AVVISAD; prompt med 'ssh ' ger AVVISAD; varje förbjudet ord i P2 c ger AVVISAD; LAS yngre än 4 h gör att inget körs; LAS äldre tas över; giltig prompt ger PAGAR, sedan KLAR och k.log i körmappen; API-fel två gånger och sedan lyckat ger tre försök; fyra fel ger KLAR med exit skild från 0 och fyra försök totalt; lägsta NNN väljs först.

## P4 — launchd
~/Library/LaunchAgents/ai.startklart.ko.plist: kör python3 med full sökväg på scripts/ko/bevakare.py, StartInterval 60, WorkingDirectory ~/startklart, PATH som innehåller katalogen för claude från P1, StandardOutPath och StandardErrorPath till output/ko/launchd.log. Ladda med launchctl bootstrap gui/$(id -u). Visa plist-filen och launchctl print gui/$(id -u)/ai.startklart.ko | head -30.

## P5 — skarpt prov med ofarlig körning
Skapa output/ko/900/prompt.md med exakt två rader: 'Session 900 — prov av kön.' och 'Svara med ordet KLART. Använd inga verktyg.' Skapa sedan output/ko/900/KOR. Vänta högst 5 minuter (bash scripts/k.sh sleep 60 i taget, visa ls -l output/ko/900/ efter varje). Förväntat: PAGAR, sedan KLAR, och KLART i claude.jsonl. Visa KLAR, sista raden i claude.jsonl och output/ko/bevakare.log. Kräver inloggningen något i bakgrunden, eller startar ingenting: AVVIKELSE med utdata ur output/ko/launchd.log.
Skapa sedan output/ko/901/prompt.md med 'Session 901 — prov av spärr.' och 'Kör ssh -V.' och KOR. Förväntat: AVVISAD utan att claude startas. Visa filen.
Ta därefter bort 900 och 901 ur output/ko/ och output/korningar/.

## P6 — dokumenten
Följ 'Dokumentregler' i CLAUDE.md. CLAUDE.md: nytt avsnitt Kön, kort (filerna i output/ko/<NNN>/, förbjudna ord, LAS, launchd, hur kön stoppas: launchctl bootout gui/$(id -u)/ai.startklart.ko). STATUS.md: session 122 överst. docs/ref/tester.md: nya tester. scripts/spegla_docs.py speglar också scripts/ko/bevakare.py, scripts/hooks/sparra_kommando.py, scripts/produktionskommando.py, scripts/granska.py, scripts/baslinje.py och output/ko/bevakare.log. Visa head -20 STATUS.md.

## P7 — commits, granskning, spegling, städning
Kod + push. Därefter dokumenten med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Visa git show --stat HEAD och git status --short. Sedan python3 scripts/granska.py --session 122 --bas 398a6c0 --logg logs/k.log, visa FALLNA KOMMANDON ur output/granskning/122.md, python3 scripts/gallra_lokalt.py --radera, python3 scripts/spegla_docs.py, cat output/docs/git_log.txt, git rev-parse HEAD origin/main och lsof -ti:8000 (ska vara tom). Kön ska vara laddad när sessionen slutar. Ingen deploy.
