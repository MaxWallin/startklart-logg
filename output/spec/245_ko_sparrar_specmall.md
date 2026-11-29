# Session 245 — Nattens prio 1 dagtid på gren: kön (AVBRUTEN, AVBRUTEN_KVOT), spärr av Monitor/ScheduleWakeup, specmallen. Gren, ingen deploy.

Max 2026-10-22: nattens prio 1 körs dagtid på gren och slås ihop (Godkänns). Max 2026-10-21: inga credits — vid kvotslut väntar arbetet till nästa dag. Arbetet sker på grenen natt/2026-10-22 (git switch -c natt/2026-10-22 från main i OT, push av grenen, ALDRIG main). Ihopslagningen görs i en egen kort session efter Claudes granskning. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande), mot Neon bara SELECT. Inget befintligt test ändras, tas bort eller skippas. Ingen produktkod (startklart/, static/, data/) ändras. Bevakaren och vakten startas INTE om i sessionen (ändringen gäller först efter ihopslagning och omstart som Claude gör).

Läs om den här filen efter varje kontextsammanfattning. Rapportera under OT, OU, OV, OW, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md, scripts/ko/bevakare.py, vakten, hooken och docs/ref/ko.md (om den finns) först. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Använd aldrig ScheduleWakeup eller Monitor; avsluta ALDRIG turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Rör inte launchd-plistarna. Commit aldrig en annan sessions ändringar; smutsig arbetskatalog eller opushade commits som inte är sessionens egna: STOPP. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push av grenen utan fråga. Avsluta utan frågor.

## OT — baslinje och gren
Kräv output/ko/244/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (visa). git switch -c natt/2026-10-22. Baslinje enligt CLAUDE.md. Skriv BASLINJE.

## OU — kön: AVBRUTEN och AVBRUTEN_KVOT
I scripts/ko/bevakare.py: (a) en körning som når max antal försök utan rapport.md får AVBRUTEN (inte KLAR) med orsak i filen (220 och 227 fick KLAR utan att vara klara); (b) känner bevakaren igen kvotslut i claude-processens egen utdata (inte i testutdata; samma princip som UTLOGGAD i 155/157, t.ex. 'out of extra usage', 'usage limit', 'rate limit' från claude-klienten) skrivs AVBRUTEN_KVOT med tid och bevakaren startar inga fler försök för den körningen och ingen ny KOR förrän kvoten återställts (vänta till nästa dygn eller tiden som klienten anger). Inga extra credits. Nya tester tests/test_bevakare_kvot_245.py med fejkade loggar: max försök utan rapport ger AVBRUTEN; kvotrad i claude-utdata ger AVBRUTEN_KVOT; samma ord i en pytest-rad ger inte AVBRUTEN_KVOT.
Nyckelord: AVBRUTEN_KVOT.

## OV — spärr av Monitor och ScheduleWakeup + specmallen
(a) Köade headless-sessioner får inte kunna använda verktygen Monitor och ScheduleWakeup (de avslutar sessionen; 220, 232): spärra dem där claude -p startas (t.ex. --disallowedTools) och/eller i PreToolUse-hooken med ett tydligt felmeddelande som säger 'vänta med sleep 500 + tail i förgrunden'. Test som visar att hooken avvisar båda verktygen och tillåter Bash. (b) Specmallen: skriv docs/ref/ko.md (eller uppdatera) med specens och promptens form, väntan på sviten (bakgrund till fil + sleep 500 + tail, aldrig Monitor/ScheduleWakeup), 'Döda aldrig processer utanför Playwrights egen Chromium', raden 'Tillatna testandringar:', DEPLOY_GODKAND (3 h) och AVBRUTEN_KVOT. CLAUDE.md får bara en kort hänvisning (CLAUDE.md under 30000 byte; test_docs_storlek passerar).
Nyckelord: disallowedTools.

## OW — avslut
Hela sviten: starta 'bash scripts/k.sh bash -c "python3 -m pytest tests/ -q > /tmp/svit_245.log 2>&1"' med Bash-verktygets run_in_background, vänta med upprepade förgrundskommandon 'bash scripts/k.sh python3 -c "import time; time.sleep(500)"' följt av tail på loggen tills slutraden finns. Mål 0 fel. Commit på grenen med STATUS.md i SAMMA commit ('## ⏳ Session 245 ...' överst, 'Senast uppdaterad: 2026-10-22 (session 245)'); STATUS.md under 20000 byte. git push -u origin natt/2026-10-22 (aldrig main). granska.py --session 245 --bas <HEAD från OT> sist; rapporten även till output/korningar/245/rapport.md. Skriv granska_kort till output/granskning/245_kort.md. VPS: ej kontrollerad. Skriv ordet granska.
