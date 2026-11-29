# Session 121 — Arbetssättet, del 1: spärr för produktionskommandon, baslinje som skript, granskning som skript. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna N1–N8, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md och STATUS.md först, avsnittet Hooks i CLAUDE.md och docs/ref/tester.md före N2. Hitta filer med grep.
- Läs https://code.claude.com/docs/en/hooks innan du skriver en hook, och visa i N2 vilka fält PreToolUse får på stdin enligt den sidan. Gissa inte kontraktet.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning, ordagrant ur logs/k.log. Skriv aldrig en platshållare i stället för utdata.
- Högst 60 rader per Write eller Edit.
- Ingen produktkod ändras: ingenting under startklart/ eller static/. Bara scripts/, tests/, .claude/, CLAUDE.md, STATUS.md och docs/.
- Befintligt beteende i scripts/hooks/kontrollera_rapport.py ändras inte. Nya kontroller slås på med en egen markör i prompten, som Loggkrav i dag.
- Installera ingenting. Inga riktiga mejl. Ingen deploy. Ingen ssh. Ingenting körs mot produktion. Mot Neon endast SELECT. Inget skript körs med --apply eller --skicka.
- Varje kommando som faller redovisas med sin utdata, även när ett nytt försök lyckas, och antalet försök anges.
- Ett STOPP i den här filen är ett stopp. Bedöm inte själv att det går att fortsätta.
- Skriv 'OK' bara när det som skulle prövas faktiskt prövades. En punkt som bara delvis är gjord är AVVIKELSE, inte OK. Kan en punkt inte göras: EJ KÖRD med orsak.
- Gör inget utöver det som står här. Fel du upptäcker på vägen redovisas, de rättas inte.
- Commit och push görs utan fråga. Avsluta efter rapporten, utan frågor.

## Bakgrund
Regler som bara står som text har brutits tre sessioner i rad: ett STOPP följdes inte (119), fallna körningar redovisades inte (118, 119, 120), och skärmbilder byggdes på påhittad data med ett skript utanför specifikationen (120). Reglerna flyttas därför från text till teknik. Session 120 deployas inte: flödet byggs om så att kunden gör allt själv under piloten.

## N1 — baslinje
git status, git log --oneline -3 (HEAD ska vara 2e88a94, annars STOPP), pytest-slutrad med lokal server igång. Visa ls -l output/korningar/120/k.log (kopierad före sessionens start enligt prompten).

## N2 — spärr för produktionskommandon (PreToolUse)
Ny hook scripts/hooks/sparra_kommando.py, inkopplad i .claude/settings.json för Bash och för Edit, Write och MultiEdit. Stop-hooken ligger kvar oförändrad.
a) Ett produktionskommando är ett Bash-kommando där programmet är ssh, scp, sftp eller rsync, eller där något argument är exakt --apply eller --skicka. Ett inledande 'bash scripts/k.sh' och '--ny' räknas inte. Samma sak gäller när kommandot ligger i bash -c, sh -c eller efter env.
b) Ett produktionskommando släpps bara igenom när det står ordagrant i en prompt från användaren i sessionens transkript (med eller utan 'bash scripts/k.sh' framför, blanksteg normaliserade). Annars exit 2 med texten 'SPARR: produktionskommando som inte står ordagrant i prompten:' och kommandot. Kan transkriptet inte läsas: spärra.
c) När filen logs/STOPP finns spärras Edit, Write och MultiEdit, git commit, git push, git merge, git rebase och git reset, och alla produktionskommandon även om de står i prompten. Texten i logs/STOPP visas i felmeddelandet.
d) Allt annat släpps igenom. Ett argument som bara innehåller orden, som ett commit-meddelande med '--apply' i, är inget produktionskommando.
e) Tester som matar hooken med JSON på stdin och ett transkript på disk. Ska spärras: 'ssh root@89.167.47.25 ls' utan prompt; 'bash scripts/k.sh python3 scripts/e2e_prod.py --bas http://localhost:8000 --kommun 0160 --ut x --skicka'; 'python3 scripts/dolj_produkt.py --apply --bekrafta 1'; bash -c med ssh i; 'env A=1 ssh x'. Ska släppas: 'bash scripts/k.sh grep -n ssh docs/ref/tester.md'; git commit -m med '--apply' i meddelandet; 'python3 scripts/rensa_testrader.py'; e2e_prod.py utan --skicka; samma ssh-kommando när det står ordagrant i prompten. Med logs/STOPP: Write spärras, git commit spärras, git status släpps.
f) .claude/settings.json får dessutom permissions.deny för 'Bash(ssh *)' och 'Bash(scp *)'. Visa hela filen efter ändringen.
Hooken laddas vid sessionens start och gäller därför först i nästa session. Den prövas skarpt där.

