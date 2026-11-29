# Rapport session 516 — Hookarna stabila efter cd

## ACG — kartlaggning

Status: OK.

Spec `output/spec/516_hook_rot.md` (3524 B) last. Switch/pull/HEAD-check:

```
Already on 'main'
Your branch is up to date with 'origin/main'.
```

```
Already up to date.
```

```
2ffc48b2f8b75762480826c9902bfd49aab995a6
```

HEAD = origin/main = `2ffc48b2f8b75762480826c9902bfd49aab995a6` (40 tecken).

### cwd i scripts/hooks/*.py och scripts/produktionskommando.py, scripts/sakerhetskommando.py

`scripts/hooks/sparra_kommando.py` 36 forekomster: rader 6, 70, 71, 88, 89, 106, 113, 116, 123, 124, 139, 143, 169, 181, 193, 205, 211, 218, 226, 238, 244, 248, 298, 305, 308, 368, 370, 381, 421, 423, 424, 441, 449, 458, 463, 476, 485, 489, 514, 515, 535, 536, 571, 572, 573, 574, 585.

`scripts/hooks/kontrollera_rapport.py`: 0 forekomster av `cwd`. Filen raknar redan rot via `os.path.dirname(__file__), '..', '..'` (rader 425, 455-456, 600-601, 615-616, 622-624).

`scripts/produktionskommando.py`: 0 forekomster. `scripts/sakerhetskommando.py`: 0 forekomster.

### Befintliga tester som matar hooken med cwd

`grep -rln 'sparra_kommando\|kontrollera_rapport' tests/` (via Grep): 14 traffar. 11 kor hooken som subprocess med cwd, alla anvander pytest `tmp_path` (under system-tempdir), nagra med alternativt `cwd=ROT` (repo) eller `cwd='/tmp'`:

- `tests/test_sparra_kommando.py` — cwd=tmp_path
- `tests/test_sparra_tester.py` — cwd=tmp_path
- `tests/test_hook_sparrar_462.py` — cwd=tmp_path
- `tests/test_hook_regler_434.py` — cwd=tmp_path
- `tests/test_hook_sakerhet_413.py` — cwd=tmp_path eller ROT
- `tests/test_hook_utokad_312.py` — cwd=tmp_path
- `tests/test_hook_tillatna_290.py` — cwd=tmp_path
- `tests/test_sparra_verktyg_245.py` — cwd=tmp_path
- `tests/test_ko_deploy_godkand.py` — cwd=tmp_path
- `tests/test_loggskydd.py` — cwd=tmp_path, '/tmp' eller REPO
- `tests/test_hook_tvabokstav.py` — matar hooken (fixtures via jsonl)

### Val av losning

Hooken far helper `_projekt_rot(cwd)`: returnerar projektroten (raknad ur `__file__` tre nivaer upp) nar `cwd` ligger under projektroten eller utanfor den men inte ar en test-tmp; behaller `cwd` nar den ligger under `tempfile.gettempdir()`. Motivering: alla existerande hooktester anvander pytest `tmp_path` (under system-tempdir) och maste fortsatt kunna arrangera `scripts/k.sh`, `tests/` och regelfiler i tmp. En bar `/tmp` (test (d) nedan) ligger inte under `tempfile.gettempdir()` pa macOS (/tmp -> /private/tmp; tempdir -> /private/var/folders/.../T/), sa for `/tmp` och andra okanda katalogter anvands projektroten.

Nyckelord: cwd.

## ACH — andring och test

Status: OK.

### 1. Rotberakning i hooken

`scripts/hooks/sparra_kommando.py`: `import tempfile`, konstant `_PROJEKT_ROT = os.path.realpath(dirname(dirname(dirname(abspath(__file__)))))`, ny helper `_projekt_rot(cwd)`, bytt `cwd = payload.get('cwd') or os.getcwd()` mot `cwd = _projekt_rot(payload.get('cwd') or os.getcwd())`. Inga regler/monster/sparrar andrade. `scripts/hooks/kontrollera_rapport.py` oforandrad (raknar redan rot ur `__file__`).

### 2. Ny tests/test_hook_rot_516.py

