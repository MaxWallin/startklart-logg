# Session 125 — Skydd mot stora loggar, server.sh, kön stoppar skenande körningar, pilotfallet befintlig skorsten. Körs via kön. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna S1–S8, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md (avsnitten Hooks och Kön), STATUS.md och docs/ref/tester.md först. Hitta filer med grep.
- Sessionen körs av kön utan fönster. Ingen svarar på frågor.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning, ordagrant ur logs/k.log. Aldrig platshållare i stället för utdata.
- Högst 60 rader per Write eller Edit.
- Ingen produktkod ändras: ingenting under startklart/ eller static/. Bara scripts/, tests/, .claude/, CLAUDE.md, STATUS.md och docs/.
- Installera ingenting. Inga riktiga mejl. Ingen deploy. Ingenting mot produktion. Mot Neon endast SELECT. Inget skript med --apply eller --skicka.
- Tester som bevisar något får inte bygga på påhittad data eller mockade svar.
- Varje fallet kommando redovisas i rapporten med tid, kommando och utdata. Stop-hooken kontrollerar det (Fallkrav).
- Ett STOPP är ett stopp. OK bara när det prövades. Delvis gjort är AVVIKELSE. EJ KÖRD med orsak. Orsaker visas med utdata, de antas inte.
- Gör inget utöver det som står här. Fel du hittar redovisas, de rättas inte.
- Commit och push utan fråga. Avsluta efter rapporten.

## Bakgrund
Session 124 startade den lokala servern via k.sh i bakgrunden. Allt servern skrev hamnade i logs/k.log, som växte till 17 GB och fyllde disken. granska.py dödades av macOS (Killed: 9) när den läste filen, och sessionen blev aldrig klar. Claude i chatten tömde logs/k.log efter omstarten, så loggen för 124 finns inte. Commits 62ded46 och 1e976ef är pushade. Kommandona finns i output/korningar/124/claude.jsonl.
I output/e2e_124 valde e2e_prod.py en ny rökkanal, så Täby fick 'Fasadritning saknas'. Piloten börjar med befintlig skorsten, och det fallet är inte kört.
Neon-vaktens felsträng är 'ANVAND INTE PRODUKTIONS-DB UNDER TESTER' (124 sökte efter fel sträng).

## S1 — baslinje
bash scripts/k.sh python3 scripts/baslinje.py --head 1e976ef (BASLINJE OK, annars STOPP). git log --oneline -3. ls -l logs/ output/ko/. df -h / (visa ledigt utrymme).

## S2 — scripts/server.sh
a) bash scripts/server.sh start [VAR=värde ...]: stoppar det som lyssnar på port 8000, sätter PROJ_DATA på samma sätt som k.sh, startar uvicorn startklart.server:app på port 8000 med nohup och de givna miljövariablerna, skriver PID till logs/server.pid och utdata till logs/server.log (tömd vid varje start). Väntar högst 30 s på 200 från /health, skriver 'SERVER OK' eller 'SERVER FEL' med de sista 20 raderna ur logs/server.log, och avslutar.
b) bash scripts/server.sh stop: stoppar processen i logs/server.pid och allt på port 8000. bash scripts/server.sh status: 'igang <pid>' eller 'stoppad'.
c) logs/server.log hamnar aldrig i k.log. server.sh körs via k.sh (bash scripts/k.sh bash scripts/server.sh start ...). Den returnerar inom 35 s.
d) Tester i tests/: start ger SERVER OK och /health 200, stop frigör porten, status stämmer. Servern startas på riktigt.

## S3 — spärrar mot stora loggar
a) k.sh: en enskild post i logs/k.log får högst 1 MB. Blir utdata större: de första 400 kB, raden '# avkortad: <N> bytes', de sista 400 kB. Kommandots exit-kod och utdata i terminalen påverkas inte.
b) k.sh: är logs/k.log större än 200 MB vägrar k.sh köra, skriver 'STOPP: logs/k.log ar <N> MB' till logs/STOPP och avslutar med 1. Undantag: --ny.
c) k.sh vägrar köra ett kommando som innehåller 'uvicorn' och skriver 'SPARR: starta servern med bash scripts/server.sh start'.
d) Hooken (sparra_kommando.py): ett Bash-anrop med run_in_background satt spärras med 'SPARR: bakgrundskorning ar inte tillaten'. Visa ur https://code.claude.com/docs/en/hooks var fältet står i tool_input.
e) granska.py läser loggen rad för rad (aldrig hela filen i minnet). Är en logg större än 50 MB: skriver 'STOPP: <fil> ar <N> MB, grans 50 MB' till logs/STOPP och avslutar med 1.
f) Tester för a–e. För a: ett kommando som skriver 3 MB ger en post under 1 MB med raden '# avkortad'. För e: en fil på 60 MB ger exit 1 (skapa den i tmp_path, ta bort den efteråt).

