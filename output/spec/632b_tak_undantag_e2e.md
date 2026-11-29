# 632b - Tak: undantag for e2e-pilotkoden (fore deploy 631+632)

Bakgrund: 632 (startklart/skydd/tak.py) satter tak 40 genereringar och 12 kommuner per pilotkod och dygn. Deployens kontroll efter deploy (e2e_prod, requests med e2e-pilotkoden ur lokal_hemligt/pilotkod_e2e.txt) gor fler an 40 genereringar (619c-dagen: 79) och skulle fa 429. Gren main, HEAD ffc360d. Ingen deploy.

## AXZ - undantag
1. tak.py: miljovariabeln TAK_UNDANTAG = kommaseparerade pilotkod-id (heltal eller strang som pilotkod_id returnerar). Pilotkod-id i listan raknas aldrig mot tak. Tom/saknas: inga undantag. Las variabeln vid varje kontroll (sa omstart inte kravs i test).
2. Nytt skript scripts/pilotkod_id.py: laser koden ur lokal_hemligt/pilotkod_e2e.txt (visas aldrig), slar upp id via pilotkod_store (Neon bara SELECT; kor vack_neon.py forst) och skriver BARA id pa en rad. Hittas ingen aktiv kod: skriv 'saknas', exit 2.
3. Kor skriptet en gang och redovisa utdata (bara id).

## AYA - prova
Utoka INTE befintliga testfiler; ny testfil tests/test_skydd_632b.py: (1) id i TAK_UNDANTAG: 100 genereringar och 20 kommuner utan 429; (2) annat id: 41:a ger 429; (3) TAK_UNDANTAG tom: som 632.
pytest: tests/test_skydd_632b.py, tests/test_skydd_632.py, tests/test_skydd_631.py. Redovisa X passed. HELA SVITEN KORS INTE.

## AYB - avslut
En commit 'Skydd 632b: tak-undantag for e2e' pa main, push. Rapport enligt CLAUDE.md till output/korningar/632b/rapport.md, med e2e-id fran AXZ.3. Sist: HEAD main, origin/main, git branch --show-current, raden SAMLAT. VPS ej kontrollerad.
