# docs/ref/ko.md — Kön och deploy via DEPLOY_GODKAND

## Översikt

Kön (`scripts/ko/bevakare.py`, launchd `ai.startklart.ko`, 1 min) läser jobb under `output/ko/<NNN>/`. Prompt-filen är `prompt.md` och Max skriver filen `KOR` för att släppa jobbet.

Hänger git push: STOPP och rapportera. Läs aldrig inloggningsuppgifter (`git credential`, `security`, `keychain`, `.git-credentials`, token i URL). Döda aldrig processer.

Bevakaren avvisar som standard varje prompt som innehåller ett ord ur `_FORBJUDET`:

```
ssh , scp , rsync , --skicka, --apply,
https://startklart.ai, 89.167.47.25, docker compose
```

## Deploy via kön

Max kör aldrig terminalen. Deploy görs via kön men bara när chatten (efter Max `Godkänns`) har skrivit `output/ko/<NNN>/DEPLOY_GODKAND` låst till just den prompten.

### Filformat

```
sha256: <64 hex chars>
tid: <YYYY-MM-DDTHH:MM:SSZ>
```

Exakt två rader. Varje rad måste följa regexen i `scripts/ko/bevakare.py` (`_RE_SHA256`, `_RE_TID`).

### Villkor för godkänt deploy (`_deploy_godkand`)

Alla fem måste gälla:

a) `<mapp>/DEPLOY_GODKAND` finns och har rätt format.
b) `sha256` matchar `hashlib.sha256(prompt.md-bytes).hexdigest()` — hela filen, byte för byte.
c) `tid` är högst 3 h gammal och inte mer än 5 min i framtiden.
d) Första raden i `prompt.md` innehåller ordet `Deploy`.
e) Lokal tid i Europe/Stockholm (via `zoneinfo`) är 07:00–22:59.

Faller någon kontroll avvisas jobbet med `deploy ej godkand (<ord>): <orsak>`.

### En gång

När jobbet går till `KLAR` eller `AVBRUTEN` döper bevakaren om filen till `DEPLOY_GODKAND.anvand`. En ny körning kräver ett nytt godkännande. Återupptagning via `fortsatt.md` inom samma jobb är tillåten eftersom filen inte byter namn förrän jobbet avslutas.

### Loggning

När bevakaren släpper igenom ett deploy-jobb loggas en rad i `output/ko/bevakare.log` på formen:

```
<tid> NNN DEPLOY GODKAND sha256=<8 första tecken>
```

## Spärr i hooken

`scripts/hooks/sparra_kommando.py` blockerar varje `Write`, `Edit`, `MultiEdit` eller `Bash` vars sökväg eller kommando innehåller `DEPLOY_GODKAND` (inkl. `.anvand`). Felmeddelandet är `DEPLOY_GODKAND skrivs bara av chatten efter Max godkannande`. Hooken släpper fortfarande ssh-kommandon som står ordagrant i prompten (som i dag), men inte dem som bara dyker upp i en körning.

Regelgaranti (session 434): hooken blockerar även `Write`/`Edit`/`MultiEdit` på `data/regler/` och `docs/regler/` samt Bash `tee|cp|mv|rm|sed -i|>` dit, utom när prompten har raden `Regeländring godkänd: <id1>, <id2>, ...`. Ger felmeddelandet `SPARR: regelandring saknar "Regelandring godkand: <id>" i prompten`.

Regelexpert (session 433): varje spec som rör regler, kundtexter eller handlingar granskas av underagenten `regelexpert` (`.claude/agents/regelexpert.md`) innan jobbet går vidare i kön. Granskningsfilen `output/granskning_regel/<NNN>.md` ska finnas; svaren bygger bara på `docs/regler/kallor/` och `data/regler/` med `fil:rad`-citat.

## Vad du som chatt gör

1. Max säger `Godkänns`.
2. Du beräknar `sha256` av prompt.md:s bytes med `hashlib`.
3. Du skriver `output/ko/<NNN>/DEPLOY_GODKAND` med rätt två rader (via chattens egen artefakt eller via ett MCP-verktyg utanför den här hooken) — hooken blockerar Claudes verktyg.
4. Max skriver `KOR`. Bevakaren plockar jobbet, godkänner och kör.
5. Vid `KLAR`/`AVBRUTEN` döps filen till `.anvand`.

## Utloggning (session 155)

När `claude*.jsonl` innehåller `401`, `authentication_failed` eller `OAuth token has been revoked` tolkas körningen som utloggad: bevakaren hoppar över omförsök, skriver `AVBRUTEN` med `orsak: utloggad` och skapar `output/ko/UTLOGGAD` (tid + NNN).

