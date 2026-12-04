# 768 - Avslutsrapport

## BOO - MATRIS-posterna (0114, 0127, 0138) + git status

MATRIS 0114 (Fas B, kand_lucka, fullstandig):
```
    '0114': {
        'namn': 'Upplands Vasby',
        'url': 'ekontoret.upplandsvasby.se/UVK-BYGG-PBL',
        'etjanst_falt_med_id': [...9 falt],
        'fasad_rokkanal_typer': ['invandig', 'utanpaliggande', 'befintlig'],
        'fasad_paverkas_invandig': 'Nej',
        'bilagor_format': 'separata',
        'bilagor_n_falt': 7,
        ...
        'fasad_check': False,
        'kand_lucka': 'ej i pilot - vantar ritmotor sektion/gavel ...',
    },
```

MATRIS 0127 och 0138 (fore BOP - minimala):
```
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

git status --short:
```
?? startklart/rules/sektion.py
?? tests/test_sektion_regel_767.py
```

HEAD = origin/main = ece1570 (fore commit).

Status: OK

## BOP - 0127/0138 fullstandiga + test_pilotklart forvantan

Varden tagna ur startklart/data/kommuner/0127.json och 0138.json (kartlaggningar 2026-12-02). Monster foljer 0184 (Solna, sokigo_byggr, eldstadsfalt:True). kand_lucka-strangen behalls. test_pilotklart.py uppdaterades med '0127','0138' i forvantat set.

Diff test_pilotklart.py:
```
@@ -39,6 +39,7 @@ def test_matris_har_alla_fem_kommuner():
         '0123', '0163', '0186', '2321', '2380', '2580',
         # Fas B (session 746): markerade kand_lucka tills pilot flyttar fram.
         '0184', '0380', '0183', '0139', '0187', '0191', '0114',
+        '0127', '0138',
     }
```

Snabbvalidering av MATRIS-strukturen:
```
tests/test_pilotklart.py ..                                              [100%]
============================== 2 passed in 0.32s ===============================
```

Status: OK

## BOQ - Hela sviten en gang

bash scripts/svit.sh 768 - kord en gang, utan omkorning.
```
FAS A RESULTAT: passed=4852 failed=0 errors=0 skipped=21
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4928 failed=0 errors=0 skipped=21
```

pilotklart --alla (python3 scripts/pilotklart.py --alla):
```
Totalt: 17/18 PASS, 0 FAIL, 1 KAND LUCKA
```
(0127/0138 ej listade - ej i config/testfastigheter.csv, pilot:false. Oforandrat.)

Status: OK

## BOR - Tva commits + push

```
[main 67c8bfb] Ko 768: MATRIS 0127/0138 fullstandiga + test_pilotklart forvantan
 2 files changed, 39 insertions(+)
[main 3be60cb] Ko 767: rules/sektion.py sektionsritning_niva (ingen kundpaverkan)
 2 files changed, 171 insertions(+)
 create mode 100644 startklart/rules/sektion.py
 create mode 100644 tests/test_sektion_regel_767.py
```

```
To https://github.com/MaxWallin/StartKlart.git
   ece1570..3be60cb  main -> main
```

git status efter push:
```
(ren)
```

Status: OK

## Avslutsrapport (CLAUDE.md-mall)

- Spec: /Users/max/StartKlart/output/spec/768_matris_svit_767commit.md (1920 bytes OK).
- Tillatna tester: bara forvantat set i test_matris_har_alla_fem_kommuner ("+0127","+0138"). OK.
- Nekat verktyg eller sparr av hook: Nej.
- HEAD lokalt: 3be60cb00bf44d6ba509e79a2fe43306e6dffa15
- HEAD origin/main: 3be60cb00bf44d6ba509e79a2fe43306e6dffa15
- HEAD VPS: ej berort (ingen deploy, inget mot servern).

pytest-slutrad (svit):
```
SVIT RESULTAT: passed=4928 failed=0 errors=0 skipped=21
```

Playwright-slutrad: ingen separat Playwright-korning utanfor sviten.

## Forslag

- Nar ritmotor sektion/gavel ar klar (0114 KAND LUCKA) kan 0114 tas med i testfastigheter och sviten ocksa inkludera 0127/0138 for e-tjanst-mockade kontroller.
- MATRIS-posterna for 0127/0138 anvander idag byggstart:None (matchar 0184/0114-monstret); nar pilot aktiveras: byt mot en dict som JSON:en beskriver (frivillig, format None) eftersom e-tjansten faktiskt har ett byggstart-falt.
- bilagor_kravs_ids for 0127 inkluderar inte 'fasadritning' (lage=kravs_om_ny_skorsten) och for 0138 inte 'fasadritning' (lage=kravs_om_utanpaliggande). Nar kand_lucka-flaggan tas bort behovs kanske en separat markering for villkorligt-kravs.
