# 578 — Cacheversion: hoj ?v= efter 574 (deploy 575 STOPP i AOT). Main, ingen deploy.

Bakgrund: output/korningar/575/rapport.md: test_cacheversion_519::test_v_nyare_an_senaste_js_css_commit failar deterministiskt - 574 (3d72146) andrade static/js/eldstad.js utan att hoja ?v=20261119a i static/index.html. Deploy 575 korde darfor inget mot servern.

## APG — andring
- git status, git log --oneline -3 (main 314703b eller senare).
- grep -rn '?v=2026' static/ templates/ (om templates finns): redovisa alla forekomster.
- Byt varje ?v=20261119a (och ev. aldre ?v=-varden for js/css som test_cacheversion_519 kontrollerar) till ?v=20261121a. Inget annat andras. Inga tester andras.

## APH — tester, avslut
- Kor tests/test_cacheversion_519.py och alla testfiler som innehaller '20261119a' eller 'cacheversion' (grep -l under tests/). Faller ett test for att det forvantar det gamla vardet: andra inte, redovisa fil:rad och STOPP.
- Commit 'Cacheversion 20261121a efter 574 (578)' och push pa main. Rapport output/korningar/578/rapport.md, sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
