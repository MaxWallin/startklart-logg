# Kort granskning session 344

## COMMITS
ecca1a9 docs: kontroll av produktion (session 344)

## FALLNA KOMMANDON
- 2026-10-31T08:09:30Z exit=1 python3 /Users/max/StartKlart/output/e2e_prod_344/kor.py --bas https://startklart.ai --kommun 0160 --ut /Users/max/Start
- 2026-10-31T08:14:04Z exit=1 python3 /Users/max/StartKlart/output/e2e_prod_344/kor.py --bas https://startklart.ai --kommun 0162 --rokkanal befintlig 
- 2026-10-31T08:14:52Z exit=1 python3 /Users/max/StartKlart/output/e2e_prod_344/kor.py --bas https://startklart.ai --kommun 0162 --rokkanal befintlig 
- 2026-10-31T08:17:02Z exit=1 bash -c for k in 0160 0188 0115 0117 0162\; do echo \"=== \$k ===\"\; cat /Users/max/StartKlart/output/e2e_prod_344/\$k/
- 2026-10-31T08:17:55Z exit=1 python3 /Users/max/StartKlart/output/e2e_prod_344/extra/kor_bilder.py
- 2026-10-31T08:19:05Z exit=1 python3 /Users/max/StartKlart/output/e2e_prod_344/extra/kor_bilder.py
- 2026-10-31T08:20:09Z exit=1 python3 /Users/max/StartKlart/output/e2e_prod_344/extra/kor_bilder.py

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## CZ — forkontroll
Status: OK
## DA — kontroll i produktion
Status: AVVIKELSE (fem kommuner OK; Uven-sok hittade fastigheten men nasta steg visar "Uppgifter", inte ett separat kartsteg).
## DB — avslut
Status: OK

## FORSLAG
- `scripts/e2e_prod.py` foll fore anrop till `satt_pilotcookie` nar `--takform/vagghojd/taklutning/skorsten-over-nock` saknas, aven for kommuner dar fasadsteget inte ar relevant. Forslag: default-flaggor till `kor.py`-omslaget sa att alla fem kommuner alltid kan koras utan att pricka in flaggorna. Nytta: slipper fallet forsta forsoket; risk: ingen.
- Chrome `Page.goto Timeout` mot https://startklart.ai/ foll tva ganger pa 0162 efter fyra lyckade korningar i foljd (chrome-pöl + nätverk). Forslag: `kor.py` auto-provar en gang till med `wait_until='domcontentloaded'` och 30 s paus mellan korningar; eller `--retry 2` i e2e_prod.py. Nytta: fem-kommuns-korningen blir deterministisk; risk: ingen (bara retries).
- UVEN saknas i `config/testfastigheter.csv`. Forslag efter Maxs OK: lagg till rad `0188;UVEN 3;;max;2026-10-31`. Nytta: `test_faltordning_341.py:134` (och ev. kommande Uven-tester) slutar skippa i varje svit; risk: ingen om UVEN 3 ar lamplig for test.
