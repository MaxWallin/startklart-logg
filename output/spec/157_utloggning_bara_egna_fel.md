# Session 157 — Kön: utloggningskontrollen får bara läsa claude-processens egna fel, inte testutdata. Rättning av session 155 (inom Claudes gräns). Körs via kön. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna AW1–AW3, exakt de och inga andra.

## Bakgrund
Session 155 lade till _RE_LOGINFEL i scripts/ko/bevakare.py som söker '401', 'authentication_failed' och 'OAuth token has been revoked' i claude*.jsonl via _har_loginfel. claude.jsonl innehåller också all verktygsutdata från sessionen (tester, curl, loggar). Flera tester och loggrader i projektet innehåller '401' (Lantmäteriets token-förnyelse, t.ex. '[token] invaliderad orsak=gdal_401', 401-tester för flygbilden). En vanlig körning som avbryts av annat skäl (t.ex. 'API Error: Stream idle timeout', vilket hänt i 150 och 151) skulle då felaktigt markeras som utloggad och stoppa kön.

## Regler
- Läs scripts/ko/bevakare.py, tests/test_ko_utloggning.py, docs/ref/ko.md. All körning via bash scripts/k.sh. Bara scripts/ko/bevakare.py och nya tester. Befintliga tester ändras inte, tas inte bort, skippas inte.
- Python: ren ASCII, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write eller Edit. Inga mejl, ingen deploy. Status OK bara när det prövats, exakt 'Status: OK'. Commit och push utan fråga, avsluta utan frågor.

## AW1 — baslinje
Baslinje enligt CLAUDE.md. git status, git log --oneline -3.

## AW2 — rättning
_har_loginfel läser bara rader i jsonl som är claude-processens egna resultat- eller felhändelser (t.ex. type 'result' med is_error, eller system/API-fel), aldrig innehållet i tool_result eller assistentens text. Mönstret '401' räknas bara i sådana rader och tillsammans med autentiseringsord (t.ex. 'authentication', 'OAuth', 'unauthorized', 'login'). Nya tester: (a) jsonl där ett tool_result innehåller 'gdal_401' och '401 Unauthorized' från ett test, och sista resultatet är 'API Error: Stream idle timeout' → INTE utloggad, vanliga omförsök; (b) de tre utloggningsfallen från 155 ger fortfarande UTLOGGAD.

## AW3 — svit, dokument, avslut
Hela sviten med servern i standardmiljö (högst 1 skipped; test_aq_sidantal_0162 rättas i 156 — faller det fortfarande här, redovisa som känt). docs/ref/ko.md (en mening), STATUS.md (session 157 överst). Commit 1 'fix(session157): utloggning bara ur claude-processens egna fel', commit 2 'docs: uppdatera CLAUDE.md och STATUS.md', push. python3 scripts/spegla_docs.py. Sist: python3 scripts/granska.py --session 157 --bas <HEAD före sessionen>. Skriv därefter rapporten, med ett avsnitt Förslag.
