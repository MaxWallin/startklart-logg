# Kort granskning session 362

## COMMITS
15b25fe fix(session362): planritning via route och etiketter

## FALLNA KOMMANDON
- 2026-11-02T18:06:46Z exit=1 python3 /Users/max/StartKlart/output/e2e_362/bilder_route.py
- 2026-11-02T18:19:09Z exit=1 python3 /Users/max/StartKlart/output/e2e_362/kontrollera_etiketter.py
- 2026-11-02T18:21:51Z exit=1 python3 /Users/max/StartKlart/output/e2e_362/kontrollera_etiketter.py
- 2026-11-02T18:25:42Z exit=1 python3 /Users/max/StartKlart/output/e2e_362/kontrollera_etiketter.py
- 2026-11-02T18:48:46Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_etiketter_overlapp_362.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## FI — planritning genom routen
Status: OK.
## FJ — etiketter på iPhone
Status: OK.
## FK — avslut
Status: OK.

## FORSLAG
1. `_eldJusteraEtikettOverlapp` är läsreaktiv (`getBoundingClientRect` tvingar layout per iteration). Den körs vid varje `eldDrawCanvas` — vid snabb klickning/dragning kan 4-6 forcerade reflow:er per sekund synas. Nytta: om prestanda blir kännbart, byt till en matematisk collision-pass (räkna canvas-pixels direkt). Risk: koden blir mer komplex och kräver att samma pixel-aritmetik görs både i browser och i tester.
2. `output/e2e_362/bilder_route.py` kopierar in `_CONTURA_I8` som konstant från session 356. Det borde vara en fixture via `/api/produkter/eldstad/modeller?varumarke=Contura`. Nytta: när Contura publicerar ett nytt EN 16510-id tar skripten det automatiskt. Risk: liten; produkt_id används bara i hjälpskript och exempel.
3. Rendering av `2_Planritning.pdf` från ZIP i tester (inte bara i hjälpskript) skulle säkra att PDF-vägen fungerar end-to-end genom route+zip+PyMuPDF. Dagens tester kallar `generate_planritning_inomhus_pdf` direkt. Nytta: fångar fel där route och generator divergerar (som (1) ovan). Risk: långsamma tester (kräver server).
