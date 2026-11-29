# Kort granskning session 552

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-16T09:51:30Z exit=1 env MEJL_TRANSPORT=mock python3 -m pytest tests/test_mejl_kund_542.py tests/test_amne_548.py -rs

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AHQ — forkontroll
OK.
## AHR — deploy
## AHS — kontroll efter deploy
## AHT — dokumenten
## AHU — avslut

## FORSLAG
- **Rotorsak kund_*.eml-fallen (542/548):** Testerna soker ny `kund_*.eml` i `output/mock_mejl/` efter en API-genererad skickning, men hittar bara den gamla filen fran 2026-11-16 07:33 UTC. 545-rapportens AHU-avsnitt (sist i 545) har redan dokumenterat samma rotorsak: `startklart/config/__init__.py:26` satter `_SRC = dirname(abspath(__file__))` i paket-subdir `startklart/config/`, sa `OUTPUT_DIR = _SRC/../output` = `startklart/output/`, medan `startklart/mejl/utskick.py:83-85` skriver mock-mejl till `startklart/../../output/mock_mejl/` = repo-rotens `output/mock_mejl/`. `_run_dir_for` i testerna och API:et letar pa olika platser. Ratta `OUTPUT_DIR = os.path.join(_SRC, '..', '..', 'output')`. (Max avgor; 545 Forslag punkt 2.)
- Kor omkorningen av 552-deployen nar OUTPUT_DIR-buggen ar fixad och de tre testerna gar grona i sviten.
- `test_skorsten_nock_475` + `test_steg3_355` gick grona vid andra forsoket — fortsatt instabila under belastning, men inte blockerande.
- Eventuellt lagga till `test_mejl_kund_542` och `test_amne_548` i den sektion med kanda instabila undantag (som 362/355/463) sa framtida deployer i sviten slipper direktstopp — men bara efter OUTPUT_DIR-fixen, annars dolls en riktig bugg.
