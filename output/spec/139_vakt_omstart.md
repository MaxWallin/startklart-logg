# Session 139 — Vakt för kön: stoppar hängda körningar och kan startas om via fil. Körs via kön. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna AF1–AF6, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md (avsnitten Kön och Hooks), STATUS.md och docs/ref/tester.md först. Läs scripts/ko/bevakare.py och ~/Library/LaunchAgents/ai.startklart.ko.plist. Hitta filer med grep.
- Sessionen körs av kön utan fönster. Ingen svarar på frågor.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except.
- All körning via bash scripts/k.sh, även git och launchctl. Rå utdata under varje beteckning, ordagrant ur logs/k.log.
- Högst 60 rader per Write eller Edit. Ingen produktkod (startklart/, static/).
- Inget befintligt test får ändras, tas bort eller skippas. Inga egna nya tester får skippas.
- Installera ingenting via pip/brew. Inga riktiga mejl. Ingen deploy. Ingenting mot produktion. Mot Neon endast SELECT.
- Vakten får aldrig döda något annat än den claude-process vars PID står i en PAGAR-fil under output/ko/ (och dess processgrupp), och aldrig om PID:ens kommandorad saknar 'claude'. Interaktiva Claude-fönster rörs aldrig.
- Vakten får inte stoppa den körning den själv körs i: i den här sessionen testas vakten bara med påhittade PAGAR-filer i tmp_path och en ofarlig sleep-process, och den skarpa LaunchAgenten laddas först i AF4.
- Varje fallet kommando redovisas med tid, kommando och utdata (Fallkrav). Delvis gjort är AVVIKELSE. Status OK bara när resultatfilen visar det; skrivs exakt 'Status: OK'.
- Ett STOPP är ett stopp. Gör inget utöver det som står här. Commit och push utan fråga. Avsluta efter rapporten.

## Bakgrund
2026-10-13 tappade Macen anslutningen mitt i session 136. claude-processen hängde sig, bevakaren väntade på den i sex timmar och launchd startade ingen ny bevakare eftersom den gamla fortfarande körde. Max var inte hemma och Claude i chatten kan bara läsa och skriva filer under output/ och logs/, inte köra kommandon. Kön ska därför klara sig själv, och Claude i chatten ska kunna starta om den genom att skriva en fil.

## AF1 — baslinje
Läs head_efter ur output/ko/138/KLAR (finns den inte: STOPP). bash scripts/k.sh python3 scripts/baslinje.py --head <den> (BASLINJE OK, annars STOPP). git log --oneline -3.

## AF2 — vakten
Nytt scripts/ko/vakt.py, körs var minut av en egen LaunchAgent, oberoende av bevakaren. Varje körning skriver en rad i output/ko/vakt.log.
a) Hängd körning: för varje output/ko/<NNN>/PAGAR utan KLAR/AVBRUTEN: om ingen fil output/korningar/<NNN>/claude*.jsonl har ändrats på 20 minuter och PID:en lever och kommandoraden innehåller 'claude': skicka SIGTERM till processgruppen, vänta 10 s, SIGKILL om den lever, skriv raden 'HANGD <NNN> pid=<pid> stoppad' i vakt.log. Bevakaren tar sedan över (den skriver AVBRUTEN enligt sin befintliga kontroll eller fortsätter med --resume).
b) Fjärromstart: finns output/ko/OMSTART: stoppa claude-processen i aktuell PAGAR enligt a) oavsett tid, kör launchctl kickstart -k gui/<uid>/ai.startklart.ko, skriv 'OMSTART utford' i vakt.log och byt namn på filen till output/ko/OMSTART_<tid>.klar.
c) Bevakaren hängd: om output/ko/bevakare.log inte har fått någon rad på 15 minuter och ingen PAGAR-körning är aktiv enligt a): kör launchctl kickstart -k för bevakaren och skriv 'BEVAKARE omstartad'.
d) --torrkorning skriver vad vakten skulle göra utan att göra det.

## AF3 — tester
tests/test_ko_vakt.py med tmp_path som ko-katalog, en sleep-process som 'claude'-process (kommandorad med ordet claude via exec -a eller ett skript med namnet claude i tmp_path), och launchctl utbytt mot en funktion som bara loggar: hängd efter 20 min stoppas, aktiv under 20 min rörs inte, PID utan 'claude' rörs aldrig, OMSTART byter namn och anropar kickstart, bevakare.log tyst i 15 min ger kickstart, --torrkorning gör ingenting.

## AF4 — LaunchAgent
~/Library/LaunchAgents/ai.startklart.vakt.plist (StartInterval 60, samma python och arbetskatalog som ai.startklart.ko, utdata till output/ko/vakt_launchd.log). Ladda med launchctl bootstrap gui/$(id -u). Visa launchctl print gui/$(id -u)/ai.startklart.vakt (rader med state och last exit code) och de två första raderna i output/ko/vakt.log efter två minuter. Visa att vakten inte rör den här sessionens egen PAGAR (dess claude.jsonl ändras hela tiden).

## AF5 — keep-awake
LaunchAgent ai.startklart.vaken som kör caffeinate -s (håller Macen vaken på nätadapter, inte på batteri), laddad på samma sätt. Visa launchctl print. Detta stod först i nattens backlog och har inte körts.

## AF6 — svit, dokument, commits, granskning
Hela sviten (servern i standardmiljö, inget fel, högst 1 skipped, tiden syns). CLAUDE.md under Kön: vakten, OMSTART-filen, keep-awake, hur båda stoppas (launchctl bootout). STATUS.md (session 139 överst), docs/ref/tester.md. Kod + push, sedan 'docs: uppdatera CLAUDE.md och STATUS.md' + push. git status --short. python3 scripts/spegla_docs.py. git rev-parse HEAD origin/main. Sist av alla kommandon: python3 scripts/granska.py --session 139 --bas <HEAD från AF1>, visa FALLNA KOMMANDON och SKIPPADE. Skriv därefter rapporten, med ett avsnitt Förslag. Ingen deploy.
