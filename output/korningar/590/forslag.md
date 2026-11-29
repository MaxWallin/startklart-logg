Lagga till ett e2e-test som ritar LAHALL 12:9 med en vriden polygon (OBB-vinkel 30 grader) och verifierar cos/sin-projektionen pa langsida och gavel samtidigt. Nuvarande test_b anvander lokala koordinater direkt; det verifierar matematiken men inte polygon->OBB-vagen.
Eldstad-sida (test_c) verifieras via `Eldstad`-textens x-position. Ett snavare test skulle plocka ut eldstadens rektangelkontur fran linjedata och jamfora med skorstenens rektangel, for att inte lita pa textpositionering.
SAMLAT: OK
