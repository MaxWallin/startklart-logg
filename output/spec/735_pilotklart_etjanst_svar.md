# Session 735 - Pilotkontrollen laser e-tjanstens falt ur kommunprofilen (etjanst_svar) dar data/byggr saknar etjanst_falt. Testverktyg, ingen produktandring.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BLD, BLE, exakt de och inga andra.

## Bakgrund
733: pilotkontrollen 7/11. FAIL 0123/0163/0186/2380 ('etjanst.falt med falt_id: forvantade N, fick 0') eftersom scripts/pilotklart.py:valider_svar bara laser API-svarets etjanst.falt (byggs ur startklart/data/byggr/<kod>.json:etjanst_falt, finns bara for 0115/0117/0160/0162/0188). Sedan 717 bygger kundguiden tabellen ur startklart/data/kommuner/<kod>.json:eldstad.etjanst_svar (alla 10). Kunden far komplett tabell (733 BKY). Se output/korningar/733/rapport.md forslag 4a.

## BLD - rattning
I scripts/pilotklart.py: nar API-svarets etjanst.falt ar tomt, validera i stallet mot kommunprofilens eldstad.etjanst_svar (las_profil eller samma laddning som kundguide.py anvander): samma antal falt som MATRIS forvantar, och ett fasad_paverkas-falt finns. Forvantningarna i MATRIS far inte sankas. Tillatna filer: scripts/pilotklart.py, tests/test_pilotklart.py (bara tillagg av test for den nya kallan; inga befintliga forvantningar sanks). Ingen andring i startklart/, static/, data/.
Kor: bash scripts/k.sh python3 scripts/pilotklart.py --ut output/korningar/735/pilotklart (forvantat 11/11; annat: redovisa varje FAIL med orsak) och python3 -m pytest -q tests/test_pilotklart.py. Hela sviten kors INTE (bara skript/test-andring utanfor produkten).
Nyckelord: PASS.

## BLE - commit
En commit pa main 'Ko 735: pilotkontrollen laser etjanst_svar ur kommunprofilen', push.
Nyckelord: SAMLAT.