16 parametriserade testfall (4 cwd x 4 scenarier):

```
============================= test session starts ==============================
platform darwin -- Python 3.14.4, pytest-9.0.3, pluggy-1.6.0 -- /usr/local/opt/python@3.14/bin/python3.14
cachedir: .pytest_cache
rootdir: /Users/max/StartKlart
plugins: xdist-3.8.0, anyio-4.13.0
collecting ... collected 16 items

tests/test_hook_rot_516.py::test_a_edit_befintligt_test_blockeras[/Users/max/StartKlart] PASSED [  6%]
tests/test_hook_rot_516.py::test_a_edit_befintligt_test_blockeras[/Users/max/StartKlart/tests] PASSED [ 12%]
tests/test_hook_rot_516.py::test_a_edit_befintligt_test_blockeras[/Users/max/StartKlart/output] PASSED [ 18%]
tests/test_hook_rot_516.py::test_a_edit_befintligt_test_blockeras[/tmp] PASSED [ 25%]
tests/test_hook_rot_516.py::test_b_git_commit_blockeras_vid_stopp[/Users/max/StartKlart] PASSED [ 31%]
tests/test_hook_rot_516.py::test_b_git_commit_blockeras_vid_stopp[/Users/max/StartKlart/tests] PASSED [ 37%]
tests/test_hook_rot_516.py::test_b_git_commit_blockeras_vid_stopp[/Users/max/StartKlart/output] PASSED [ 43%]
tests/test_hook_rot_516.py::test_b_git_commit_blockeras_vid_stopp[/tmp] PASSED [ 50%]
tests/test_hook_rot_516.py::test_c_k_sh_ls_tillats[/Users/max/StartKlart] PASSED [ 56%]
tests/test_hook_rot_516.py::test_c_k_sh_ls_tillats[/Users/max/StartKlart/tests] PASSED [ 62%]
tests/test_hook_rot_516.py::test_c_k_sh_ls_tillats[/Users/max/StartKlart/output] PASSED [ 68%]
tests/test_hook_rot_516.py::test_c_k_sh_ls_tillats[/tmp] PASSED          [ 75%]
tests/test_hook_rot_516.py::test_d_ssh_blockeras[/Users/max/StartKlart] PASSED [ 81%]
tests/test_hook_rot_516.py::test_d_ssh_blockeras[/Users/max/StartKlart/tests] PASSED [ 87%]
tests/test_hook_rot_516.py::test_d_ssh_blockeras[/Users/max/StartKlart/output] PASSED [ 93%]
tests/test_hook_rot_516.py::test_d_ssh_blockeras[/tmp] PASSED            [100%]

============================== 16 passed in 1.86s ==============================
```

(a) Edit av `tests/test_dold_produkt.py` blockeras i alla fyra cwd. (b) `git commit` nar logs/STOPP finns blockeras (STARTKLART_STOPP_FIL mot tmp-fil, ingen verklig `logs/STOPP` skapas). (c) `bash scripts/k.sh ls` tillats. (d) `ssh root@x` blockeras.

### 3. settings.json via cp

`cp output/ko/516/settings.json .claude/settings.json` + `cmp`:

```
OK
```

`git diff -- .claude/settings.json`: bara de tva command-raderna, absolut sokvag `/Users/max/StartKlart/scripts/hooks/...`:

```
diff --git a/.claude/settings.json b/.claude/settings.json
index ad855d6..1461653 100644
--- a/.claude/settings.json
+++ b/.claude/settings.json
@@ -6,7 +6,7 @@
         "hooks": [
           {
             "type": "command",
-            "command": "python3 scripts/hooks/sparra_kommando.py"
+            "command": "python3 /Users/max/StartKlart/scripts/hooks/sparra_kommando.py"
           }
         ]
       }
@@ -16,7 +16,7 @@
         "hooks": [
           {
             "type": "command",
-            "command": "python3 scripts/hooks/kontrollera_rapport.py"
+            "command": "python3 /Users/max/StartKlart/scripts/hooks/kontrollera_rapport.py"
           }
         ]
       }
```

### 4. Korning av nya och befintliga hooktester + test_docs_storlek

