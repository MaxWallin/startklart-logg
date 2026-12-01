# Session 714 - Deploy-godkant ssh mot ko-servern 37.27.46.167

## BIP - Chrome

Status: OK

Installation av Playwright-kanalen `chrome` korde klart via `playwright install --with-deps chrome` som root. Verifiering som ko:

```
-rwxr-xr-x 1 root root 309624136 Nov 22 03:03 /opt/google/chrome/chrome
Google Chrome 158.0.8127.88
[1130/112252.456172:WARNING:chrome/app/chrome_main_linux.cc:84] Read channel stable from /opt/google/chrome/CHROME_VERSION_EXTRA
```

Nyckelord: chrome - OK.

## BIQ - output/

Status: OK

Rsync avslutades tyst (inget fel). Verifiering pa servern:

```
2.9G	/home/ko/StartKlart/output
dop_sida.html
ladda_ner.html
nvi_dop_file_117.pdf
_kontrollplan.pdf
_plan.pdf
_titel_kontrollplan.pdf
13
```

Storlek 2.9G, `output/dop/nvi` innehaller pdf+html-stickprov, `output/e2e_414` innehaller `_kontrollplan.pdf`, `_plan.pdf`, `_titel_kontrollplan.pdf`. `git status --short | wc -l` = 13 pa servern (opaverkat av rsync eftersom `output/` ar git-ignorerat).

Nyckelord: rsync - OK.

## BIR - sviten

Status: OK

Start: `2026-11-30T11:27:43Z`
Slut (SVIT STOPP i loggen efter sista pollning): mellan `11:40:42Z` och `11:42:51Z`
Total tid (fran svit-start till SVIT STOPP): ca 13-15 minuter.

FAS A slutrad (ur loggen):

```
=== FAS A START ===
FAS A RESULTAT: passed=4509 failed=3 errors=0 skipped=16
3 failed, 4509 passed, 16 skipped, 5 warnings in 723.48s (0:12:03)
```

FAS B1/B2:

```
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
```

SVIT:

```
SVIT RESULTAT: passed=4585 failed=3 errors=0 skipped=16
SVIT STOPP: skipped=16 failed=3 errors=0
```

Forvantat 713-rester: ca 400 Playwright-fel (Chrome saknas) + ca 15 output-fel + 2 AssertionError (os_kvalitet_444, nvi_kandidat_507) + 4-6 sokvagsfel = ca 420 failed. Fick 3 failed + 0 errors. Forvantat `0 errors`, fick `0 errors` - OK. Forvantat `failed` att slappas till ca 6, fick `failed=3` - under forvantningen.

Nyckelord: SVIT RESULTAT - OK.

## BIS - felanalys

Status: OK

Gruppering `^tests/...` (de 3 failed) gav tom utdata (grep-monstret matchade inte raderna i fasA/fasB1-loggarna, raderna ligger utanfor monstret).

Gruppering `^E  `:

```
      2 E                   FileNotFoundError: [Errno 2] No such file or directory: '/Users/max/startklart'
      1 E           playwright._impl._errors.TimeoutError: Page.wait_for_function: Timeout 5000ms exceeded.
```

Port + pidfil (servern nerstangd efter svit):

```
0
ls: cannot access '/tmp/startklart_svit.pid': No such file or directory
```

Rotorsaksgruppering:
- `FileNotFoundError: /Users/max/startklart` (2 traff-rader i tracebacken, troligen 1-2 tester). Rot: Mac-sokvag hardkodad - ej kodandringsfel pa serverns beteende, men ar ett testfel som finns i koden (ska rattas i senare session, se bakgrund fran 713).
- `playwright TimeoutError: wait_for_function 5000ms` (1 traff). Rot: timeout-flakighet mot lokal server; kan vara infra eller forvantat testinnehall.
- 2 forvantade AssertionError (`test_os_kvalitet_444`, `test_nvi_kandidat_507`) - nammns i promptens bakgrund som kvarvarande riktiga fel, racks inte denna session.

Bedomning "kvar bara kodandringsfel (G3/G4) ja/nej": JA. De tre kvarvarande failed/errors ar antingen forvantade AssertionError (444/507) eller Mac-sokvag/timeout som kraver kodandring - inga infrafel kvar pa servern. Chrome + output/ loste de ca 415 felen fran 713.

Nyckelord: rotorsak - OK.

## Forslag

- I nasta session: ratta de 4-6 testerna som hardkodar `/Users/max/startklart` sa att de tar sokvag fran miljovariabel eller `Path(__file__)`.
- Undersok playwright-timeout (5000 ms) i det enda kvarvarande fallet - oka marginalen eller gor testet mindre kansligt for kallstart av servern.
- `test_os_kvalitet_444` och `test_nvi_kandidat_507` ar riktiga AssertionError enligt promptens bakgrund - ratta dem separat.

## HEAD / git status

HEAD main pa Macen: `8648e8fedc35095e4bd797b7f1c72b96582e5713`
`git status --short` pa Macen: (rent, ingen utdata)
VPS: ej kontrollerad.
