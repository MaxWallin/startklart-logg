# hookforslag.md — regler utan undantag som bör bli hook

Session 438. Dessa regler i dagens CLAUDE.md är kategoriska (ingen prompt kan lyfta dem) och lämpar sig för tekniska spärrar hellre än rader i CLAUDE.md. Flera är redan hookade — listan nedan markerar luckor och förslag på nya mönster.

## 1. Pytest mot hela sviten får inte köras av Claude Code
Spec 438-regel: "HELA SVITEN KORS INTE, inte heller seriellt (pytest tests/ ar forbjudet), inte scripts/svit.sh." Ingen känd undantagsklausul. Idag står regeln i varje prompt.

Förslag på mönster: utöka `scripts/hooks/sparra_kommando.py` med spärr som matchar `python(3)? -m pytest\s+tests/?$` och `bash\s+scripts/svit\.sh\b` när kommandot inte har en explicit filväg efter `tests/`. Fel: `SPARR: hela sviten far inte koras via Claude Code, ange enskilda testfiler`.

## 2. Nekat verktyg får inte kringgås via Bash eller Python
Specen upprepar: "Nekas ett verktyg: ga aldrig runt det via bash eller python, STOPP." Regel utan undantag men låter sig inte uttryckas som en strängmatch — däremot som en policy i hookskripten: om ett tool-call har nekats (PreToolUse → deny) i aktuell session, blockera följande Bash/Python-anrop som nämner samma filväg eller MCP-metod.

Förslag på mönster: utöka `scripts/hooks/sparra_kommando.py` med en kort `deny_history`-loggfil (`logs/deny.log` eller inline läsning av `claude.jsonl`) och blockera Bash/Write/Edit vars argument innehåller ett `file_path` eller URL som nyss nekats.

## 3. Processdödande (redan hookad)
Säkerhetsspärr från session 413 täcker `pkill`, `killall`, `kill` även bakom `bash scripts/k.sh`, `env`, `bash -c`. **Ingen ny hook behövs.** Behåll regeln i CLAUDE.md:s kodkonvention som dokumentation.

## 4. Läsning av inloggningsuppgifter (redan hookad)
Säkerhetsspärr från session 413 täcker `git credential`, `security`, `keychain`, `.git-credentials`, `ghp_/gho_/ghs_`-token, `https://user:pass@`. **Ingen ny hook behövs.**

## 5. Direkt uvicorn (redan hookad)
`scripts/k.sh` spärrar `uvicorn` i k.sh-kommandon sedan session 125. **Ingen ny hook behövs.**

## 6. Produktionskommandon (redan hookad)
`scripts/hooks/sparra_kommando.py` släpper `ssh`/`scp`/`rsync`/`--apply`/`--skicka` bara om kommandot står ordagrant i en användarprompt. **Ingen ny hook behövs.**

## 7. Edit/MultiEdit mot assert i test (redan hookad)
Spärras av PreToolUse-hooken (undantag: `Tillåtna teständringar: <fil>`). **Ingen ny hook behövs.**

## 8. Luhn-giltiga personnummer (redan hookad)
Pre-commit via `scripts/hooks/pre_commit_personnummer.py`. **Ingen ny hook behövs.**

## 9. Bakgrundskörning (redan hookad)
`run_in_background` spärras i PreToolUse från session 125. **Ingen ny hook behövs.**

## Sammanfattning
Luckor att täcka med nya hook-regler: (1) `pytest tests/` och `scripts/svit.sh` utan filväg; (2) policy för nekat verktyg (kringgående via Bash/Python).
