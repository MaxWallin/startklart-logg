# Kort granskning session 590

## COMMITS
488b1fc Fasad: A-matt projicerat per fasad (590)

## FALLNA KOMMANDON
- 2026-11-22T08:55:25Z exit=127 python -m pytest /Users/max/StartKlart/tests/test_fasad_a_matt_590.py -x
- 2026-11-22T09:01:18Z exit=1 python3 -m pytest tests/test_mejl_kund_541.py::test_c_server_avvisar_ogiltig_epost --tb=short -q
- 2026-11-22T09:05:14Z exit=1 python3 /Users/max/StartKlart/scripts/korningar/590_render.py
- 2026-11-22T09:05:18Z exit=1 python3 scripts/korningar/590_render.py
- 2026-11-22T09:06:52Z exit=1 git add startklart/generators/fasadritning.py tests/test_fasad_a_matt_590.py scripts/korningar/590_render.py output/korn

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_fasad_a_matt_590.py (ny)
- Edit tests/test_fasad_a_matt_590.py (ny)
  + ny: assert lbl_l is not None and '1,50' in lbl_l, lbl_l

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AQO — Kartlagg (projicerat)
Status: OK
## AQP — Ratta (A-matt)
Status: OK
## AQQ — Tester och bilder (F01.png)
Status: OK
## AQR — Avslut (SAMLAT)
Status: OK

## FORSLAG
- Lagga till ett e2e-test som ritar LAHALL 12:9 med en vriden polygon (OBB-vinkel 30 grader) och verifierar cos/sin-projektionen pa langsida och gavel samtidigt. Nuvarande test_b anvander lokala koordinater direkt; det verifierar matematiken men inte polygon->OBB-vagen.
- Eldstad-sida (test_c) verifieras via `Eldstad`-textens x-position. Ett snavare test skulle plocka ut eldstadens rektangelkontur fran linjedata och jamfora med skorstenens rektangel, for att inte lita pa textpositionering.
SAMLAT: OK
