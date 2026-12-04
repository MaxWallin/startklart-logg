# Session 765 — rapport

## BOC — MATRIS last
Nyckelord: MATRIS
Status: OK

```
scripts/pilotklart.py:28  MATRIS: dict[str, dict[str, Any]] = {
scripts/pilotklart.py:309-336  '0114': { ..., 'kand_lucka': 'ej i pilot ...' }
git show 33a4619 -- tests/test_pilotklart_fasB_746.py:
- profil_kod = {kod for kod, _ in profil_kommuner()}
+ from startklart.kommuner.profil import alla_profiler
+ pilot_koder = {kod for kod, p in alla_profiler().items() if p.get('pilot')}
+ profil_kod = {kod for kod, _ in profil_kommuner()} & pilot_koder
```

## BOD — test aterstallt + 0127/0138 i MATRIS
Nyckelord: aterstallt
Status: OK (aterrullat i BOE)

```
diff --stat (fore checkout):
 scripts/pilotklart.py             | 54 +++++++++++++++++++++++++++++++++++++++
 tests/test_pilotklart_fasB_746.py |  4 +--
 2 files changed, 55 insertions(+), 3 deletions(-)
```

## BOE — svit + pilotklart --alla
Nyckelord: passed
Status: STOPP (AVVIKELSE: forvantat 3 KAND LUCKA, fick 1)

```
SVIT_FILER='tests/test_pilotklart_fasB_746.py' -> bash scripts/svit.sh 765
FAS A RESULTAT: passed=9 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=9 failed=0 errors=0 skipped=0
```

```
python3 scripts/pilotklart.py --alla (sista rader):
Totalt: 17/18 PASS, 0 FAIL, 1 KAND LUCKA
rapport.txt -> /Users/max/StartKlart/output/pilotklart/rapport.txt
kontroll.pdf -> /Users/max/StartKlart/output/pilotklart/kontroll.pdf

Forvantat 17 PASS, 0 FAIL, 3 KAND LUCKA (0114, 0127, 0138).
Fick 17/18 PASS, 0 FAIL, 1 KAND LUCKA (bara 0114).
0127 och 0138 saknas i config/testfastigheter.csv (18 rader totalt), och
den filen ingar inte i tillatna andringar enligt spec.
AVVIKELSE -> spec: 'Annat: git checkout -- . och STOPP.'
```

```
git checkout -- . (exit 0, inget utdata)
git status:
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
```

## BOF — Commit + push
Nyckelord: SAMLAT
Status: EJ KÖRD (BOE STOPP; speccens AVVIKELSE-regel)

## pytest-slutrad
```
FAS A RESULTAT: passed=9 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=9 failed=0 errors=0 skipped=0
```

## Playwright-slutrad
EJ KÖRD (inget Playwright i spec)

## HEAD
```
HEAD lokalt : 05fd8184d16e9a45777bcc273242f22a174a7e10
origin/main : 05fd8184d16e9a45777bcc273242f22a174a7e10
VPS         : EJ KÖRD (inget mot servern i spec)
```

## Forslag
- Lagg till 0127 (Botkyrka) och 0138 (Tyreso) som rader i
  `config/testfastigheter.csv` innan MATRIS kompletteras. Da ger
  `python3 scripts/pilotklart.py --alla` 17 PASS, 0 FAIL, 3 KAND LUCKA
  som speccen forvantar. Alternativt uppdatera speccens forvantning
  till "17/18 PASS, 0 FAIL, 1 KAND LUCKA" (dvs 0127/0138 kommer in i
  MATRIS men ingenting korer dem). Antingen vagen kraver en ny session
  som vidgar tillatna andringar.
- Testforsvagningen fran 33a4619 star kvar i
  `tests/test_pilotklart_fasB_746.py::test_matris_tacker_alla_profil_kommuner`
  efter git checkout. Testet ar inte aterstallt till versionen fran 88ba5cb.
