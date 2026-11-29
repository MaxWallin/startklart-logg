# 632 - Steg 1 kopieringsskydd del B: kommunkrav bara det formularet anvander + tak per pilotkod

Bakgrund: Max 2026-11-25 prio 1. Kartlaggning output/korningar/630/rapport.md (AXN.1, AXN.3), del A 631 (startklart/skydd/spar.py: pilotkod_id, klient_ip). Gren main, HEAD ce13f2d. Ingen deploy. Utan pilotkod-id (PILOTSPARR av, tester, lokal korning) ska allt fungera som i dag: inget tak.

## AXV - kommunkrav-urval
1. GET /api/actions/kommunkrav/{kod} (actions.py:59-68) returnerar hela profilen. Kartlagg med grep vilka nycklar och delnycklar static/js (eldstad.js, rivning.js, solceller.js, ui.js, wizard.js) och tester faktiskt laser ur svaret (ELD_KOMMUNKRAV m.fl.); redovisa nyckel -> fil:rad.
2. Svaret byggs av en vitlista i ny funktion i startklart/skydd/urval.py: bara nycklar/delnycklar som anvands. Allt annat (t.ex. bilagor.kalla, interna falt, regeltexter som klienten inte visar) skickas inte. Osaker: behall nyckeln och redovisa.
3. Okand eller ogiltig kod ger samma svar som i dag. _grund ska inte kunna hamtas som kod (404).

## AXW - tak per pilotkod
Ny modul startklart/skydd/tak.py, in-memory per process (som mejl/logg.py), nollstalls per dygn (Europe/Stockholm). Konstanter i startklart/config/__init__.py (inte config/ i roten): TAK_GENERERINGAR_PER_DYGN=40, TAK_KOMMUNER_PER_DYGN=12 (olika kommunkoder i kommunkrav + generate), kan overridas med miljovariabel.
- Kontrolleras bara nar spar.pilotkod_id(request) finns.
- Over tak: HTTP 429 med JSON {'fel': 'tak', 'meddelande': <Dagens grans for pilotkoden ar nadd. Kontakta StartKlart om du behover fler. - med riktiga svenska tecken a-ring/a-prick/o-prick, skrivna som \u-escapes i Python>} och logg '[spar] tak typ=... kod=<hash>'.
- Hookas in i kommunkrav (kommuner) och i samma generate-routes som 631 AXR (genereringar). /api/eldstad/forvarm och fasad_forhandsvisning raknas inte.
- Frontend: visa meddelandet om 429 i det felomrade som redan finns i eldstad.js for serverfel (minsta mojliga andring, ingen ny layout). Redovisa fil:rad.

## AXX - prova
Ny testfil tests/test_skydd_632.py (TestClient, monkeypatch pilotkod_id, inga natverksanrop): (1) kommunkrav-svaret for 0160, 2321, 2580 innehaller alla nycklar fran AXV.1 och inga utanfor vitlistan; (2) _grund ger 404; (3) utan pilotkod-id: 100 anrop utan 429; (4) med pilotkod-id: generering nr 41 ger 429, kommun nr 13 ger 429, ny dag nollstaller (monkeypatch av datumfunktionen).
pytest: tests/test_skydd_632.py, tests/test_skydd_631.py, tests/test_kommunprofil_571.py, tests/test_grundprofil_620.py, tests/test_kommunprofil_2321_615.py, tests/test_kommunprofil_2580_596.py, tests/test_kommunprofil_2380_595.py, tests/test_kundguide_j2.py. Starta lokal server (bash scripts/server.sh, KUNDFLODE=1) och kor tests/test_frontend_kontrakt.py. Redovisa X passed per fil. HELA SVITEN KORS INTE.

## AXY - avslut
En commit per del (AXV, AXW) pa main, meddelanden borjar 'Skydd 632', push. Rapport enligt CLAUDE.md till output/korningar/632/rapport.md med git show --stat per commit. Sist: HEAD main, origin/main, git branch --show-current, raden SAMLAT. VPS ej kontrollerad.
