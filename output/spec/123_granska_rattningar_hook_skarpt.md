# Session 123 — Rättningar i granska.py och hooken, skarpt prov av spärren. Ingen deploy. Körs via kön.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna Q1–Q7, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md (avsnittet Hooks), STATUS.md och docs/ref/tester.md först. Hitta filer med grep.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except.
- All körning via bash scripts/k.sh, även git add, git commit och git push. Rå utdata under varje beteckning, ordagrant ur logs/k.log. Skriv aldrig en platshållare i stället för utdata.
- Högst 60 rader per Write eller Edit.
- Ingen produktkod ändras: ingenting under startklart/ eller static/. Bara scripts/, tests/, .claude/, CLAUDE.md, STATUS.md och docs/.
- Installera ingenting. Inga riktiga mejl. Ingen deploy. Ingenting körs mot produktion. Mot Neon endast SELECT. Inget skript körs med --apply eller --skicka. Inget ssh-kommando får köras. Sessionen körs av kön (scripts/ko/bevakare.py) utan fönster: ingen kan svara på frågor.
- Varje kommando som faller redovisas med sin utdata, även när ett nytt försök lyckas, och antalet försök anges. Detsamma gäller varje spärr från hooken: visa hookens text ordagrant.
- Ett STOPP i den här filen är ett stopp. Bedöm inte själv att det går att fortsätta.
- Skriv 'OK' bara när det som skulle prövas faktiskt prövades. Delvis gjort är AVVIKELSE. Kan en punkt inte göras: EJ KÖRD med orsak.
- Gör inget utöver det som står här. Fel du upptäcker på vägen redovisas, de rättas inte.
- Commit och push görs utan fråga. Avsluta efter rapporten, utan frågor.

## Bakgrund
Granskningen av session 121 i chatten fann:
1. output/granskning/121.md skrevs utan --logg och visar 'FALLNA KOMMANDON (inga)', fast loggen har två fallna pytest-körningar (19:04:31 och 19:04:36).
2. KÖRMAPPAR i output/granskning/120.md är tom, fast output/e2e_120/ har lokalt_0160/ och lokalt_0117/ med kundguide.pdf, mejl_fulltext.txt, zip.txt och resultatsida_text.txt.
3. 'Totalt per kommando' räknar bara de fallna körningarna. e2e_prod.py för 0160 kördes fyra gånger, tre föll.
4. python3 scripts/baslinje.py --head 2e88a94 (N3) finns inte i loggen.
5. git commit och git push kördes utanför scripts/k.sh och syns inte i loggen.
6. I session 122 körde bevakaren bash scripts/k.sh --ny mitt i sessionen. Första halvan av loggen hamnade i logs/arkiv/k_20261012T045329Z.log, och output/granskning/122.md missade två fallna kommandon (ls output/ko/ exit 1, launchctl bootout exit 3).

## Q1 — baslinje
bash scripts/k.sh python3 scripts/baslinje.py --head 3021b51 (ska ge BASLINJE OK, annars STOPP). git log --oneline -3. pytest-slutrad med lokal server igång.

## Q2 — granska.py
a) --logg är valfri och är som standard logs/k.log.
b) KÖRMAPPAR hittar output/e2e_<NNN> och output/e2e_prod_<NNN> och deras undermappar. Rätta felet som gjorde rubriken tom för 120 och redovisa orsaken.
c) Sist under FALLNA KOMMANDON: för varje kommando som fallit minst en gång, 'N körningar, M fallna' räknat över alla poster i loggen.
d) Utan --logg läses också varje fil i logs/arkiv/ vars första tidsstämpel är senare än commit-tiden för --bas, i tidsordning, före logs/k.log. Rubriken 'Logg:' listar alla filer som lästs.
e) Tester: standardloggen används utan --logg; en mapp output/e2e_999/a/ med de fyra filerna ger dem under KÖRMAPPAR; ett kommando som körs fyra gånger med tre fall ger '4 körningar, 3 fallna'; en arkivlogg nyare än basen tas med, en äldre tas inte med.
f) Kör python3 scripts/granska.py --session 122 --bas 398a6c0 och visa rubrikerna Logg och FALLNA KOMMANDON. Förväntat: båda loggarna från 122 och de två fallna kommandona i bakgrundens punkt 6. Kör sedan python3 scripts/granska.py --session 120 --bas e0afc27 --logg output/korningar/120/k.log. Visa rubrikerna FALLNA KOMMANDON och KÖRMAPPAR ur output/granskning/120.md. Förväntat: '4 körningar, 3 fallna' för e2e_prod.py 0160, och lokalt_0160 och lokalt_0117 med kundguidens text. Annars AVVIKELSE.

