# Rapport 753 — 0114 Upplands Vasby ej valbar (pilot false)

## BNB — 0114 av

Nyckelord: ej valbar

Andringar:

- `startklart/data/kommuner/0114.json:145` — `"pilot": true` -> `"pilot": false` (bara det faltet).
- `static/js/kommuner.js:297` — '0114' borttagen ur `PILOTKOMMUNER` (18 -> 17 koder).
- `scripts/pilotklart.py:335` — `kand_lucka` uppdaterad till 'ej i pilot - vantar ritmotor sektion/gavel (Max 2026-12-02); sektionsritning och gavelfasad genereras ej av StartKlart (ritningsgap, kartlaggning_0114 2026-12-01)'.
- `static/index.html` — cacheversion `20261202a` -> `20261202b` (alla 12 referenser).

Ovriga 17 pilotkommuner (0115, 0117, 0123, 0139, 0160, 0162, 0163, 0183, 0184, 0186, 0187, 0188, 0191, 0380, 2321, 2380, 2580) oforandrade.

```
$ bash scripts/k.sh git diff --stat fac9d6c..78e2d5f
 scripts/pilotklart.py                         |   2 +-
 startklart/data/kommuner/0114.json            |   2 +-
 static/index.html                             |  24 ++--
 static/js/kommuner.js                         |   2 +-
 tests/fixtures/kommunprofil_baslinje_571.json | 184 ++++++--------------------
 tests/test_etjanst.py                         |   2 +-
 tests/test_kommunprofil_571.py                |   6 +-
 tests/test_kundguide_fasB_745.py              |   2 +-
 tests/test_pilotkommuner_180.py               |   4 +-
 tests/test_rivning_pilot_223.py               |   2 +-
 10 files changed, 63 insertions(+), 167 deletions(-)
```

Status: OK — 0114 ar nu pilot false och ej med i PILOTKOMMUNER (17 koder).

## BNC — pilotkontroll

Nyckelord: PASS

```
$ bash scripts/k.sh python3 /Users/max/StartKlart/scripts/pilotklart.py --alla --ut /Users/max/StartKlart/output/korningar/753/pilotklart
...
Totalt: 17/18 PASS, 0 FAIL, 1 KAND LUCKA
rapport.txt -> /Users/max/StartKlart/output/korningar/753/pilotklart/rapport.txt
kontroll.pdf -> /Users/max/StartKlart/output/korningar/753/pilotklart/kontroll.pdf
```

0114 Upplands Vasby markerad [KAND LUCKA]: "ej i pilot - vantar ritmotor sektion/gavel (Max 2026-12-02); sektionsritning och gavelfasad genereras ej av StartKlart (ritningsgap, kartlaggning_0114 2026-12-01)".

Forvantat: 17 PASS + 0114 KAND LUCKA, 0 FAIL. Fick: 17 PASS + 0114 KAND LUCKA, 0 FAIL.

Status: OK

## BND — tester, commit

Nyckelord: SAMLAT

Riktade tester fore sviten:

```
$ bash scripts/k.sh python3 -m pytest tests/test_kommunprofil_571.py tests/test_rivning_pilot_223.py tests/test_pilotkommuner_180.py tests/test_etjanst.py tests/test_pilotklart_fasB_746.py tests/test_kundguide_fasB_745.py tests/test_kommunnamn_241.py --no-header -q
60 passed, 2 skipped, 1 warning in 6.95s
```

Testandringar (diff per fil):

