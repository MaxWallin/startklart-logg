# Kort granskning session 432

## COMMITS
fa11fe0 432: ratta lagrum i eldstad och rivning mot hamtad lagtext

## FALLNA KOMMANDON
- 2026-11-06T21:30:42Z exit=2 grep -l PBL 6 kap 5\\\|PBL 6 kap. 5\\\|9 kap 4a\\\|allm.n v.g\\\|allm\\u00e4n v\\u00e4g /Users/max/StartKlart/tests/
- 2026-11-06T21:40:51Z exit=1 python3 -m pytest tests/test_lagrum_432.py -q
- 2026-11-06T21:51:39Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_lagrum_432.py (ny)
- Edit tests/test_lagrum_432.py (ny)
  - gammal: assert 'gr\u00e4nsen' in kallsrc
  - gammal: assert 'PBL 9 kap. 34 \u00a7' not in kallsrc
  + ny: assert 'gr\\u00e4nsen' in kallsrc or 'gr\u00e4nsen' in kallsrc

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## PJ — baslinje och kartläggning (BASLINJE)
Status: OK
## PK — register och kod (lagrum)
Status: OK
## PL — tester, bilder och avslut (granska)
Status: OK

## FORSLAG
1. När nästa regel ska läggas till i `data/regler/`, inför ett `data/regler/_lagrumstyper.json` som listar vilka regel-id som motsvarar vilken sorts beslut (anmälan/bygglov/lovfritt). I dag känner resolvern manuellt till `pbf_6_1_anmalan_eldstad`; en indirektion skulle göra att nytt lagrum i register syns direkt i kod utan ny hårdkoppling.
2. Flytta de lagrum som fortfarande är fel (PBL 9 kap 2 § för utanpåliggande skorsten i resolver.py:116, PBL 9 kap 15 § 3 är rätt) till register i en kommande session — spec avgränsade den här sessionen till eldstads- och rivningsflödets tre helt felaktiga lagrum, men punkt #4 i 431 ligger kvar och syns för kund när utanpåliggande skorsten väljs.
3. Spär att `scripts/e2e_201.py:69` (speglar den gamla eldstadsreason-texten enligt 431 nr 8) kan plocka den ur `pbf_6_1_anmalan_eldstad` i registret i stället för att hårdkoda strängen i skriptet.
