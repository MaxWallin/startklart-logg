# Kort granskning session 620

## COMMITS
Gren: origin/natt/2026-11-24 (ur rapport.md)
cf45c40 620: nationell grundprofil + niva per kommun (steg 1 plan 290)

## FALLNA KOMMANDON
- 2026-11-23T20:15:29Z exit=2 grep -l \"pilot\": true /Users/max/StartKlart/startklart/data/kommuner/
- 2026-11-23T20:16:48Z exit=127 python -m pytest tests/test_kommunprofil_571.py tests/test_kommunprofil_572.py tests/test_kommunprofil_2321_615.py tests
- 2026-11-23T20:17:37Z exit=2 python3 /Users/max/StartKlart/scripts/granska.py --session 620
- 2026-11-23T20:18:02Z exit=1 cat /Users/max/StartKlart/startklart/data/kommuner/_grund.json

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_grundprofil_620.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AVQ - grundprofil
Status: OK
## AVR - prova
Status: OK
## AVS - avslut
Status: OK

## FORSLAG
Steg 2 (nasta session): borja flytta `fasad_text`, `filtyper`, `skalor` till `_grund.json` nar kommunerna faktiskt har samma varde, och plocka bort det ur kommunprofiler som da blir identiska. Infor samtidigt konsumenter av `niva(kod)` - t.ex. for att styra utseende/strikthet i framtida steg (1=standard, 2=verifierad, 3=verifierad-i-granskning). Fylla `max_mb` + `dop_skorsten.niva` i `_grund.json` med riktiga varden sa snart `_sparrar/undantag.json` eller en kalla finns. Infor `borttag`/`tillagg` i `slaihop()` nar forsta kommun behover det. Komplettera med `niva` for ovriga 279 kommuner vid steg 2b.
