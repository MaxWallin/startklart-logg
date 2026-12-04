# Session 765b — Ratta testforsvagningen fran 763

## BOC — MATRIS
Nyckelord: MATRIS

```
0114 i MATRIS (scripts/pilotklart.py rad 309-336): har 'kand_lucka' fran 757.

git show 33a4619 -- tests/test_pilotklart_fasB_746.py:
 def test_matris_tacker_alla_profil_kommuner():
-    profil_kod = {kod for kod, _ in profil_kommuner()}
+    from startklart.kommuner.profil import alla_profiler
+    pilot_koder = {kod for kod, p in alla_profiler().items() if p.get('pilot')}
+    profil_kod = {kod for kod, _ in profil_kommuner()} & pilot_koder
     saknade = profil_kod - set(MATRIS.keys())
     assert not saknade, 'MATRIS saknar profilkommuner: %s' % saknade
```
Status: OK

## BOD — aterstallt
Nyckelord: aterstallt

```
tests/test_pilotklart_fasB_746.py (test_matris_tacker_alla_profil_kommuner):
aterstalld exakt till 88ba5cb-versionen (filter mot alla_profiler borttaget).

scripts/pilotklart.py (MATRIS): +12 rader
  '0127': { 'namn': 'Botkyrka', 'url': 'service.botkyrka.se/BYGGPBL',
            'plattform': 'sokigo_byggr',
            'kand_lucka': 'Fas C, pilot false (763)' },
  '0138': { 'namn': 'Tyreso', 'url': 'minut.tyreso.se/TYR-BYGG-PBL',
            'plattform': 'sokigo_byggr',
            'kand_lucka': 'Fas C, pilot false (763)' },
```
Status: OK

## BOE — passed
Nyckelord: passed

```
SVIT_FILER='tests/test_pilotklart_fasB_746.py' bash scripts/svit.sh 765b
FAS A RESULTAT: passed=9 failed=0 errors=0 skipped=0
SVIT RESULTAT:  passed=9 failed=0 errors=0 skipped=0

python3 scripts/pilotklart.py --alla:
Totalt: 17/18 PASS, 0 FAIL, 1 KAND LUCKA (0114)
rapport.txt -> output/pilotklart/rapport.txt
```
Forvantat 17 PASS, 0 FAIL — stammer. 0127/0138 saknar testfastighet och kors ej.
Status: OK

## BOF — SAMLAT
Nyckelord: SAMLAT

```
[main ece1570] Ko 765b: MATRIS tacker 0127/0138 (ej pilot), test 746 aterstallt
 2 files changed, 13 insertions(+), 3 deletions(-)

To https://github.com/MaxWallin/StartKlart.git
   05fd818..ece1570  main -> main

HEAD lokalt: ece1570c4eab715bfbce82c5f68793e80a1fd70f
origin/main: ece1570c4eab715bfbce82c5f68793e80a1fd70f
VPS: ej kontrollerat (spec: 'Inget mot servern, ingen deploy')
```

Diff (lagd till i MATRIS efter 0114):
```python
    '0127': {
        'namn': 'Botkyrka',
        'url': 'service.botkyrka.se/BYGGPBL',
        'plattform': 'sokigo_byggr',
        'kand_lucka': 'Fas C, pilot false (763)',
    },
    '0138': {
        'namn': 'Tyreso',
        'url': 'minut.tyreso.se/TYR-BYGG-PBL',
        'plattform': 'sokigo_byggr',
        'kand_lucka': 'Fas C, pilot false (763)',
    },
```
Status: OK

## Forslag

- 0127/0138 saknar testfastighet i config/testfastigheter.csv. Nar de blir pilot bor rader laggas till och fulla MATRIS-entries byggas efter samma monster som Fas B-kommunerna (etjanst_falt_med_id, bilagor_falt_rubriker, bilagor_kravs_ids, byggstart, sista_knapp, eldstadsfalt, fasad_check), inte den minimala kand_lucka-skalen som satts har.
