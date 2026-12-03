# Kort granskning session 757

## COMMITS
Gren: origin/natt/2026-12-03 (ur rapport.md)
16993a4 757 natt: logs/server.pid i gitignore + omprova_pass2 sedda-mangd

## FALLNA KOMMANDON
- 2026-12-03T00:03:03Z exit=1 bash -c python3 -m pytest -q tests/test_omprova_pass2_757.py

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_omprova_pass2_757.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BNO - gren (Status: OK)
## BNP - gitignore (Status: OK)
## BNQ - omprova_pass2 sedda-mangd (Status: OK)

## FORSLAG
- Fundera pa om `shutil.move` kan behova toleransvag nar namn redan finns i AVVISAD_DIR (idag kraschar flytten om fil finns dar). Inte foremal for 757; separat spec vid behov.
- scripts/server.sh kan sanera eventuell befintlig `logs/server.pid*` vid start sa den aldrig blir kvar efter krasch; separat spec.
