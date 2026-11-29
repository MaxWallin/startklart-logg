# Kort granskning session 443

## COMMITS
53a0301 443: rivningens bedomning foljer lagtexten, Vet ej + 45 § undantag

## FALLNA KOMMANDON
- 2026-11-07T09:54:23Z exit=2 grep -Pn PBL\|PBF\|plan- och bygg\|\\bBBR\\b\|\\bBFS\\b\|\\bEKS\\b\|\\bNVI\\b\|\\bSFS\\b\|Lag 20\|kap\\.\| kap \|§\|EN 1
- 2026-11-07T10:05:04Z exit=1 cat /Users/max/StartKlart/tests/test_docs_storlek.py
- 2026-11-07T10:05:09Z exit=1 ps -p 8705 -o stat=\,etime=\,%cpu=
- 2026-11-07T10:07:17Z exit=1 python3 -m pytest tests/test_regelgaranti_434.py::test_sparr1_inga_okanda_regelforekomster --tb=long
- 2026-11-07T10:10:32Z exit=1 wc -l /private/tmp/claude-501/-Users-max-StartKlart/423b601e-37bc-4072-895d-68f9450f6a48/tasks/bes3kl7o6.output
- 2026-11-07T10:16:05Z exit=1 python3 scripts/bilder_443.py

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_rivning_default_223.py (HEAD)
  - gammal: assert 'Byggnaden uppfördes utan bygglov' in src
  + ny: assert 'Byggnaden får uppföras utan bygglov i dag (t.ex. friggebod, attefallshus)' in src
- Write tests/test_rivning_ui_439.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## QN — baslinje och kartlaggning
Status: OK. Nyckelord: BASLINJE.
## QO — kod och register
Status: OK. Nyckelord: bedomning.
## QP — tester och bilder
Status: OK. Nyckelord: facit.
## QQ — avslut
Status: OK. Nyckelord: granska.

## FORSLAG
1. Hookens `_id_av_regelfil` returnerar `None` for alla filer under `data/regler/_sparrar/`, vilket gor att `Regelandring godkand: _kanda_forekomster` aldrig slar igenom — raden i spec-prompten ar effektlos i dag. Lagg till en gren i hooken sa att `_sparrar/kanda_forekomster` eller liknande kan tillatas via Regelandring godkand-raden. Da kan stale rad for `actions/__init__.py:224` ocksa tas bort och antalet (fortfarande 87) kan minskas.
2. `rivToggleInget` kallas bara vid klickevent, inte vid programmatisk kryssning. Det syns i bild 4 dar bada rutorna ar markerade. Om tester vill verifiera UI-tillstand kan `rv-lovfri.dispatchEvent(new Event('change'))` lagga till kallas i testen eller UI:ns onchange flyttas till en MutationObserver.
3. Att JS inte far innehalla PBL/plan-och-bygg/kap-strangar (regelmonster-sparren) tvingar bedomningstexten att alltid komma fran async /api/actions/resolve. UI visar dock en sync-kallad banner forst, utan reason. Om servern ar langsam eller offline blir reasontexten tom. Overvag att cacha lagrum_text + undantag_paragraf + utanfor_paragraf + anmalan_lagrum pa klienten via en liten API-endpoint eller en initial fetch vid startRivning.
