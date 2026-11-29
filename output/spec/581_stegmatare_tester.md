# 581 — Stegmataren efter 577/580: aterstall synligheten, rakna om testerna. Main, ingen deploy.

Bakgrund: output/korningar/580/rapport.md (SAMLAT: STOPP, main 7a1d2ba). 580 gjorde fasadsteget dolt nar !fasadPanelAktivt - det var INTE begart och strider mot tidigare beslut (test_stegmatare_rokkanal::test_stegmataren_har_alltid_..._steg_under_kundflode). Numreringen 1..n utan dubbletter ar ratt.

## APP — andring
- git status, git log --oneline -3 (main 7a1d2ba eller senare).
- Aterstall i static/js/wizard.js (eldStegmatareSynka) att fasadsteget visas som fore 580 (samma villkor som i 18eb61a / 1bd74fc). Behall numreringen 1..n i foljd utan dubbletter, och 580:s CSS (bredd 375, valt lage, gummiband, hjalptext). Visa diffen mot 18eb61a for wizard.js.
- Hoj ?v= till 20261121d i static/index.html.

## APQ — tester, avslut
- Uppdatera tests/test_stegmatare_rokkanal.py och tests/test_justeringar_376.py: forvanta sex steg i kundflodet (Fastighet, Uppgifter, Planritning, Genomforing, Fasad, Handlingar) numrerade 1-6, och samma synlighetsregel som fore 580. Andra bara de asserts som galler antal steg/numrering; inget annat.
- Kor: tests/test_stegmatare_rokkanal.py, tests/test_justeringar_376.py, tests/test_genomforing_steg_577.py, tests/test_cacheversion_519.py. test_genomforing_steg_577 h-testet (utan fasad [1..5]) far da falla om fasaden alltid syns: redovisa, andra inte (ratt i 582).
- Skarmbild 375x812 dsf 2 av genomforingssteget till output/korningar/581/bilder/; oppna med Read och beskriv stegmataren (alla etiketter hela, ingen rullning).
- Commit 'Stegmatare: fasadsteget som fore 580, tester sex steg (581)' och push. Rapport output/korningar/581/rapport.md, sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
