# Kort granskning session 735

## COMMITS
74a04cd Ko 735: pilotkontrollen laser etjanst_svar ur kommunprofilen

## FALLNA KOMMANDON
- 2026-12-01T17:25:32Z exit=2 grep -n etjanst_svar /Users/max/StartKlart/startklart/kundguide.py
- 2026-12-01T17:35:59Z exit=1 python3 -c $'\nimport json\nfor kod in [\'0160\',\'0117\',\'0186\',\'2380\',\'2321\',\'2580\']:\n    try:\n        d = j
- 2026-12-01T17:39:23Z exit=1 python3 /Users/max/StartKlart/scripts/pilotklart.py --ut /Users/max/StartKlart/output/korningar/735/pilotklart

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_pilotklart.py (HEAD)
  + ny: assert not falt_fel, 'profilfallback for %s gav falt-fel: %s' % (kod, falt_fel)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BLD - rattning
Status: OK. Nyckelord: PASS.
## BLE - commit
Status: OK. Nyckelord: SAMLAT.

## FORSLAG
- MATRIS i `scripts/pilotklart.py` kompletteras med de 7 nya kommunerna som lades in i `config/testfastigheter.csv` i session 694 (0191, 0139, 0184, 0183, 0114, 0187, 0380) sa att pilotklart kan verifiera dem ocksa — annars kommer rapporten alltid visa 11/18 PASS. Alternativt: separera MATRIS-kommuner fran CSV:n.
- Nar formeln `falt + byggnadstyp + fasadfraga + fritext_falt` jamfors mot MATRIS ar den kanslig: om nagon lagger till t.ex. `byggstart` i profilen rakar inte raknat att oka ett steg i taget. Overvag att lagga till en explicit `etjanst_svar_matris_antal` i profilen sa att kallan ar exakt, i stallet for att MATRIS och profil halls i synk via en lokalt harkodad formel.