Så länge `UTLOGGAD` finns loggar bevakaren `utloggad, vantar` och startar inga nya jobb. Efter 10 min försöker den en billig inloggningstest (`claude -p 'hej'` med 60 s timeout). Lyckas den tas `UTLOGGAD` bort och loggraden `utloggad, inloggning aterstalld` skrivs. Faller testet uppdateras `UTLOGGAD`:s mtime och väntan fortsätter 10 min till. Mönstret matchas av `_RE_LOGINFEL` som bara träffar `401` som ensamt tal (negativt look-behind/look-ahead på siffra) och de två textfraserna skiftlägesokänsligt.

Från session 157 läser `_har_loginfel` bara claude-processens egna fel i jsonl (`type: result` med `is_error`, eller `type: system`/`error` med felmarkör) — tool_result-innehåll och assistent-text räknas aldrig, och `401` kräver dessutom ett autentiseringsord (`authentication`, `OAuth`, `unauthorized`, `login`) i samma rad.

## Gammalt LAS (session 155)

`output/ko/LAS` har tid (mtime) + PID. `_las_ar_fri` räknar en LAS som ledig direkt om PID är satt, `os.kill(pid, 0)` kastar `ProcessLookupError` och ingen PAGAR-mapp har en levande claude-process (`_claude_lever_pa_korning`). Då loggas `las med dod pid NNNN borttagen` och filen tas bort. LAS utan PID eller med levande PID följer den gamla 4-timmarsgränsen.

## AVBRUTEN och AVBRUTEN_KVOT (session 245)

- **AVBRUTEN efter max försök utan rapport.md** (`_efterarbete`): när `_kor_jobbet` returnerar och `output/korningar/<NNN>/rapport.md` saknas men `claude*.jsonl` innehåller minst en `type: assistant`-rad, skrivs `AVBRUTEN` med `orsak: nadde max forsok utan rapport.md` i stället för `KLAR`. Syftet är att undvika det 220 och 227 råkade ut för (`KLAR` skrevs trots att sessionen inte hade levererat någon rapport).
- **AVBRUTEN_KVOT** (`_har_kvotfel`): fraserna `out of extra usage`, `usage limit`, `rate limit` i claude-processens egna `type: result`/`error`-rader (samma princip som `_har_loginfel`, 155/157) räknas som kvotslut. Bevakaren bryter omförsök, skriver `AVBRUTEN_KVOT` (`orsak: kvot slut`) i jobbets mapp och skapar `output/ko/KVOT` (tid + NNN). Så länge `KVOT` är yngre än 24 h loggar bevakaren `kvot, vantar` och plockar inga nya jobb. Samma fraser i tool_result eller assistant-text (t.ex. en pytest-rad) räknas aldrig.

## Specmall för nattens prompt

Varje prompt till en nattkörning följer samma form:

```
Session <NNN> — <titel>. <kort kontext>. Ingen deploy (eller: Deploy ...).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja
Specifikation: /Users/max/StartKlart/output/spec/<NNN>_<kort>.md (<N> bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.
Regler: ... Anvand aldrig ScheduleWakeup eller Monitor; vanta med sleep 500 + tail i forgrunden och avsluta aldrig turen medan nagot kor. Doda aldrig processer utanfor Playwrights egen Chromium. Tillatna testandringar: <fil>, <fil>.
Beteckningar: <A1>, <A2>, ...
Nyckelord: A1: ord1; A2: ord2.
AVSLUTSRAPPORT ...
Rapportrad: A1, A2, ...
Sist: HEAD lokalt, origin/main (eller grenen), VPS ...
```

Tre regler som alltid ska stå i varje spec och prompt (lagda session 252 efter att 247 stangde av TLS-verifiering och POST:ade direkt mot produktionens API, och 245 korde en raderande gallring utan att specen bad om det):

- Stang aldrig av TLS-verifiering (ingen CERT_NONE, verify=False eller curl -k).
- Mot produktionen bara de anrop specen raknar upp; inga direkta API-anrop utover dem.
- Radera eller gallra inget som specen inte uttryckligen namner.

Fyra regler fran session 310 (specmallen efter 2026-10-27/28):

- Vanliga sessioner kor bara berorda testfiler + test_docs_storlek; hela sviten bara i deploysessionen, med `bash scripts/svit.sh <NNN>` (nohup + disown, sleep 500 + tail; run_in_background ar sparrat).
- Dagtid arbetar sessioner direkt pa main; nattsessioner pa `natt/<datum>`.
- Kontroller efter deploy gors forst med requests (GET /, fel pilotkod 401, generate utan cookie 401, e2e-kod admin false, generate 0160 med e2e-cookie ger zip); Chrome-preflight och e2e efterat; faller preflighten ar bara e2e AVVIKELSE.
- Efter hela sviten nar Playwright-Chrome inte internet forran Macen startats om (308/309); kor aldrig e2e mot produktionen efter sviten utan preflight.

