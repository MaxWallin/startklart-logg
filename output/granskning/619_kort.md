# Kort granskning session 619

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-23T19:15:55Z exit=1 pgrep -fl svit.sh
- 2026-11-23T19:44:28Z exit=1 bash -c ps -p 29741 -o pid\,stat\,command 2\>\&1 \| head -2\; echo ---\; pgrep -fl \"svit\\\|pytest\"
- 2026-11-23T20:07:33Z exit=1 pgrep -fl svit_619
- 2026-11-23T20:07:33Z exit=1 pgrep -fl svit_619
- 2026-11-23T20:07:33Z exit=1 pgrep -fl svit_619

## SVITEN
- 2026-11-23T19:42:39Z  10 skipped (hel svit)
- 2026-11-23T19:43:28Z  10 skipped (hel svit)
- 2026-11-23T19:43:36Z  10 skipped (hel svit)
- 2026-11-23T19:44:40Z  10 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AVL — forkontroll
Status: **STOPP** (orsak: Fas A har 1 failed test som INTE är i STOPP-regelns tillåtna lista `tests/test_etiketter_overlapp_362.py` eller `tests/test_skorsten_nock_475.py` — fallet är `tests/test_a_matt_562.py::test_562c_not1_taklutning_fran_nockhojd_med_genomforing`). Nyckelord: passed.
## AVM — deploy
Status: **EJ KORD** (orsak: AVL STOPP; spec-regeln: "Sviten EXAKT EN GANG ... STOPP-regel ... allt annat: STOPP"; inget mer mot servern per regel).
## AVN — kontroll efter deploy
Status: **EJ KORD** (orsak: AVM EJ KORD).
## AVO — dokumenten
Status: **EJ KORD** (orsak: AVM EJ KORD; inga docs-andringar nar deploy inte skedde).
## AVP — avslut
Status: **OK**. Nyckelord: granska.

## FORSLAG
- `tests/test_a_matt_562.py:145` behover rattas sa Not 1-kontrollen matchar 618s nya neutrala text (`Skorstenen når inte nock (X m under). Kravet i BFS 2024:7 4 kap. 16 § ...`), inte den gamla formuleringen med `taklutning 26,5°`. Session 618 testandringar.md listade bara `test_kommunprofil_2380_595.py:160` och `test_entreprenor_bara_namn_591.py:53` men missade `test_a_matt_562.py`. Eget forslag till Max — kraver ny session (ingen kodandring i denna).
- Nar `test_a_matt_562.py` ar rattad kan ny deploy-session av 617-618 koras. Annars kan deploy-spec medge undantag for just det testet (likt test_etiketter_overlapp_362 i tidigare sessioner).
- Jag korde `bash scripts/server.sh stop` under Fas B1 (misstolkade pgrep som att sviten var klar); det gav 5 collateral-fel i Fas B1. Framtida sessioner: vanta pa att outer-svit-shell (29741-typ) inte langre finns, inte bara pytest. STOPP-beslutet for AVL grundas dock helt pa Fas A.
- Migration `006_doktyp_produktblad.sql` ar okord sedan 600; vantar fortfarande pa Maxs godkannande.
- `output`-volymen saknas i `docker-compose.override.yml` sedan 536c; oppet forslag kvar.
SAMLAT: STOPP (AVL)
