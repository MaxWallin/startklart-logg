# AVSLUTSRAPPORT session 252

## PS — baslinje

HEAD lokalt = origin/main innan arbetet. `output/ko/250/KLAR` finns. `scripts/baslinje.py --head 6371721e920a196341141b9737f989a55950c5f6` -> `BASLINJE OK`. Nyckelord: **BASLINJE**.

```
# 2026-10-23T10:22:51Z $ git rev-parse HEAD 
6371721e920a196341141b9737f989a55950c5f6
# 2026-10-23T10:22:51Z $ git rev-parse origin/main 
6371721e920a196341141b9737f989a55950c5f6
# 2026-10-23T10:22:54Z $ python3 scripts/baslinje.py --head 6371721e920a196341141b9737f989a55950c5f6 
BASLINJE OK
```

Status: OK

## PT — specmall och baslinje.py

Tre regler lagda i `docs/ref/ko.md` i avsnittet `Specmall for nattens prompt`: ingen avstangd TLS (ingen **CERT_NONE**, verify=False, curl -k); mot produktionen bara de anrop specen raknar upp; radera eller gallra inget specen inte namner. `CLAUDE.md`: ny rad `- Specmall: docs/ref/ko.md.` och `Omfattar session 120\u2013248.` borttaget for att halla filen under 30000 byte (29994 byte). `scripts/baslinje.py`: `--head` ej langre `required` i argparse; utan flaggan laser skriptet `git rev-parse HEAD` och skriver `BASLINJE anvander HEAD <sha>` fore ovriga kontroller. Befintligt beteende med `--head` oforandrat. Nytt test `tests/test_baslinje_head_252.py` (2 tester): utan `--head` anvands `git rev-parse HEAD`; med `--head` anvands angiven sha.

```
tests/test_baslinje_head_252.py::test_utan_head_anvander_git_rev_parse_head PASSED [  7%]
tests/test_baslinje_head_252.py::test_med_head_anvander_angiven_sha PASSED [ 15%]
tests/test_baslinje.py::test_ratt_head_ger_ok PASSED                     [ 23%]
tests/test_baslinje.py::test_fel_head_ger_stopp PASSED                   [ 30%]
tests/test_baslinje.py::test_oren_katalog_ger_stopp PASSED               [ 38%]
tests/test_baslinje.py::test_deployfil_andrad_utan_kand_diff PASSED      [ 46%]
tests/test_baslinje.py::test_deployfil_med_kand_diff_slipper PASSED      [ 53%]
tests/test_baslinje.py::test_k_sh_ny_tar_bort_stopp PASSED               [ 61%]
tests/test_docs_storlek.py::test_claude_md_hogst_30000_bytes PASSED      [ 69%]
tests/test_docs_storlek.py::test_status_md_hogst_20000_bytes PASSED      [ 76%]
============================== 13 passed in 2.59s ==============================
```

Verifiering att baslinje.py nu laser HEAD utan `--head` (STOPP skrevs eftersom arbetskatalogen var smutsig under PT; detta ar fallet kommando i granskningen 2026-10-23T10:27:28Z):

```
# 2026-10-23T10:27:28Z $ python3 scripts/baslinje.py 
BASLINJE anvander HEAD 6371721e920a196341141b9737f989a55950c5f6
STOPP: arbetskatalogen ar inte ren
# exit: 1
```

Status: OK

## PU — avslut

Hela sviten mot nystartad server. Server startad med `bash scripts/k.sh bash scripts/server.sh start` (`SERVER OK`). Svit startad i bakgrunden (nohup) och vantad av med upprepade `sleep 500` + `tail` tills slutraden stod i loggen. 0 fel, 1 skip (samma skip som pa main sedan tidigare). Commit + push + spegla_docs + **granska** utford.

```
2602 passed, 1 skipped, 59 warnings in 1957.85s (0:32:37)
```

Commit + push:

```
[main efff8cb] feat(session252): specmallens tre nya regler + baslinje.py defaultar HEAD
To https://github.com/MaxWallin/StartKlart.git
   6371721..efff8cb  main -> main
```

Spegling av docs:

```
Speglat 34 filer till /Users/max/StartKlart/output/docs
```

Granska session 252:

```
SKREV /Users/max/StartKlart/output/granskning/252.md
```

Server stoppad; port 8000 fri:

```
stoppad
```

Fallna kommandon under session (ur `output/granskning/252.md`): endast `2026-10-23T10:27:28Z python3 scripts/baslinje.py exit=1` (verifiering av nya defaultet med smutsig arbetskatalog, se PT ovan).

VPS: ej kontrollerad.

Status: OK

## Forslag

1. Lagga `logs/STOPP` i `.gitignore` finns redan; overvag att lata `scripts/baslinje.py` utan `--head` endast skriva STOPP i ett `--strikt`-lage sa att en manuell "visa HEAD"-korning (som den som fallit i session 243, 244, 246) inte skriver STOPP och sedan sparrar hooken.
2. `scripts/granska.py` kan sortera fallna kommandon pa cmd forst och sedan tid, sa att samma kommando som fallit flera ganger samlas i granskningen.
3. En snabb avstamning av `requests`/`httpx`-anrop i `scripts/`-tradet mot regeln `Stang aldrig av TLS-verifiering` kan automatiseras med en `tests/test_tls.py` som grep:ar efter `verify=False` och `CERT_NONE` i spar av skriptfiler.

HEAD lokalt: `efff8cbe748a2d55042d8018c931ad1bd2095fb8`
origin/main: `efff8cbe748a2d55042d8018c931ad1bd2095fb8`
VPS: ej kontrollerad