## Tillatna testandringar: nodeid och kommandosparr (session 290)

`Tillatna testandringar:`-raden kan innehålla pytest-nodeid: `tests/x.py::test_y`, `tests/x.py::Klass::test_y` eller `tests/x.py::test_y[param]`. Hooken (`_tillatna_tester` i `scripts/hooks/sparra_kommando.py`) tar fildelen före `::` och tillåter Edit/Write/MultiEdit på den filen. Poster på raden separeras med komma eller mellanslag.

Hooken spärrar också Bash-kommandon som skriver till en befintlig testfil (fil som fanns i HEAD vid start) som inte står på Tillatna-raden. Fångas: `>` eller `>>` till `tests/...`, `tee tests/...`, `sed -i` på `tests/...`, `cp` till `tests/...`, samt `python`/`python3 -c` eller heredoc med `open('tests/...', 'w'|'a')`, `Path('tests/...').write_*` eller `.write_text('tests/...')`. Läs-kommandon (cat, grep, pytest) och skrivande på nya testfiler (ej i HEAD) släpps. Meddelandet namnger filen och regeln.

Session 312 utökar spärren (`_sparr_tester_bash_utokad`) med sökvägsnormalisering: absoluta sökvägar (`/Users/.../tests/...`), `~/StartKlart/tests/...`, `$HOME/StartKlart/tests/...` och `./tests/...` behandlas som `tests/...` innan jämförelsen. Fångar även `mv` där källan eller målet är en befintlig testfil (filen försvinner respektive skrivs över) och `python`/`python3 -m <modul> tests/x.py` när modulen inte är `pytest`. `python3 -m pytest tests/...`, `cat`/`grep` med absolut sökväg och nya testfiler släpps som förut.

## Vantan pa sviten

Pytest-sviten kors i bakgrunden till en loggfil och vantas av i forgrunden
— aldrig med `ScheduleWakeup` eller `Monitor` (de verktygen avbryter
headless-sessionen; sparras av PreToolUse-hooken och av `--disallowedTools
Monitor,ScheduleWakeup` nar `claude -p` startas i `_kor_claude`):

```
bash scripts/k.sh bash scripts/svit.sh <NNN>
bash scripts/k.sh python3 -c "import time; time.sleep(500)"
bash scripts/k.sh tail -n 5 /tmp/svit_<NNN>.log
```

Upprepa `sleep 500` + `tail` tills slutraden `N passed` finns.
Hela sviten: `python3 -m pytest tests/ -q -n 4 --dist=loadfile` (via `scripts/svit.sh <NNN>` som startar med `nohup` + `disown` och skriver till `/tmp/svit_<NNN>.log`). `-n 4` kraver `pytest-xdist` (i `requirements-dev.txt`, inte i `requirements.txt`). `--dist=loadfile` haller testerna i samma modul pa samma worker sa module-scoped fixtures med fasta portar inte krockar.

Session 342: `svit.sh` kontrollerar `127.0.0.1:8000` och startar `bash scripts/server.sh start` om servern saknas (vantar hogst 60 s; svarar den inte skrivs `SVIT STOPP: lokal server` till loggen och skriptet avslutar med kod 2 utan att kora pytest). Pytest kors med `-rs` sa skip-orsaker loggas; efterat skrivs `SVIT RESULTAT: passed=N failed=N skipped=N` och, om `skipped > 10` eller `failed > 0`, raden `SVIT STOPP: skipped=N failed=N`. Deployspecen MASTE stoppa pa raden `SVIT STOPP` — deploy ska inte fortsatta nar servern saknas eller for manga tester skippar/faller. `SVIT_FILER` ersatter `tests/` i prov; standard ar `tests/`.

Session 400: `svit.sh` verifierar `/health = 200` (via `curl`, hogst 60 s) INNAN pytest startar — socket-kontrollen fran 342 slapper igenom en process som lyssnar pa porten men inte svarar, medan `/health`-kontrollen kraver att FastAPI-appen ar klar. Falet `errors` lases nu ocksa ur pytests slutrad (`N errors`/`N error`); `SVIT RESULTAT` fick nya faltet `errors=N` och `SVIT STOPP` triggas aven av `errors > 0`. Syftet: en samling-fel (collection error) maskerades tidigare bakom ett nollstalld `E=0` sa deploy fortsatte trots trasig svit (rest fran 342).

Ny katalog som produktionen laser: kontrollera `.dockerignore` (`test_dockerbild_422`).

## Processer

Doda aldrig processer utanfor Playwrights egen Chromium. En hangande
claude- eller pytest-process hanteras av vakten (`scripts/ko/vakt.py`).
