# Rapport session 735

## BLD - rattning

Status: OK. Nyckelord: PASS.

Rattning i `scripts/pilotklart.py:valider_svar`: nar API-svarets etjanst.falt saknar falt_med_id och MATRIS forvantar > 0, lases kommunprofilens `eldstad.etjanst_svar` via `startklart.kommuner.profil.las_profil` (samma kalla som kundguiden sedan 717). Antalet jamfors som `falt + byggnadstyp + fasadfraga + fritext_falt` mot MATRIS. Om `fasad_paverkas_invandig` forvantas kontrolleras att profilens `fasadfraga` finns. MATRIS har inte sankts. Tillagd test: `test_valider_svar_profilfallback_pass` (parametriserad over 0123/0163/0186/2380) och `test_valider_svar_profilfallback_antal_matchar_matris`.

Pilotklart-korning (11 pilot-kommuner i MATRIS: 11/11 PASS). 7 icke-pilotkommuner fran session 694 FAIL med "Okand kommun_kod i MATRIS" (forandras inte i denna session, CSV/MATRIS inte andrade).

```
Totalt: 11/18 PASS
  ✓ 0160 (Täby) LAHÄLL 12:9
  ✓ 0188 (Norrtälje) MARUM 8:32
  ✓ 0162 (Danderyd) MENJA 6
  ✓ 0117 (Österåker) MARGRETELUND 13:4
  ✓ 0115 (Vallentuna) HACKSTA 1:14
  ✓ 0163 (Sollentuna) EREMITEN 20
  ✓ 0123 (Järfälla) VIKSJÖ 5:43
  ✓ 0186 (Lidingö) JÄRVEN 3
  ✓ 2380 (Östersund) MÅSEN 6
  ✓ 2580 (Luleå) ERSNÄS 18:22
  ✓ 2321 (Åre) LIEN 3:18
  ✗ 0191 SJUDARGÅRDEN 1:102   Okand kommun_kod i MATRIS: 0191
  ✗ 0139 FINNSTA 1:232        Okand kommun_kod i MATRIS: 0139
  ✗ 0184 PRÄSTKRAGEN 2        Okand kommun_kod i MATRIS: 0184
  ✗ 0183 LÖVSÅNGAREN 6        Okand kommun_kod i MATRIS: 0183
  ✗ 0114 GRIMSTA 26:6         Okand kommun_kod i MATRIS: 0114
  ✗ 0187 SKARPÖ 1:86          Okand kommun_kod i MATRIS: 0187
  ✗ 0380 STORVRETA 56:2       Okand kommun_kod i MATRIS: 0380
```

```
python3 -m pytest -q tests/test_pilotklart.py
36 passed, 1 warning in 9.62s
```

Forvantat: 11/11 i MATRIS. Fick: 11/11 i MATRIS (plus 7 pre-existing FAIL utanfor MATRIS fran 694). Hela sviten kordes inte (endast skript/test-andring utanfor produkten).

## BLE - commit

Status: OK. Nyckelord: SAMLAT.

```
[main 74a04cd] Ko 735: pilotkontrollen laser etjanst_svar ur kommunprofilen
 2 files changed, 97 insertions(+), 21 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   2df5d6c..74a04cd  main -> main
```

## Forslag

- MATRIS i `scripts/pilotklart.py` kompletteras med de 7 nya kommunerna som lades in i `config/testfastigheter.csv` i session 694 (0191, 0139, 0184, 0183, 0114, 0187, 0380) sa att pilotklart kan verifiera dem ocksa — annars kommer rapporten alltid visa 11/18 PASS. Alternativt: separera MATRIS-kommuner fran CSV:n.
- Nar formeln `falt + byggnadstyp + fasadfraga + fritext_falt` jamfors mot MATRIS ar den kanslig: om nagon lagger till t.ex. `byggstart` i profilen rakar inte raknat att oka ett steg i taget. Overvag att lagga till en explicit `etjanst_svar_matris_antal` i profilen sa att kallan ar exakt, i stallet for att MATRIS och profil halls i synk via en lokalt harkodad formel.

## HEAD

- HEAD lokalt: `74a04cd8aa1dc7f1bcc159036e65a0c204992f0e`
- origin/main: `74a04cd8aa1dc7f1bcc159036e65a0c204992f0e`
- git status: clean
- VPS och startklart-ko: ej kontrollerade.
