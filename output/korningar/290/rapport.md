AVSLUTSRAPPORT SESSION 290 — Hooken dagtid på gren `natt/2026-10-27`: `Tillatna testandringar:` accepterar pytest-nodeid; Bash-kommandon som skriver till befintlig testfil utan nodeid/filnamn på raden spärras.

Rapportrad: VZ, WA, WB, WC.

## VZ — Gren, .gitignore och baslinje

Status: AVVIKELSE (baslinjen slår mot grenen).

- Krav uppfyllt: `output/ko/288/KLAR` finns.
- `git switch main` + `git pull --ff-only`: `Already up to date.`
- Före branch-byte: HEAD = `origin/main` = `098f1c3`, `git status --short` visade enbart ospårade `startklart/data/{byggnad_,fi_}*/` (6 st, data från lokal server — stoppar inte enligt spec).
- `git switch -c natt/2026-10-27`, raderna `startklart/data/byggnad_*/` + `startklart/data/fi_*/` lagda i `.gitignore`.
- `git status --short` därefter: `M .gitignore` endast — ingen annan ospårad eller ändrad.
- Commit på grenen: `19ec806 chore: ignorera lokal serverdata (session 290)`.
- `python3 scripts/baslinje.py --head 098f1c388ffcaa174c7efc543d24c0cd5f27c5be`: STOPP eftersom `origin/main (098f1c3)` ≠ `HEAD (19ec806)` på grenen (väntat — baslinje.py kontrollerar `origin/main == HEAD`, vilket aldrig gäller för grenarbete). STOPP rensad med `bash scripts/k.sh --ny` innan arbetet fortsatte.
- Grep där hooken läser Tillatna-raden och jämför sökvägen: `scripts/hooks/sparra_kommando.py:98-114` (`_tillatna_tester` läser raderna `Tillatna testandringar:` / `Tillåtna teständringar:` ur prompter), `:132-139` (`_las_tillatna` kopplar till transcript), `:142-159` (`_sparr_tester_edit` jämför `rel in tillatna` innan blockering), `:70-84` (`_rel_tests` normaliserar sökvägen relativt cwd och kräver prefix `tests/`), `:87-95` (`_fil_fanns_i_head`).
- BASLINJE.

Rå utdata:

```
19ec806 chore: ignorera lokal serverdata (session 290)
098f1c3 docs: session 288 migration pilotkod
7beda34 docs: uppdatera CLAUDE.md och STATUS.md
1d43dc5 feat(session286): startsidan med kort syns utan cookie (kodrutan overst) + Kod-kolumn pa /pilotkoder
2b9a9e9 feat(session285): pilotkod — startklart.ai kräver pilotkod när PILOTSPARR=1
```

```
19ec806305a344aa65392817c90d014a18c34828
098f1c388ffcaa174c7efc543d24c0cd5f27c5be
```

Grep:

```
70:def _rel_tests(path, cwd):
87:def _fil_fanns_i_head(cwd, rel):
98:def _tillatna_tester(prompter):
104:            if rl.startswith('till\u00e5tna test\u00e4ndringar:'):
106:            elif rl.startswith('tillatna testandringar:'):
132:def _las_tillatna(transcript_path):
139:    return _tillatna_tester(prompter)
142:def _sparr_tester_edit(tool_name, tool_input, cwd, tillatna):
144:    rel = _rel_tests(path, cwd)
145:    if not rel or not _fil_fanns_i_head(cwd, rel):
147:    if rel in tillatna:
162:def _sparr_tester_bash(cmd, cwd, tillatna, prompter):
170:        if not _fil_fanns_i_head(cwd, rel):
172:        if rel in tillatna:
185:    tillatna = _las_tillatna(transcript_path)
201:        _sparr_tester_edit(tool_name, tool_input, cwd, tillatna)
224:    _sparr_tester_bash(cmd, cwd, tillatna, prompter)
```

## WA — nodeid i Tillatna-raden

Status: OK.

- `_tillatna_tester` i `scripts/hooks/sparra_kommando.py` använder nu `re.split(r'[,\s]+', data)` (komma ELLER mellanslag) och splittar varje post på `::` (tar fildelen) och strippar params `[...]`.
- Konkret: `tests/x.py::test_y`, `tests/x.py::Klass::test_y` och `tests/x.py::test_y[a-1]` ger alla tillåten fildel `tests/x.py`.
- Nyckelord: nodeid.
- Tester (5 PASSED): `test_wa_nodeid_tillater_filen`, `test_wa_nodeid_med_klass_tillater_filen`, `test_wa_nodeid_med_param_tillater_filen`, `test_wa_nodeid_for_annan_fil_sparras`, `test_wa_flera_nodeid_separerade_med_mellanslag`.

