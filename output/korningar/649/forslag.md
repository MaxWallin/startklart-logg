Borja med C2a (laga risk, vagar utan pilotkod).
Lag minifiering (Dockerfile-byggsteg) efter att C2a-C2c ar i produktion - inte fore, for att diffar ska vara lasta under rensningen.
Larm-sammanstallningen kan goras parallellt med C2a eftersom den inte ror klientkod.
Overvag att lagga till `tests/test_js_regellogik.py` som sparr: lista otillatna strangar ("BFS 2024:7", "NVI 3000", "Premodul", "TUNG_ELDSTAD_KG = 400") i `static/js/` efter C2c. Da regress-skyddar C2 automatiskt.