## N3 — baslinje som skript
Nytt scripts/baslinje.py --head <sha> [--deploy-fran <sha>] [--kand-diff <fil> ...].
a) Kontrollerar att arbetskatalogen är ren, att HEAD börjar med <sha> och att origin/main pekar på samma commit. Med --deploy-fran: att git diff --name-only <sha>..HEAD är tom för migrations/, requirements.txt, Dockerfile, .dockerignore, docker-compose.yml och startklart/config.py, utom filer som räknas upp med --kand-diff.
b) Går allt: skriver 'BASLINJE OK' och avslutar med 0. Annars: skriver 'STOPP:' och orsaken, skriver samma text till logs/STOPP och avslutar med 1.
c) scripts/k.sh --ny tar bort logs/STOPP, och sparar den gamla loggen som logs/arkiv/k_<tid>.log i stället för att radera den. De 20 senaste behålls.
d) Tester i ett tillfälligt git-repo: rätt HEAD ger 0; fel HEAD ger 1 och logs/STOPP; ändrad startklart/config.py med --deploy-fran ger 1; samma med --kand-diff startklart/config.py ger 0.
Visa python3 scripts/baslinje.py --head 2e88a94 (ska ge BASLINJE OK före den här sessionens commits).

## N4 — granskning som skript
Nytt scripts/granska.py --session <NNN> --bas <sha> [--logg <fil>] som skriver output/granskning/<NNN>.md med de här rubrikerna, i den här ordningen:
- GIT: HEAD, commits sedan <sha>, git diff --stat <sha>..HEAD.
- NYA OCH BORTTAGNA FILER: git diff --name-status <sha>..HEAD, bara rader med A eller D.
- FALLNA KOMMANDON: varje post i loggen med exit skild från 0: tid, kommandot (högst 300 tecken) och postens sista icke-tomma rad. Sist: hur många gånger varje kommando som fallit har körts totalt.
- PRODUKTIONSKOMMANDON: varje post i loggen som är ett produktionskommando enligt N2 a, eller som innehåller https://startklart.ai, i sin helhet.
- PYTEST: varje slutrad med passed eller failed i loggen, med tid.
- TESTER SOM ERSÄTTER NÅGOT: för varje ny eller ändrad fil under tests/ och scripts/: antal träffar på 'page.route', '.fulfill(', 'MagicMock', 'patch(' och 'monkeypatch'.
- KÖRMAPPAR: för varje mapp under output/ som börjar med e2e_<NNN> eller e2e_prod_<NNN>, och varje undermapp: fillistan med storlekar, hela texten ur kundguide.pdf (pypdf, alla rader) med antal sidor, hela mejl_fulltext.txt, zip.txt och resultatsida_text.txt.
Funktionen som avgör vad som är ett produktionskommando delas med hooken i N2: en källa.
Stop-hooken: när prompten har raden 'Granskningskrav: ja' krävs att output/granskning/<NNN>.md finns och är nyare än loggens första rad. Annars exit 2 med en tydlig text. Tester för det.

## N5 — prov på verkliga data
python3 scripts/granska.py --session 120 --bas e0afc27 --logg output/korningar/120/k.log. Visa rubrikerna FALLNA KOMMANDON, NYA OCH BORTTAGNA FILER och TESTER SOM ERSÄTTER NÅGOT ur output/granskning/120.md.
Förväntat, känt från granskningen i chatten: minst tre fallna körningar av scripts/e2e_prod.py för 0160, och scripts/skarmbilder_m5.py bland de nya filerna. Stämmer det inte: AVVIKELSE, och visa vad skriptet hittade.

## N6 — hela sviten
Var och en med egen utdata: pytest-slutrad med lokal server igång (inget test får falla, högst 1 skipped, och tiden ska synas), grep efter Neon-vaktens felsträng i loggen för körningen (ska vara 0), python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py.

## N7 — dokumenten
Följ 'Dokumentregler' i CLAUDE.md. CLAUDE.md, avsnittet Hooks: spärren, logs/STOPP, baslinje.py, granska.py och markören Granskningskrav, kort. STATUS.md: session 121 överst. Under Nästa tas 'Deploy av session 120' bort och ersätts med 'Session 120 deployas inte: flödet byggs om så att kunden gör allt själv under piloten.' docs/ref/tester.md: de nya testfilerna. Visa head -20 STATUS.md.

## N8 — commits, granskning, spegling, städning
Kod + push. Därefter dokumenten med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Visa git show --stat HEAD och git status --short. Sedan python3 scripts/granska.py --session 121 --bas 2e88a94, visa rubriken FALLNA KOMMANDON ur output/granskning/121.md, python3 scripts/gallra_lokalt.py --radera, python3 scripts/spegla_docs.py, cat output/docs/git_log.txt och lsof -ti:8000, som ska vara tom. Ingen deploy.
