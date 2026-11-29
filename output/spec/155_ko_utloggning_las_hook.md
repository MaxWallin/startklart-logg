# Session 155 — Kön: utloggning känns igen direkt, gammalt LAS tas bort, stop-hooken läser tvåbokstavsbeteckningar. Verktyg inom Claudes gräns. Körs via kön. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna AU1–AU5, exakt de och inga andra.

## Bakgrund
- 143 (2026-10-14): Claude Code var utloggad (401 / authentication_failed / OAuth revoked); bevakaren försökte fyra gånger i onödan. Max loggar in via Logga_in_Claude_Code.applescript (beslut Max 2026-10-15 18:05: ingen långlivad token).
- 151 (2026-10-15): output/ko/LAS med PID 73808 från 07:51Z blev kvar efter att processen dött; nästa jobb väntade 'las finns, hoppar' i 2 h tills 4-timmarsgränsen gick ut.
- 151: scripts/hooks/kontrollera_rapport.py har _RE_BETECKNING = r'[A-Z]\d+[a-z]?' som läser 'AQ1' som 'Q1'.

## Regler
- Läs CLAUDE.md (avsnitten om kön och vakten), docs/ref/ko.md, scripts/ko/bevakare.py, scripts/ko/vakt.py, scripts/hooks/kontrollera_rapport.py och tests/test_ko_bevakare.py, tests/test_bevakare_avbruten.py, tests/test_ko_vakt.py först. All körning via bash scripts/k.sh.
- Ändra inte DEPLOY_GODKAND-logiken eller listan med förbjudna ord. Ändra inte launchd-plistarna. Ingen ändring i produkten (startklart/, static/, data/).
- Befintliga tester får inte ändras, tas bort eller skippas.
- Python: ren ASCII, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write eller Edit.
- Inga riktiga mejl, ingen deploy, ingenting mot produktion. Delvis gjort = AVVIKELSE. Status OK bara när det prövats, exakt 'Status: OK'. Commit och push utan fråga, avsluta utan frågor.

## AU1 — baslinje
Baslinje enligt CLAUDE.md. git status, git log --oneline -3.

## AU2 — utloggning
När en körning slutar och claude*.jsonl (sista resultatraden eller felraden) visar 401, 'authentication_failed', 'OAuth token has been revoked' eller motsvarande inloggningsfel: inga fler omförsök; skriv AVBRUTEN med 'orsak: utloggad' och skriv filen output/ko/UTLOGGAD (tid + NNN). Så länge UTLOGGAD finns startar bevakaren inga nya jobb och loggar 'utloggad, vantar'. Filen tas bort av bevakaren när ett kort test ('claude -p' med en trivial fråga och kort timeout, eller det billigaste sätt som finns i koden i dag) lyckas, högst var 10:e minut. Tester med påhittad jsonl för de tre felformerna och för ett vanligt fel (som ska ge omförsök som i dag).

## AU3 — gammalt LAS
LAS vars PID inte lever (os.kill(pid, 0) ger ProcessLookupError) och där inget PAGAR har en levande claude-process tas bort direkt med loggraden 'las med dod pid NNNN borttagen'. 4-timmarsgränsen finns kvar som reserv. Test med en påhittad PID som inte finns.

## AU4 — stop-hooken
_RE_BETECKNING i scripts/hooks/kontrollera_rapport.py tål prefix med en eller flera versaler ('AQ1', 'AT10', 'X1'). Intervall och listor fungerar som förut. Test: rapportrad 'Rapportrad: AQ1, AQ2' hittar 'AQ1' och 'AQ2'; befintliga enbokstavsfall oförändrade.

## AU5 — svit, dokument, avslut
pytest för kö-, vakt- och hooktesterna och därefter hela sviten med servern i standardmiljö (inget fel, högst 1 skipped, tiden syns). Dokument enligt Dokumentregler: CLAUDE.md (kort), docs/ref/ko.md, STATUS.md (session 155 överst), docs/ref/tester.md. Commit 1 'fix(session155): ko kanner igen utloggning, gammalt LAS, hookens beteckningar', commit 2 'docs: uppdatera CLAUDE.md och STATUS.md', push. python3 scripts/spegla_docs.py. Sist: python3 scripts/granska.py --session 155 --bas <HEAD före sessionen>. Skriv därefter rapporten, med ett avsnitt Förslag.
