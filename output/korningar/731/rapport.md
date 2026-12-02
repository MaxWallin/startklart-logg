# Rapport session 731 - Ko-servern: orsak och rattning for 444/507/Playwright-timeout

Kord lokalt pa Macen. Inga kodandringar gjorda. Lokalt gront. Servern ar inte kontaktad (ingen ssh/scp/rsync/deploy per spec).

Spec-storlek: 2830 bytes (matchar prompten).

## BKS - orsak

Status: OK

Nyckelord: orsak.

Underlag ur tidigare korningar pa startklart-ko:

713 (fore rsync):

```
      1 tests/test_os_kvalitet_444.py AssertionError
      1 tests/test_nvi_kandidat_507.py AssertionError
      1 E               AssertionError: assert False
      1 E                +  where False = exists()
      1 E                +    where exists = PosixPath('/home/ko/StartKlart/output/dop/dryrun_502.csv').exists
      1 E               AssertionError: spar-drift.md: hanvisning till icke-existerande fil: output/spar/drift/LAGE.md
```

714 (efter rsync av output/):

```
      2 E                   FileNotFoundError: [Errno 2] No such file or directory: '/Users/max/startklart'
      1 E           playwright._impl._errors.TimeoutError: Page.wait_for_function: Timeout 5000ms exceeded.
```

### 1) test_os_kvalitet_444 - AssertionError

Orsak: **fil saknas i rsync-kopian pa servern.** Produktkoden (dvs testet) ar inte plattformsberoende. Testet `test_varje_kallhanvisning_fil_pekar_pa_existerande_fil` iterar `docs/os/kategorier.json` och letar efter alla `` `<sokvag>` `` i varje md-fil, och assertar `sti.exists()`. Mac har filerna; servern bara om de rsync:ats.

Bevis lokalt:

```
MISSING: 0
```

De 22 refererade filer som INTE ar sparade i git (och alltsa maste rsync:as separat):

```
  config/playwright_mcp.json
  lokal_hemligt/pilotkod_e2e.txt
  output/beslutslogg.md
  output/natt/backlog.md
  output/os_444/andringar.md
  output/os_444/kallkontroll.py
  output/spar/affar/LAGE.md
  output/spar/affar/beslut_affar.md
  output/spar/affar/inkorg.md
  output/spar/drift/LAGE.md
  output/spar/drift/inkorg.md
  output/spar/fakta/LAGE.md
  output/spar/fakta/inkorg.md
  output/spar/produkt/LAGE.md
  output/spar/produkt/beslut_produkt.md
  output/spec/104_flygbild_forslagen.md
  output/spec/107_flygbild_fast_token_810.md
  output/spec/109_sokruta_fyra_horn.md
  output/spec/112_dold_produkt_mejltext.md
  output/spec/442_os_kunskapsindex.md
  output/spec/444_os_index_kvalitetspass.md
  output/spec/START_ny_chatt_2026-11-06.md
```

`.gitignore` bekraftar: `output/`, `config/playwright_mcp.json`, `lokal_hemligt/` ar ignorerade.

Plattformsexperiment (LC_ALL=C TZ=UTC PYTHONHASHSEED=0) lokalt pa Mac - inget gjorde testet rott:

```
16 passed in 0.29s
```

(16 = 3 tester i 444 + 13 tester i 507.)

Python 3.12 finns lokalt (`/usr/local/opt/python@3.12/bin/python3.12`) men saknar pytest; `python3.12 -m pytest ...` gav `No module named pytest`. Ingen global paketinstallation enligt spec. Bygger inte venv (det kraver natverk).

### 2) test_nvi_kandidat_507 - AssertionError

Orsak: **fil saknas i rsync-kopian.** `test_dryrun_502_finns_och_har_4_rader` korer `assert DRYRUN_502.exists()` dar `DRYRUN_502 = ROT / 'output' / 'dop' / 'dryrun_502.csv'`. Filen finns i Mac, men ar gitignored (`output/`). 713:s log visar exakt denna assertion mot servern.

