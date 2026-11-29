# Kort granskning session 424

## COMMITS
6a1034c 424: befintlig skorstens hojd matas in, ritas och provas mot NVI 3000; ingen sneddragning; rad i kontrollplan och kundguide

## FALLNA KOMMANDON
- 2026-11-06T14:52:10Z exit=1 ls /Users/max/StartKlart/tests/test_befintlig_skorsten_424.py
- 2026-11-06T15:02:30Z exit=1 python3 -m pytest tests/test_befintlig_skorsten_424.py -q
- 2026-11-06T15:03:54Z exit=1 python3 -m pytest tests/test_befintlig_skorsten_424.py::test_7_kontrollplan_har_nya_raden_bara_vid_befintlig -q
- 2026-11-06T15:07:29Z exit=4 python3 -m pytest tests/test_befintlig_skorsten_424.py tests/test_fasad_nvi3000_408.py tests/test_steg4_rader_414.py tes
- 2026-11-06T15:20:30Z exit=1 python3 -m pytest tests/test_docs_storlek.py -q

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_befintlig_skorsten_424.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## NY — baslinje och kontroll av berörda tester
## NZ — backend och ritning
## OA — fasadsteget, kontrollplan, kundguide
## OB — tester
## OC — bilder och avslut

## FORSLAG
1. Playwright-screenshotarna av fasadsteget hamnar på mellanläge (stegmätaren visar steg 1 men eldp4f-panelen är aktiv). Lägg till `document.querySelectorAll('.wiz-panel').forEach(p=>p.classList.remove('active'))` före `.active`-klassning i testhjälpare, så screenshotarna blir självförklarande.
2. När `befintlig_skorsten_hojd_over_tak_m` är satt och `rokkanal_typ='befintlig'`, kan backend även returnera `marginal_m_befintlig` i meta (hur många cm över/under krav) för att JS kan visa det i gula varningen istället för bara min-krav.
3. `scripts/bilder_424.py` har egen Playwright-setup som dubblerar `_oppna_steg4_befintlig` i test_befintlig_skorsten_424.py. En gemensam `tests/_playwright_hjalp.py` skulle minska drift mellan testbilder och tester.