- `tests/test_pilotkommuner_180.py`: `_TEXT` och `_PILOT_NAMN` tappar 'Upplands V\\u00e4sby' (18 -> 17 namn).
- `tests/test_etjanst.py`: pilottexten i `test_okand_kommun_422_pilottext` tappar 'Upplands V\\u00e4sby'.
- `tests/test_kommunprofil_571.py`: `test_varje_profil_validerar` och `test_pilotkommuner_och_text_ordagrant` tappar '0114' + 'Upplands V\\u00e4sby' ur sina listor/text (18 -> 17 koder).
- `tests/test_rivning_pilot_223.py`: `test_pilotkommunerna_har_fem_koder` tappar '0114' (18 -> 17 koder).
- `tests/test_kundguide_fasB_745.py:102`: `assert p['pilot'] is True` -> `is False` (foljer direkt av 0114 ej pilot).
- `tests/fixtures/kommunprofil_baslinje_571.json`: regenererad via `scripts/kommunprofil_baslinje_571.py`. 0114:s `i_pilotkommuner` false och `krav_eldstad` faller tillbaka till default (eftersom profilen med pilot=false inte langer kommer med i `_eldstad_ur_profiler()`). Pilotkommuner-listan 17 koder, pilotkommuner_text utan 'Upplands V\\u00e4sby'.

Svit (EN gang):

```
$ bash scripts/k.sh bash /Users/max/StartKlart/scripts/svit.sh 753
pid=33663
logg=/tmp/svit_753.log
$ bash scripts/k.sh grep '^SVIT RESULTAT\\|FAS.*RESULTAT' /tmp/svit_753.log
FAS A RESULTAT: passed=4785 failed=1 errors=0 skipped=21
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4861 failed=1 errors=0 skipped=21
```

Ensamt fail i Fas A: `tests/test_etiketter_overlapp_362.py::test_iphone_oinzoomat_mitt_ingen_overlap` — kand instabil (iphone_oinzoomat i spec-listan). Rerun via SVIT_FILER:

```
$ bash scripts/k.sh env SVIT_FILER=tests/test_etiketter_overlapp_362.py bash /Users/max/StartKlart/scripts/svit.sh 753r
pid=41929
logg=/tmp/svit_753r.log
$ bash scripts/k.sh grep '^SVIT RESULTAT' /tmp/svit_753r.log
SVIT RESULTAT: passed=4 failed=0 errors=0 skipped=0
```

Playwright-separat slutrad: inte korda enskilt i denna session (Playwright-testerna i test_pilotkommuner_180 skippas utan server; de riktade kordes via FastAPI TestClient).

Commit + push:

```
$ bash scripts/k.sh git commit -m 'Ko 753: 0114 Upplands Vasby ej valbar tills ritmotor sektion/gavel (17 pilotkommuner)'
[main 78e2d5f] Ko 753: 0114 Upplands Vasby ej valbar tills ritmotor sektion/gavel (17 pilotkommuner)
 10 files changed, 63 insertions(+), 167 deletions(-)
$ bash scripts/k.sh git push origin main
To https://github.com/MaxWallin/StartKlart.git
   fac9d6c..78e2d5f  main -> main
```

Status: OK

## Forslag

- `startklart/generators/kundguide.py:120` har `_VIKT_UR_PRODUKTBLAD_KOMMUNER` kvar med '0114'. Rodet ar oatkomligt sa lange 0114 inte ar pilot (API:t 422:ar fore kundguiden byggs), men ar inkonsekvent mot ovriga Fas B. Lamnad orord i denna session for att inte rora kundguide-text (spec: "kundguide behalls"). Ett framtida pass kan rensa om 0114 inte kommer tillbaka snart.
- Fasta `.claude/skills/ko-och-specmall` - denna PAGAR stod kvar i `/Users/max/StartKlart/output/ko/753/PAGAR` hela sessionen (korrekt), men hade varit tryggare om vakten ocksa skrev KLAR efter avslutad session via launchd; i dag kvarstar bara PAGAR (och ingen KLAR) for session 753 tills nagon jobbar vidare pa kon.

## Slutstatus

```
$ bash scripts/k.sh git rev-parse HEAD
78e2d5f7fb3110cb180bb96ec0c9f439127ea8a1
$ bash scripts/k.sh git rev-parse origin/main
78e2d5f7fb3110cb180bb96ec0c9f439127ea8a1
$ bash scripts/k.sh git status
On branch main
Your branch is up to date with 'origin/main'.

Untracked files:
	logs/server.pid

nothing added to commit but untracked files present
```

VPS och startklart-ko ej kontrollerade (inte i scope).
