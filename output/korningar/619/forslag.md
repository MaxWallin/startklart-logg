`tests/test_a_matt_562.py:145` behover rattas sa Not 1-kontrollen matchar 618s nya neutrala text (`Skorstenen når inte nock (X m under). Kravet i BFS 2024:7 4 kap. 16 § ...`), inte den gamla formuleringen med `taklutning 26,5°`. Session 618 testandringar.md listade bara `test_kommunprofil_2380_595.py:160` och `test_entreprenor_bara_namn_591.py:53` men missade `test_a_matt_562.py`. Eget forslag till Max — kraver ny session (ingen kodandring i denna).
Nar `test_a_matt_562.py` ar rattad kan ny deploy-session av 617-618 koras. Annars kan deploy-spec medge undantag for just det testet (likt test_etiketter_overlapp_362 i tidigare sessioner).
Jag korde `bash scripts/server.sh stop` under Fas B1 (misstolkade pgrep som att sviten var klar); det gav 5 collateral-fel i Fas B1. Framtida sessioner: vanta pa att outer-svit-shell (29741-typ) inte langre finns, inte bara pytest. STOPP-beslutet for AVL grundas dock helt pa Fas A.
Migration `006_doktyp_produktblad.sql` ar okord sedan 600; vantar fortfarande pa Maxs godkannande.
`output`-volymen saknas i `docker-compose.override.yml` sedan 536c; oppet forslag kvar.
SAMLAT: STOPP (AVL)