```
plugins: xdist-3.8.0, anyio-4.13.0
collected 211 items

tests/test_sparra_kommando.py .......................................... [ 19%]
...                                                                      [ 21%]
tests/test_sparra_tester.py .........                                    [ 25%]
tests/test_hook_sparrar_462.py ......                                    [ 28%]
tests/test_hook_regler_434.py ............                               [ 34%]
tests/test_hook_sakerhet_413.py ........................................ [ 53%]
......................                                                   [ 63%]
tests/test_hook_utokad_312.py ...........                                [ 68%]
tests/test_hook_tillatna_290.py ................                         [ 76%]
tests/test_sparra_verktyg_245.py ...                                     [ 77%]
tests/test_hook_tvabokstav.py .....                                      [ 80%]
tests/test_ko_deploy_godkand.py ..............                           [ 86%]
tests/test_loggskydd.py .......                                          [ 90%]
tests/test_docs_storlek.py .....                                         [ 92%]
tests/test_hook_rot_516.py ................                              [100%]

============================== 211 passed in 22.78s =============================
```

0 failed, inga nya skipped. Hooken svarar i denna session (vanlig Bash-anrop `bash scripts/k.sh git status`):

```
On branch main
Your branch is up to date with 'origin/main'.

Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   .claude/settings.json
	modified:   scripts/hooks/sparra_kommando.py

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	tests/test_hook_rot_516.py

no changes added to commit (use "git add" and/or "git commit -a")
```

Nyckelord: settings.json.

## ACI — avslut

Status: OK.

STATUS.md oppnad med `## Session 516 (2026-11-13) — Hookarna stabila efter cd` overst, `Senast uppdaterad: 2026-11-13 (session 516)`; 512c flyttad till `docs/status_arkiv.md` overst. Storlekskontroll:

```
   19747 /Users/max/StartKlart/STATUS.md
    8607 /Users/max/StartKlart/CLAUDE.md
   28354 total
```

`tests/test_docs_storlek.py`:

```
tests/test_docs_storlek.py::test_claude_md_hogst_30000_bytes PASSED      [ 20%]
tests/test_docs_storlek.py::test_status_md_hogst_20000_bytes PASSED      [ 40%]
tests/test_docs_storlek.py::test_alla_referensfiler_finns PASSED         [ 60%]
tests/test_docs_storlek.py::test_status_md_har_minst_tre_session_rubriker PASSED [ 80%]
tests/test_docs_storlek.py::test_senast_uppdaterad_session_har_egen_rubrik PASSED [100%]

============================== 5 passed in 0.14s ===============================
```

Commit (scripts/hooks/sparra_kommando.py, tests/test_hook_rot_516.py, .claude/settings.json, STATUS.md, docs/status_arkiv.md) + push main:

```
[main c51d8c9] 516: hookarna stabila efter cd (absolut sokvag + rot ur __file__)
 5 files changed, 152 insertions(+), 11 deletions(-)
 create mode 100644 tests/test_hook_rot_516.py
```

```
To https://github.com/MaxWallin/StartKlart.git
   2ffc48b..c51d8c9  main -> main
```

`scripts/spegla_docs.py`:

```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

`scripts/granska.py --session 516 --bas 2ffc48b2f8b75762480826c9902bfd49aab995a6`:

```
SKREV /Users/max/StartKlart/output/granskning/516.md
```

FALLNA KOMMANDON: inga. PRODUKTIONSKOMMANDON: inga. SAKERHET: inga.

granska.

Nyckelord: granska.

## Forslag

- Ovriga ingangar i `scripts/hooks/` (t.ex. `pre_commit_personnummer.py`) raknar inte rot ur `__file__`, men den koren bara som pre-commit och har annan cwd-kontext; ingen akut atgard.
- Spec `docs/ref/mappstruktur.md` kan uppdateras med `scripts/hooks/*.py` rot-ur-`__file__`-regeln om det blir ett generellt monster.

## HEAD

- Lokalt: `c51d8c95a288f90fa3af515494d533cb047902a9`
- origin/main: `c51d8c95a288f90fa3af515494d533cb047902a9`
- VPS: ej kontrollerad (ingen deploy).