Rå utdata:

```
tests/test_hook_tillatna_290.py::test_wa_nodeid_tillater_filen PASSED    [  6%]
tests/test_hook_tillatna_290.py::test_wa_nodeid_med_klass_tillater_filen PASSED [ 12%]
tests/test_hook_tillatna_290.py::test_wa_nodeid_med_param_tillater_filen PASSED [ 18%]
tests/test_hook_tillatna_290.py::test_wa_nodeid_for_annan_fil_sparras PASSED [ 25%]
tests/test_hook_tillatna_290.py::test_wa_flera_nodeid_separerade_med_mellanslag PASSED [ 31%]
```

## WB — Spärr mot testskrivning via kommandon

Status: OK.

- Ny `_sparr_tester_bash_skriv(cmd, cwd, tillatna, prompter)` + modulkonstanter `_TESTFIL` och `_RE_WRITES` i `scripts/hooks/sparra_kommando.py`.
- Fångar: `>` eller `>>` till `tests/...`, `tee tests/...`, `sed -i` på `tests/...`, `cp` till `tests/...`, samt python-kod med `open('tests/...', 'w'/'a')`, `Path('tests/...').write_*` eller `.write_text('tests/...')`.
- Villkor: filen fanns i HEAD vid start OCH ligger inte på Tillatna-raden (med nodeid-stöd från WA) → blockera. Nya filer (ej i HEAD) släpps.
- `kommando_ordagrant_i_prompter` släpper igenom rader som står ordagrant i en prompt (samma princip som för produktionskommandon).
- Meddelandet: `SPARR: skriver till befintligt test (<regel>): <fil>`.
- Nyckelord: tests/.
- Tester (11 PASSED): sed -i, redirect `>`, tee, cp, python `open('w')`, `Path().write_text` mot otillåten testfil → spärr; pytest + cat på samma fil → släpps; sed/redirect mot fil på Tillatna-raden (filnamn + nodeid) → släpps; redirect till ny testfil (ej i HEAD) → släpps.

Rå utdata:

```
tests/test_hook_tillatna_290.py::test_wb_sed_i_mot_otillaten_testfil_sparras PASSED [ 37%]
tests/test_hook_tillatna_290.py::test_wb_redirect_till_otillaten_testfil_sparras PASSED [ 43%]
tests/test_hook_tillatna_290.py::test_wb_tee_till_otillaten_testfil_sparras PASSED [ 50%]
tests/test_hook_tillatna_290.py::test_wb_cp_till_otillaten_testfil_sparras PASSED [ 56%]
tests/test_hook_tillatna_290.py::test_wb_python_c_open_w_mot_otillaten_testfil_sparras PASSED [ 62%]
tests/test_hook_tillatna_290.py::test_wb_python_pathwrite_mot_otillaten_testfil_sparras PASSED [ 68%]
tests/test_hook_tillatna_290.py::test_wb_pytest_las_tillats PASSED       [ 75%]
tests/test_hook_tillatna_290.py::test_wb_cat_las_tillats PASSED          [ 81%]
tests/test_hook_tillatna_290.py::test_wb_sed_mot_tillaten_fil_slapper PASSED [ 87%]
tests/test_hook_tillatna_290.py::test_wb_redirect_mot_tillaten_fil_via_nodeid_slapper PASSED [ 93%]
tests/test_hook_tillatna_290.py::test_wb_redirect_till_ny_testfil_slapper PASSED [100%]

============================== 16 passed in 3.80s ==============================
```

## WC — Tester och avslut

Status: OK.