Bevis lokalt:

```
tests/test_nvi_kandidat_507.py::test_dryrun_502_finns_och_har_4_rader PASSED
```

`ls` pa Mac bekraftar att filen finns:

```
/Users/max/StartKlart/output/dop/dryrun_502.csv
/Users/max/StartKlart/output/dop/dryrun_502.md
```

### 3) Playwright-timeout 5000 ms (714)

Orsak: **Kan inte lokaliseras exakt.** Loggen pa Macen innehaller bara rotorsaksraden (`playwright._impl._errors.TimeoutError: Page.wait_for_function: Timeout 5000ms exceeded.`). Grep-monstret som extraherar `^tests/.../*.py:<rad>: <errortyp>` returnerade tom utdata i 714:

```
# 2026-11-30T11:42:49Z $ ssh ko@37.27.46.167 grep ... /tmp/svit_714.log.fasA /tmp/svit_714.log.fasB1 ...
# exit: 0
```

Tester som anvander `timeout=5000` i `wait_for_function` (kandidater):

```
tests/test_skorstenslista_ofiltrerad_512.py:121,131 - 'window._KUNDFLODE === <x>', 'ELD_KOMMUNKRAV !== null'
tests/test_paket_a_466.py:56,65 - 'window._KUNDFLODE === true', 'ELD_KOMMUNKRAV !== null'
tests/test_visa_skorsten_472.py:116,126 - 'window._KUNDFLODE === <x>', 'ELD_KOMMUNKRAV !== null'
tests/test_skorstenar_ofiltrerade_500.py:208,218 - 'window._KUNDFLODE === <x>', 'ELD_KOMMUNKRAV !== null'
```

Alla ar tidiga JS-variabelkontroller (KUNDFLODE-toggle / kommunkrav fetch). Pa en langsammare Chromium-start kan 5 s vara tajt. Lokalt (Mac + Chromium) under sviten hinner alla - 0 timeouter i /tmp/svit_731.log.fasA + .fasB1 + .fasB2.

Bevis lokalt (ingen timeout):

```
grep -i "TimeoutError\|wait_for_function" /tmp/svit_731.log.fasA /tmp/svit_731.log.fasB1 /tmp/svit_731.log.fasB2
(ingen utdata)
```

## BKT - rattning

Status: OK

Nyckelord: passed.

### 1) test_os_kvalitet_444 - ingen kodandring

Orsaken ar `fil saknas pa servern`, inte plattformsberoende. Per spec: *ingen kodandring*. Foreslag till servern: rsync som i 714 racker (hel `output/` + undantag natdiagnos/netlog/jsonl/ko/.DS_Store). Vill man vara sakrare pa att alla 22 refererade filer kommer med, inkludera ocksa `config/playwright_mcp.json` och `lokal_hemligt/pilotkod_e2e.txt` (ej gitignored sida av rsync).

### 2) test_nvi_kandidat_507 - ingen kodandring

Samma orsak. Rsync av `output/` (som i 714) tar med `output/dop/dryrun_502.csv`. Ingen kodandring.

### 3) Playwright-timeout - ingen kodandring an

Per spec: *hoj INTE i blindo*. Utan serverlogg som pekar ut testfil och rad kan vi inte sta for en motivering. Foreslag: fasta serverloggen (lagga till `-rN --tb=short` i svit.sh:s pytest-anrop, eller plocka ut FAILED-raden fran `/tmp/svit_NNN.log.fasA` i rapporten), kor svit igen pa servern, sedan hoja timeout pa den utpekade raden till samma som ovriga wait_for_function i samma fil (10000) med motivering.

Lokal svit (bash scripts/svit.sh 731):

Pytest-slutrad Fas A:

```
4658 passed, 21 skipped, 51 warnings in 1585.69s (0:26:25)
```