## S4 — kön stoppar skenande och döda körningar
I scripts/ko/bevakare.py:
a) PAGAR innehåller PID för claude-processen. LAS innehåller bevakarens PID.
b) Varje anrop, även när LAS finns: finns en körning med PAGAR men utan KLAR, och processen i PAGAR lever inte, skrivs AVBRUTEN med 'processen finns inte (omstart?)', LAS tas bort och servern stoppas (server.sh stop).
c) Varje anrop medan en körning pågår: är logs/k.log eller output/korningar/<NNN>/claude.jsonl större än 200 MB stoppas claude-processen och dess barnprocesser, AVBRUTEN skrivs med orsak och storlek, servern stoppas och LAS tas bort.
d) Efter varje körning (KLAR eller AVBRUTEN): bash scripts/server.sh stop.
e) En mapp med AVBRUTEN väljs inte igen.
f) Tester med falsk claude som i 122: död PID ger AVBRUTEN; stor logg (skapad i tmp_path) ger AVBRUTEN och stoppad process; AVBRUTEN väljs inte.
g) Visa output/ko/124/ efter första skarpa anropet av bevakaren efter att koden sparats (bash scripts/k.sh python3 scripts/ko/bevakare.py --bara-kontroll om flaggan behövs för att inte starta ett nytt jobb; lägg till den om den saknas). Förväntat: AVBRUTEN i 124.

## S5 — avslut av 124
python3 scripts/granska.py --session 124 --bas beec70d. Visa rubrikerna GIT, NYA OCH BORTTAGNA FILER och KÖRMAPPAR (bara fillistorna). Att FALLNA KOMMANDON är tom för 124 beror på att loggen tömdes. Skriv det, inte OK.

## S6 — pilotfallet befintlig skorsten
a) scripts/e2e_prod.py får --rokkanal befintlig|invandig|utanpaliggande. Utan flaggan: samma val som i dag. Redovisa vad som väljs i dag (fil och rad).
b) falt_steg2.txt läses efter att modellen valts, så att fält som döljs när registret har värdet syns som dolda.
c) Starta servern med bash scripts/k.sh bash scripts/server.sh start KUNDFLODE=1 MEJL_AKTIV=0. Kör e2e_prod.py --bas http://localhost:8000 --kommun <kod> --rokkanal befintlig --ut output/e2e_125/<kod> för 0160, 0188, 0115, 0117 och 0162. Visa för varje kommun falt_steg2.txt, Observera-delen av resultatsida_text.txt och zip.txt.
Förväntat enligt beslutet: 0160, 0188 och 0115 kräver ingen fasadritning. 0117 och 0162 kräver den. Stämmer något inte: AVVIKELSE med utdata, ingen rättning.
d) Danderyd: i output/e2e_124/0162 visar sidan Situationsplan men zip-filen saknar den (samma i output/e2e_prod_111/0162_skarp). Visa var urvalet till zip görs för 0162 (fil och rad) och vad startklart/data/byggr/0162.json och startklart/rules/kommunkrav.py säger om situationsplan. Bara redovisning, ingen ändring.
e) bash scripts/k.sh bash scripts/server.sh stop.

## S7 — hela sviten och dokumenten
Servern startad med server.sh. pytest-slutrad (inget fel, högst 1 skipped, tiden syns), bash scripts/k.sh grep -c 'ANVAND INTE PRODUKTIONS-DB UNDER TESTER' logs/k.log (0), python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py. Servern stoppas med server.sh. ls -l logs/ (k.log under 5 MB).
Dokumenten enligt 'Dokumentregler' i CLAUDE.md: CLAUDE.md (server.sh, loggspärrarna, run_in_background, AVBRUTEN i kön, kort), STATUS.md (session 125 överst; under Kända rester: Danderyds situationsplan enligt S6 d), docs/ref/tester.md. Visa head -20 STATUS.md.

## S8 — commits, granskning, spegling, städning
Kod + push. Dokumenten med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. git show --stat HEAD och git status --short. python3 scripts/granska.py --session 125 --bas 1e976ef och visa FALLNA KOMMANDON ur output/granskning/125.md. Skriv därefter rapporten. python3 scripts/gallra_lokalt.py --radera, python3 scripts/spegla_docs.py, git rev-parse HEAD origin/main, bash scripts/server.sh status (stoppad). Ingen deploy.