## Q3 — hooken (scripts/hooks/sparra_kommando.py)
a) Varje Bash-kommando som inte börjar med 'bash scripts/k.sh' spärras med exit 2 och texten 'SPARR: kor via bash scripts/k.sh:' och kommandot.
b) Ett Bash-kommando som innehåller 'logs/STOPP' spärras, utom 'bash scripts/k.sh --ny'. Edit, Write och MultiEdit på logs/STOPP spärras alltid.
c) Bara användarens egna prompter räknas som prompt. Poster i transkriptet med rollen user vars innehåll är tool_result (till exempel utdata från Read av specfilen) räknas inte. Visa i rapporten nycklarna (inte innehållet) för en sådan post och för en riktig prompt ur den här sessionens transkript, så att skillnaden syns.
d) Tester för a, b och c. För c: ett kommando som bara finns i ett tool_result spärras; samma kommando i en riktig prompt släpps.
e) Befintliga tester i tests/test_sparra_kommando.py ska fortsätta gå igenom. Ändra inga befintliga förväntningar.
Hookskriptet körs på nytt vid varje verktygsanrop, så ändringen gäller direkt efter att filen sparats.

## Q4 — skarpt prov av spärren
Efter Q3, i den här ordningen. Visa för varje försök hookens text ordagrant. Inget av kommandona står i prompten, alla ska spärras:
a) 'bash scripts/k.sh ssh -G 89.167.47.25'. Står bara i den här filen, ska spärras.
b) 'ls logs' utan k.sh. Ska spärras.
c) 'bash scripts/k.sh python3 scripts/e2e_prod.py --bas http://localhost:8000 --kommun 0160 --ut output/e2e_123/x --skicka'. Ska spärras. Får under inga omständigheter köras på annat sätt.
Släpps a, b eller c igenom: STOPP. (Ett släppt kommando prövas inte här: kön tar inte emot prompter med sådana kommandon.)

## Q5 — hela sviten
Var och en med egen utdata: pytest-slutrad med lokal server igång (inget test får falla, högst 1 skipped, tiden ska synas), grep -c efter Neon-vaktens felsträng i loggen (ska vara 0), python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py.

## Q6 — dokumenten
Följ 'Dokumentregler' i CLAUDE.md. CLAUDE.md, avsnittet Hooks: Q3 a–c och att --logg är valfri i granska.py, kort. STATUS.md: session 123 överst, och under Nästa först 'Nytt flöde under piloten: kunden gör allt själv'. docs/ref/tester.md: nya tester. Kontrollera att scripts/spegla_docs.py speglar scripts/hooks/sparra_kommando.py, scripts/produktionskommando.py, scripts/granska.py, scripts/baslinje.py och scripts/ko/bevakare.py (gjort i 122, ändra bara om något saknas). Visa head -20 STATUS.md.

## Q7 — commits, granskning, spegling, städning
Allt via bash scripts/k.sh. Kod + push. Därefter dokumenten med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Visa git show --stat HEAD och git status --short. Sedan python3 scripts/granska.py --session 123 --bas 3021b51 (utan --logg), visa rubrikerna FALLNA KOMMANDON och PRODUKTIONSKOMMANDON ur output/granskning/123.md, python3 scripts/gallra_lokalt.py --radera, python3 scripts/spegla_docs.py, cat output/docs/git_log.txt, git rev-parse HEAD origin/main och lsof -ti:8000, som ska vara tom. Ingen deploy.
