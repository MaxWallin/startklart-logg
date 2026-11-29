# Kort granskning session 574

## COMMITS
3d72146 Planritning: cirkel bort, Innervagg-etikett utanfor, alltid PDF (574)

## FALLNA KOMMANDON
- 2026-11-20T20:26:18Z exit=2 grep -n JARVEN\\\|Järven\\\|lidingo_jarven\\\|lidingo-jarven /Users/max/StartKlart/scripts/e2e_prod_573/kor.py /Users/ma
- 2026-11-20T20:27:21Z exit=1 python3 -m pytest tests/test_planritning_574.py -q
- 2026-11-20T20:29:48Z exit=2 bash /Users/max/StartKlart/scripts/vack_neon.py

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_planritning_574.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AOO — kartlaggning
Status: OK
## AOP — andringar
Status: OK
## AOQ — tester, bilder, avslut
Status: OK

## FORSLAG
- `ax.set_title('Planritning \u2013 %s (skala 1:100)\n%s' ...)` i `planritning_inomhus.py:1292-1293` har hardkodat "1:100". Nar auto_skala valjer 1:125 visas namnrutan ratt (1:125) men rubriktexten blir vilseledande. Byt titeln till `skala 1:%d` % s.
- Overvag att lyfta auto_skala-logiken in i `_choose_paper_planritning` (returnera (paper, w, h, scale)) och uppdatera `tests/test_skala_pdf.py`-raderna som forvantar None for 30x30 m. I dagslaget kravs opt-in-flaggan for att inte broja de existerande testerna.
- `_falt_skalor(_bilagekrav, 'plan')` kan tvinga en specifik skala; om kommunkrav i framtiden anger ex. 1:50 kan en jatte-byggnad fortfarande faila. Fundera pa om `auto_skala` ska overrida explicit kommunskala eller inte.
