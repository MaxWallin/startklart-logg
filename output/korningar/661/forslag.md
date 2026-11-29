`test_c_hjalptext_syns_i_steg3_iphone_kf1` (tests/test_sidnamn_532.py:193) failade med w=0,h=0 pa hjalptext-elementet. Testet infordes 2026-11-14 (commit 7e5f0b2) och testar iPhone-kundflode steg 3. Inget i BCU/BCV rorde sidnamn, hjalptext eller det UI-flodet. Tva vagar framat:
(a) Lagg till 532 i scripts/svit.sh:s kanda instabila-lista (overgangsatgard) sa 661-patchen kan committas vid omtag.
(b) Debugga timingen i test_sidnamn_532 - antagligen behover testet vanta pa att hjalptext-elementet har fatt layout (ex. `wait_for_function(() => el.getBoundingClientRect().width > 0)`). Rota testet, inte koden.
Spec ovanstaende som 662: antingen bara "lagg 532 i kanda instabila + applicera output/parkerat_651/661/" (a) eller en bugfix av test_sidnamn_532 fore applicering av 661 (b).
