# 597 — Rattning efter deploy 593 STOPP: kontraktstestet och 591:s bakatkompatibla montorfalt. Ingen deploy.

Deploy 593 STOPP i AQZ (inget mot servern): svit 4115/1, tests/test_frontend_kontrakt.py::test_alle_eldstad_params_i_js: 'Saknade fd.append i JS for eldstadrouten: montor_orgnr, montor_namn, montor_telefon, montor_epost'. 591 (Max 2026-11-22: bara foretagsnamn) behall falten som Form(None) i startklart/routes/eldstad.py sa att gamla klienter inte far 422, men skriver aldrig ut dem. Gren main. Ingen deploy, inga mejl, inget mot produktionen, VPS eller Neon.

## ARP — Ratta
1. git status ren, git pull --ff-only (HEAD e5321be). Las tests/test_frontend_kontrakt.py och startklart/routes/eldstad.py (montor_*-parametrarna och deras anvandning, rad ca 586-589, 862-865, 1432-1435).
2. Bakatkompatibiliteten behalls (591-beslutet). I test_frontend_kontrakt.py: lagg en uttrycklig lista BAKATKOMPATIBLA = ['montor_orgnr', 'montor_namn', 'montor_telefon', 'montor_epost'] med kommentar '# 591: tas emot av routen for gamla klienter men skickas inte langre fran JS och skrivs aldrig ut (Max 2026-11-22).' och undanta dem fran kravet pa fd.append. Lagg samtidigt till ett pastaende att JS INTE skickar dem (fd.append saknas) - sa att testet fortsatt skyddar 591. Inga andra andringar i testet.
3. grep -rn 'montor_orgnr\|montor_namn\|montor_telefon\|montor_epost' tests/ startklart/ static/: redovisa ovriga stallen som kan ge samma typ av fel (inget andras utom punkt 2; fynd -> Forslag).
4. Kor tests/test_frontend_kontrakt.py, tests/test_entreprenor_bara_namn_591.py, tests/test_montor_tilluft.py, tests/test_kundflode_installator.py (KUNDFLODE=1-server enligt 585 om testet kraver det; starta egen bara om ingen lyssnar och stang den). Allt gront. Hela sviten kors inte.

## ARQ — Avslut
Commit 'Kontraktstest: 591 bakatkompatibla montorfalt (597)' + push main. granska.py --session 597 --bas e5321be. Rapport output/korningar/597/rapport.md, Forslag sist. Sist: HEAD main, origin/main, git branch --show-current, git status, lsof -ti:8000 -sTCP:LISTEN, raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