Pytest-slutrad Fas B1 (kundflode, Playwright-tunga tester):

```
74 passed, 22 warnings in 116.88s (0:01:56)
```

Pytest-slutrad Fas B2 (samtidighet):

```
2 passed in 9.33s
```

Svit sammanraknad:

```
FAS A RESULTAT: passed=4658 failed=0 errors=0 skipped=21
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4734 failed=0 errors=0 skipped=21
SVIT STOPP: skipped=21 failed=0 errors=0
```

(`SVIT STOPP` triggas av `skipped=21 > 10` i svit.sh - inte av failures/errors.)

## BKU - commit

Status: OK (ingen commit).

Nyckelord: SAMLAT.

Inga filer andrade - ingen commit, ingen push.

```
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
```

### Foreslagna kommandon for ssh-jobb 732 (Max godkanner separat)

Ordagrant, att kora pa startklart-ko (ko@37.27.46.167) fran Macen:

```
# 1. Macen: rsync output/ och otrackade refererade filer.
rsync -a --exclude=natdiagnos/ --exclude='*netlog*' --exclude='*.jsonl' --exclude=ko/ --exclude=.DS_Store /Users/max/StartKlart/output/ ko@37.27.46.167:/home/ko/StartKlart/output/
rsync -a /Users/max/StartKlart/config/playwright_mcp.json ko@37.27.46.167:/home/ko/StartKlart/config/playwright_mcp.json
rsync -a /Users/max/StartKlart/lokal_hemligt/pilotkod_e2e.txt ko@37.27.46.167:/home/ko/StartKlart/lokal_hemligt/pilotkod_e2e.txt

# 2. Servern: pull senaste main, kor svit.
ssh ko@37.27.46.167 'cd /home/ko/StartKlart && git fetch origin main && git checkout main && git pull --ff-only origin main && bash scripts/svit.sh 732'
ssh ko@37.27.46.167 'until grep -q "^SVIT RESULTAT" /tmp/svit_732.log; do sleep 20; done; grep -E "RESULTAT|STOPP" /tmp/svit_732.log | tail -8'

# 3. Servern: om Playwright-timeout aterkommer, extrahera testnamnet.
ssh ko@37.27.46.167 'grep -B1 "TimeoutError: Page.wait_for_function" /tmp/svit_732.log.fasA /tmp/svit_732.log.fasB1 | head -40'
ssh ko@37.27.46.167 'grep -E "^FAILED|^tests/.*FAILED" /tmp/svit_732.log.fasA /tmp/svit_732.log.fasB1 | head -20'
```

Det tredje steget ger nasta session (733) exakt fil+rad for Playwright-timeouten sa att vi kan hoja timeouten med motivering, utan att gissa.

## Forslag

- Lagg till ett preflight-grep i svit.sh (eller eget skript) som bryter tidigt om nagon av de 22 referenserna i `docs/os/*.md` saknas lokalt. Ger samma felmeddelande for alla miljoer (Mac, server) och visar exakt vilken fil.
- Lagg samman `/tmp/svit_NNN.log.fasA` + `.fasB1` + `.fasB2` till `/tmp/svit_NNN.log.full` i slutet av svit.sh sa att en enda grep hittar FAILED-raden med fil+rad.
- `test_os_kvalitet_444.test_varje_kallhanvisning_fil_pekar_pa_existerande_fil` provar aven refs i `output/natt/backlog.md` etc. Overvag att hoja felmeddelandet sa att det sager "saknas (gitignored - rsync?)" nar filen ligger under en gitignored mapp, for snabbare rotorsaksanalys.

## HEAD / git status

- HEAD lokalt (main): `3d271afa8d9e184ec6ae2242c15f108f7683fce1`
- origin/main: `3d271afa8d9e184ec6ae2242c15f108f7683fce1`
- git status: `nothing to commit, working tree clean`
- VPS och startklart-ko: ej kontrollerade (per spec).
