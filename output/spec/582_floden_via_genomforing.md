# 582 — Testfloden via genomforingssteget (efter 577) + stegmatarens etiketter pa mobil. Main, ingen deploy.

Bakgrund: output/korningar/580/rapport.md: tests/test_rattning_425.py (4 test) och tests/test_skorsten_nock_475.py::test_playwright_nvi_rad_fylls_med_taktackningen_dator faller sedan 577 - klick pa #eld-btn-gen gar nu till genomforingssteget (eldWizStep('g')) i stallet for direkt till fasadsteget, sa #eldp4f.active kommer aldrig. Produktkoden ar ratt; testernas flode ska ga via det nya steget.

## APR — andring
- git status, git log --oneline -3 (581 KLAR).
- I tests/test_rattning_425.py och tests/test_skorsten_nock_475.py: efter klick som leder till genomforingssteget, klicka 'Ja, rakt ovanfor' (eller behall vald) och Nasta (eldStep3gNext) innan #eldp4f.active vantas. Om hjalpfunktion finns i testfilen: lagg steget dar. Inga andra asserts andras.
- test_genomforing_steg_577.py::test_h_dotetiketter_unika_och_i_foljd_utan_fasad foll i 581 (fick [1..6], fasadsteget visas alltid): andra forvantan till [1,2,3,4,5,6].
- Stegmatarens etiketter (output/korningar/581/rapport.md): vid 375 px bryts orden mitt i ('Fastighe t', 'Genomforin g'). Ratta bara i static/css/main.css (mobil-mediaqueryn for .wp-label/.wp-step): inga ord far brytas mitt i (white-space:nowrap, ingen word-break). Ryms inte alla sex etiketter hela i 375 px med lasbar storlek (>= 9 px): visa etiketten bara under aktivt steg pa mobil (ovriga bara siffra). Ingen horisontell rullning. Hoj ?v= till 20261121e i static/index.html.
- Lagg till test i tests/test_genomforing_steg_577.py: l) vid 375x812 ar varje synlig .wp-label en enda rad (getClientRects().length == 1) och scrollWidth <= 375.

## APS — tester, avslut
- Skarmbild 375x812 dsf 2 av genomforingssteget till output/korningar/582/bilder/; oppna med Read och beskriv stegmataren.
- Kor tests/test_cacheversion_519.py, tests/test_rattning_425.py, tests/test_skorsten_nock_475.py, tests/test_genomforing_steg_577.py, tests/test_stegmatare_rokkanal.py, tests/test_justeringar_376.py.
- Kor darefter EN GANG bash scripts/svit.sh 582 (nohup & disown + sleep i forgrunden, PID-laset finns) for att visa att hela sviten ar gron infor deploy. Redovisa SVIT RESULTAT-raden. Fel: redovisa, ratta inte.
- Commit 'Tester via genomforingssteget, stegmatarens etiketter pa mobil (582)' och push. Rapport output/korningar/582/rapport.md, sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