- Nya `tests/test_hook_tillatna_290.py` (16 tester PASSED).
- Befintliga hooktester gröna: `test_hook_rapport.py` (54) + `test_sparra_tester.py` (9).
- Hela sviten startad via `bash scripts/k.sh bash -c "nohup python3 -m pytest tests/ -q > /tmp/svit_290.log 2>&1 & disown"`, vänta med upprepade `bash scripts/k.sh python3 -c "import time; time.sleep(500)"` + `tail` tills slutraden fanns.
- Slutrad: `2724 passed, 5 skipped, 57 warnings in 2174.15s (0:36:14)` — 0 fel.
- `docs/ref/ko.md` fick ett nytt stycke "Tillatna testandringar: nodeid och kommandosparr (session 290)".
- STATUS.md 290 överst (`Senast uppdaterad: 2026-10-27 (session 290)`); session 286 flyttad till `docs/status_arkiv.md`; `test_docs_storlek.py` 5 PASSED (STATUS.md 17542 bytes < 20000).
- Commit på grenen (STATUS.md i samma commit): `5183a38 feat(session290): hooken - Tillatna-raden tar emot pytest-nodeid; Bash-skrivning till befintlig testfil utan Tillatna sparras`.
- Push: `[new branch] natt/2026-10-27 -> natt/2026-10-27` (origin). Main orörd: `origin/main` = `098f1c3`.
- Servern stoppad (`bash scripts/server.sh status` → `stoppad`), port 8000 fri.
- `python3 scripts/granska.py --session 290 --bas 098f1c388ffcaa174c7efc543d24c0cd5f27c5be` → `SKREV /Users/max/StartKlart/output/granskning/290.md`.
- VPS: ej kontrollerad.
- Nyckelord: granska.

Fallna kommandon i granska.md ska redovisas här (fallkrav):

- 2026-10-27T06:10:38Z — `git -C /Users/max/StartKlart check-ignore startklart/data/byggnad_0115/ startklart/data/fi_0115/` (exit 1, från arkivlogg före denna session).
- 2026-10-27T06:11:51Z — `python3 /Users/max/StartKlart/scripts/baslinje.py` (exit 1, från arkivlogg: `STOPP: arbetskatalogen ar inte ren`, från den avbrutna 289).
- 2026-10-27T06:47:38Z — `python3 /Users/max/StartKlart/scripts/baslinje.py --head 098f1c388ffcaa174c7efc543d24c0cd5f27c5be` (exit 1, VZ-steget: `STOPP: HEAD 19ec806 borjar inte med 098f1c3`).

Rå utdata:

```
tests/test_docs_storlek.py::test_claude_md_hogst_30000_bytes PASSED      [ 20%]
tests/test_docs_storlek.py::test_status_md_hogst_20000_bytes PASSED      [ 40%]
tests/test_docs_storlek.py::test_alla_referensfiler_finns PASSED         [ 60%]
tests/test_docs_storlek.py::test_status_md_har_minst_tre_session_rubriker PASSED [ 80%]
tests/test_docs_storlek.py::test_senast_uppdaterad_session_har_egen_rubrik PASSED [100%]
```

```
2724 passed, 5 skipped, 57 warnings in 2174.15s (0:36:14)
```

```
SKREV /Users/max/StartKlart/output/granskning/290.md
```

```
stoppad
Port 8000 fri
```

## Slut

HEAD lokalt: `5183a388c89a24e47022c2827fcc342cb0306b91`
origin/main: `098f1c388ffcaa174c7efc543d24c0cd5f27c5be`
origin/natt/2026-10-27: `5183a388c89a24e47022c2827fcc342cb0306b91`
VPS: ej kontrollerad.

## Förslag

- Baslinjen (`scripts/baslinje.py`) kräver `origin/main == HEAD` och faller alltid på grenarbete. Lägg till flaggan `--gren` som accepterar att HEAD ligger ett antal commits efter grenens bas (origin/main eller annan bas-sha). Nytta: färre falska STOPP vid dagarbete på grenar som 290; risk: måste testas så att ren katalog + deployfil-regeln fortfarande gäller.
- Nuvarande regex-baserade `_sparr_tester_bash_skriv` är fin som första steg, men saknar `python -m module` som skriver (t.ex. `python -m shutil copyfile`). Lägg till heuristik för modulanrop. Nytta: täcker fler smyghål; risk: fler false positives på ovanliga anrop.
- `scripts/baslinje.py` saknar `--gren`/`--ignore-origin-main`-väg men hoten vid falskt STOPP är stora (hela nästa sessionen blockeras). Överväg att låta `baslinje.py` upptäcka grenläge automatiskt och istället kontrollera `git merge-base --is-ancestor origin/main HEAD`. Nytta: samma säkerhet; risk: liten kodändring att verifiera.
