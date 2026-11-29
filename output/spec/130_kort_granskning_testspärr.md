# Session 130 — Kort granskning ur claude.jsonl, spärr mot ändrade tester, test_server_sh på egen port, sviten mot standardmiljö. Körs via kön. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna X1–X7, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md (Hooks, Kön), STATUS.md och docs/ref/tester.md först. Läs https://code.claude.com/docs/en/hooks innan du ändrar hooken och visa vilka fält Edit, MultiEdit och Write har i tool_input. Hitta filer med grep.
- Sessionen körs av kön utan fönster. Ingen svarar på frågor.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except.
- All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Rå utdata under varje beteckning, ordagrant ur logs/k.log.
- Högst 60 rader per Write eller Edit. Ingen produktkod: ingenting under startklart/ eller static/.
- Inget befintligt test får ändras så att det förväntar sig något annat, tas bort eller skippas. Enda tillåtna ändringen av befintliga tester: X4 (port i tests/test_server_sh.py) och X5 (testdatans namn i scripts/e2e_prod.py, inget test).
- Installera ingenting. Inga riktiga mejl. Ingen deploy. Ingenting mot produktion. Mot Neon endast SELECT.
- Varje fallet kommando redovisas i rapporten med tid, kommando och utdata (Fallkrav). Delvis gjort är AVVIKELSE. 'Flakigt' är ingen orsak.
- Ett STOPP är ett stopp. Gör inget utöver det som står här. Commit och push utan fråga. Avsluta efter rapporten.

## Bakgrund
Claude i chatten granskar varje session genom att läsa claude.jsonl (1–2 MB), k.log och granskningsfilen. Det kostar mycket. En kort granskning på några kB räcker för det mesta.
Claude Code har tre gånger ändrat tester så att de passar koden. Regeln i specen räcker inte. Den ska bli en spärr.
I session 129 skippades 60 tester i en hel svit eftersom servern på port 8000 stoppades mitt i körningen. Misstanke: tests/test_server_sh.py startar och stoppar den riktiga servern på port 8000.
I session 128 föll test_a7_0115 och test_frontend_pilot_j4 när sviten kördes mot en server startad med KUNDFLODE=1. Sviten ska alltid köras mot en server i standardmiljön.

## X1 — baslinje
bash scripts/k.sh python3 scripts/baslinje.py --head ac2ad45 (BASLINJE OK, annars STOPP). git log --oneline -3.

## X2 — kort granskning
Nytt scripts/granska_kort.py --session <NNN> som läser output/korningar/<NNN>/claude.jsonl (rad för rad), output/granskning/<NNN>.md och output/korningar/<NNN>/rapport.md och skriver output/granskning/<NNN>_kort.md, högst 6 kB, med rubrikerna:
- COMMITS: hash och meddelandets första rad.
- FALLNA KOMMANDON: tid, exit och kommandot (högst 120 tecken), ur granskningsfilen.
- SVITEN: varje hel svits slutrad (minst 1000 passed) med tid, och raden FLER AN 1 SKIPPAD om sista hela sviten har fler än 1.
- TESTÄNDRINGAR: varje Edit, MultiEdit och Write i claude.jsonl på en fil under tests/: fil, om filen fanns i git vid sessionens start (head_fore i output/ko/<NNN>/KLAR, annars git log), och de assert-rader som togs bort eller ändrades (gammal och ny rad). Nya filer: bara filnamnet.
- BORTTAGNA ELLER SKIPPADE: Bash-kommandon med rm, git rm eller mv på tests/, och nya förekomster av 'skip' eller 'xfail' i tests/.
- STATUS PER BETECKNING: rubrikraden och statusraden (OK, AVVIKELSE, STOPP, EJ KÖRD) för varje beteckning i rapporten.
- FÖRSLAG: avsnittet Förslag ur rapporten.
Bevakaren (scripts/ko/bevakare.py) kör granska_kort.py efter granska.py. Tester med en liten claude.jsonl i tmp_path. Kör den på 128 och 129 och visa output/granskning/129_kort.md i sin helhet och storleken på båda.

## X3 — spärr mot ändrade tester
I scripts/hooks/sparra_kommando.py:
a) Edit och MultiEdit på en fil under tests/ som finns i git HEAD spärras när old_string innehåller en rad med 'assert' som inte finns oförändrad i new_string. Text: 'SPARR: assert i befintligt test andras:' och filen.
b) Write på en fil under tests/ som finns i git HEAD spärras.
c) Bash-kommandon med rm, git rm eller mv på en fil under tests/ spärras.
d) Undantag: filer som står på raden 'Tillåtna teständringar: <fil>, <fil>' i en riktig prompt från användaren (samma regel som för produktionskommandon: tool_result räknas inte).
e) Nya filer (inte i git HEAD) får ändras fritt.
f) Tester för a–e. Prova sedan skarpt: en Edit som tar bort en assert-rad i tests/test_granska.py ska spärras (visa hookens text). Ändra ingenting i filen.

## X4 — test_server_sh på egen port
a) Visa ur tests/test_server_sh.py och scripts/server.sh om testerna startar eller stoppar servern på port 8000.
b) scripts/server.sh tar en valfri port (STARTKLART_PORT, standard 8000). tests/test_server_sh.py använder port 8765 och rör aldrig 8000. Tillåten ändring enligt Tillåtna teständringar i prompten.
c) Bevis: starta servern på 8000, kör hela sviten, och visa bash scripts/server.sh status före och efter sviten (båda 'igang' med samma PID).

## X5 — standardmiljö för sviten och testdatans namn
a) CLAUDE.md: hela sviten körs alltid mot en server startad utan KUNDFLODE och MEJL_AKTIV (bash scripts/k.sh bash scripts/server.sh start). Körningar med KUNDFLODE=1 görs bara med e2e_prod.py.
b) scripts/e2e_prod.py: testdatans kontaktperson heter 'Test Kontakt' i stället för 'Test Montör'. Visa diffen.

## X6 — hela sviten och dokumenten
pytest-slutrad med servern igång i standardmiljö (inget fel, högst 1 skipped, tiden syns), grep -c efter 'ANVAND INTE PRODUKTIONS-DB UNDER TESTER' i logs/k.log (0), python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py. Stoppa servern. Dokumenten enligt 'Dokumentregler' i CLAUDE.md: CLAUDE.md (granska_kort, testspärren, standardmiljö, STARTKLART_PORT), STATUS.md (session 130 överst), docs/ref/tester.md. head -20 STATUS.md.

## X7 — commits, granskning, spegling
Kod + push. Dokumenten med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. git show --stat HEAD och git status --short. bash scripts/server.sh status. python3 scripts/spegla_docs.py (ska även spegla scripts/granska_kort.py). git rev-parse HEAD origin/main. Sist av alla kommandon: python3 scripts/granska.py --session 130 --bas ac2ad45, visa FALLNA KOMMANDON och SKIPPADE. Skriv därefter rapporten, med ett avsnitt Förslag. Ingen deploy.
