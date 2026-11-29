# Session 645 — Not 1 bara for ny skorsten, inte befintlig

## BBH — rattning

Not 1 och '(se not 1)'-hanvisningen skrivs inte langre vid rokkanal_typ=befintlig. Oforandrat for ny invandig och utanpaliggande.

- `startklart/generators/fasadritning.py` `_bygg_not1_text()`: ny tidig return `if d.get('rokkanal_typ') == 'befintlig': return None`.
- `_rita_matt_vy()`: ny parameter `med_not1_hanvisning=True`. Mattlinjens text 'Skorstenen under nock X m' far '(se not 1)' bara nar flaggan ar sann.
- Bada anroparna (`_rita_vy_lang` rad 1558 och `_rita_vy_gavel` rad 1680) skickar `med_not1_hanvisning=(d.get('rokkanal_typ') != 'befintlig')`.

Nyckelord: Not 1.

```
$ grep -n "Not 1\|se not 1" startklart/generators/fasadritning.py
320:        if med_not1_hanvisning:
321:            _under_text += ' (se not 1)'
1339:    return ('Not 1: Skorstenen n\u00e5r inte nock (' + _fmt(under)
1797:            if txt.startswith('Not 1: '):
1798:            txt = txt[len('Not 1: '):]
1799:            grupper.append(('Not 1', [txt]))
```

Status: OK

## BBI — tester

Nya tester i tests/test_fasad_befintlig_eldstad_642.py:
- `test_645_befintlig_under_nock_utan_not1`: LAHALL 12:9 befintlig, skorsten_y_m=1.0, befintlig_skorsten_hojd_over_tak_m=1.0. Bada bladen saknar 'Not 1' och 'se not 1', innehaller 'Befintlig skorsten'.
- `test_645_ny_invandig_under_nock_har_not1`: samma geometri men rokkanal_typ='invandig'. Minst ett blad innehaller 'Not 1'.

Riktade korningar (642 + spec-lista + alla *.py med 'not 1'):
```
$ python3 -m pytest tests/test_fasad_befintlig_eldstad_642.py tests/test_befintlig_skorsten_424.py tests/test_lahall_vyer_449.py tests/test_a_matt_562.py tests/test_fasadritning_tva_blad_501.py tests/test_not_under_nock_618.py tests/test_not_under_nock_496.py tests/test_not_layout_496b.py -q
90 passed, 8 skipped, 6 warnings in 113.44s (0:01:53)
```

Full svit (bash scripts/svit.sh 645):
```
FAS A RESULTAT: passed=4375 failed=0 errors=0 skipped=10
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4451 failed=0 errors=0 skipped=10
```

PNG-renderingar i output/korningar/645/ (lasta med Read):
- `F02_befintlig_under_nock_sida2.png`: gavel, skorsten 0,61 m under nock (Skorstenens topp 4,31 m), mattlinje 'Skorstenen under nock 0,61 m' UTAN '(se not 1)'. Anmarkningar innehaller 'Befintlig skorsten: 1,0 m over taktackningen (uppmatt)', 'Krav i detta fall: minst 1,2 m ... (fall 2)' och 'Uppfyller inte kravet'. INGEN 'Not 1'-grupp.
- `F02_ny_invandig_under_nock_sida2.png`: samma byggnad, ny invandig skorsten. Mattlinje 'Skorstenen under nock 0,61 m (se not 1)' och anmarkningar innehaller 'Not 1'-grupp. Streckad invandig rokkanal + Eldstad-ruta ritas.

Nyckelord: passed.

Status: OK

## BBJ — avslut

```
$ git log --oneline -1
a850dcd Skordare 645: Not 1 skrivs inte for befintlig skorsten
$ git push origin main
   a44bf21..a850dcd  main -> main
```

Nyckelord: SAMLAT.

Status: OK

## Forslag

- E2E-provbild `output/e2e_prod_644/3_Fasadritning_au_befintlig_sida2.png` som Max refererade i spec visar den gamla motstridiga texten; nar 644b eller senare rullas kan den regenereras for att verifiera. Sker i nasta kundfloodes-deploy — ingen atgard denna session.

## HEAD

- HEAD main lokalt: a850dcd
- origin/main: a850dcd
- git status: ren
- VPS: ej kontrollerad

SAMLAT
