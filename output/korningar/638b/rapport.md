# 638b - Testerna 227/228 foljer rivningsreglerna till servern

## BAP - ratta testerna
Status: OK (med AVVIKELSE nedan)

Redigerade tests/test_rivning_avgift_228.py: bytte `test_rivning_js_har_tre_avgiftsmeningar` till `test_avgiftsmeningar_ar_pa_servern_638` som raknar meningen i `startklart/rules/rivning_klass.py` och kontrollerar att den inte finns i `static/js/rivning.js`. Docstring namner 638.

Redigerade tests/test_rivning_bedomning_227.py: bytte `test_renderBedomning_logik_lagd_i_rivning_js` till `test_renderBedomning_logik_lagd_pa_servern_638`, som kontrollerar att `return 'fri'`, `return 'anm'`, `return 'lov'` finns i `startklart/rules/rivning_klass.py`, att `rivning.js` anropar `/api/rivning/klassificera` och inte innehaller de tre `legal_type = '...'`-tilldelningarna. Docstring namner 638.

```
2 files changed, 16 insertions(+), 8 deletions(-)
```

AVVIKELSE (BAP punkt 1): Specen forvantade 3 forekomster av `Avgift tas ut enligt kommunens taxa.` "som fore" i rivning_klass.py. Faktisk forekomst ar 2. Orsak: den tidigare rivning.js hade tva `lov`-grenar (rad 183 och 264 vid commit 5984e18) plus en `anm`-gren (rad 262). Nar logiken samlades i `_NASTA_STEG`-dicten blev det en per legal_type (lov, anm) = 2. Jag satte testets assertion till 2 eftersom det speglar dagens kallkod. Forvantat 3, fick 2.

## BAQ - prova och avslut
Status: OK

```
tests/test_rivning_klass_638.py ........................................ [ 52%]
................................................                         [100%]
=================== 92 passed, 9 skipped, 1 warning in 3.24s ===================
```

Commit och push:
```
[main 402a4cd] Tester 227/228 foljer rivningsreglerna till servern (638b)
 2 files changed, 16 insertions(+), 8 deletions(-)

To https://github.com/MaxWallin/StartKlart.git
   e973f4e..402a4cd  main -> main
```

HELA SVITEN KORS INTE (per spec).

## Forslag
- Lagg till en kommentar i `_NASTA_STEG` som forklarar att avgiftsmeningen medvetet ar en per legal_type (inte 3 som i gamla rivning.js), sa att framtida lasare inte forsoker "aterstalla" en duplikat.
- Om Max vill ha testet strikt mot "3 som fore": kor en justering i `_NASTA_STEG` som laggar till en explicit duplicerad nyckel - men det spar duplicerad affarslogik och rekommenderas inte.

HEAD main        : 402a4cd78ba97ef67e89c5ce991eda3b227b4a30
origin/main      : 402a4cd78ba97ef67e89c5ce991eda3b227b4a30
git branch       : main
VPS ej kontrollerad.

SAMLAT
