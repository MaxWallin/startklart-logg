# 638b - Testerna 227/228 foljer rivningsreglerna till servern

Bakgrund: 638 (output/korningar/638/rapport.md) flyttade _rvRakna och regeltexterna fran static/js/rivning.js till startklart/rules/rivning_klass.py (krav i specen). Svit passed=4441 failed=2: tests/test_rivning_avgift_228.py::test_rivning_js_har_tre_avgiftsmeningar och tests/test_rivning_bedomning_227.py::test_renderBedomning_logik_lagd_i_rivning_js laser rivning.js. Avsikten med testerna (tre avgiftsmeningar; fri/anm/lov-logik finns) ska behallas men pekas mot servermodulen. Gren main, HEAD e973f4e. Ingen deploy.

## BAP - ratta testerna
1. test_rivning_js_har_tre_avgiftsmeningar: rakna 'Avgift tas ut enligt kommunens taxa.' i startklart/rules/rivning_klass.py (forvantat 3, som fore) och kontrollera att meningen INTE finns i static/js/rivning.js. Byt namn pa testet sa det beskriver serverplatsen; docstring namner 638.
2. test_renderBedomning_logik_lagd_i_rivning_js: kontrollera att legal_type 'fri'/'anm'/'lov' satts i rivning_klass.py och att rivning.js anropar /api/rivning/klassificera och inte innehaller de tre tilldelningarna. Byt namn pa motsvarande satt.
Inga andra filer andras.

## BAQ - prova och avslut
pytest tests/test_rivning_avgift_228.py tests/test_rivning_bedomning_227.py tests/test_rivning_klass_638.py. HELA SVITEN KORS INTE (kors i deployen). Commit 'Tester 227/228 foljer rivningsreglerna till servern (638b)', push. Rapport till output/korningar/638b/rapport.md. Sist: HEAD main, origin/main, git branch --show-current, raden SAMLAT. VPS ej kontrollerad.
