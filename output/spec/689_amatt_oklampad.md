# Session 689 - A-matt: matt fran eldstadens OKLAMPADE placering (som klienten). Pa main, ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BGI, BGJ, BGK, exakt de och inga andra.

## Bakgrund
687 (f75f165) lade 400 'A-mattet far vara hogst 6,0 m' i _parse_genomforing. Anroparna skickar placement EFTER _klampa_placement_till_inre (eldstad.py ca rad 1062-1073, 1198 och 1729-1736). Klienten (static/js/eldstad.js 815-821, 1897-1909) mater fran eldPlacement INNAN servern klampar. Klampas placeringen inat kan en riktig anvandare med genomforing pa exakt 6,0 m fa 400 felaktigt.
Facit: L raknas fran placement_x/placement_y SOM DE KOM IN (efter float-parse, fore klampning). Allt annat (ritning, _placement_m, _bygg_fasad_dict) anvander fortfarande klampade varden - oforandrat.

## BGI - kod
1. I _eldstad_body: spara de inkomna vardena (t.ex. _px_in, _py_in) fore klampningen och skicka dem som placement_x/placement_y till bada _parse_genomforing-anropen (ca 1071 och 1198).
2. I api_fasad_forhandsvisning: samma (px/py fore klampningen, ca rad 1729).
3. Redovisa diffen.
Nyckelord: oklampad.

## BGJ - tester
1. Tillagg i tests/test_amatt_grans_687.py (befintliga tester i filen andras inte):
   a) Hitta en polygon + placement dar _klampa_placement_till_inre returnerar klampad=True (t.ex. placement 0,05 m fran en vagg; redovisa fore/efter-varden).
   b) Genomforing pa L = 6,0 m fran den OKLAMPADE placeringen, men > 6,005 m fran den klampade: endpoint-anrop (samma monster som 687:s endpoint-test) ger INTE 400 for A-matt.
   c) L = 6,5 m fran den oklampade placeringen ger 400 med texten.
   Gar det inte att hitta ett fall dar b) skiljer klampad/oklampad: redovisa och testa bara c) + att anroparen skickar de inkomna vardena (monkeypatch av _parse_genomforing som spelar in argumenten).
2. Kor riktat: tests/test_amatt_grans_687.py + samma sex filer som i 687 (test_a_matt_562, test_fasad_a_matt_590, test_genomforing_steg_577, test_rattning_411, test_skorsten_hojd_559, test_planritning_565). Befintliga forvantningar andras inte.
Nyckelord: tester.

## BGK - svit och commit
1. Sviten EXAKT EN GANG: bash scripts/svit.sh 689. Redovisa SVIT RESULTAT.
2. Grona: commit 'Ko 689: A-matt mats fran oklampad placering' och push pa main. Inte grona: ingen commit, arbete till output/parkerat_689/, STOPP.
Nyckelord: SAMLAT.
