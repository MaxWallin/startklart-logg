# Session 505c — Utred och ratta: tests/test_skorsten_nock_475.py::test_playwright_dolt_falt_haller_sig_inom_reglagets_intervall_dator faller pa main. Pa main. Ingen deploy (blockerar samlad deploy 508).

Fynd i 506 (output/korningar/506/rapport.md): 1 failed — AssertionError {'aktivt_steg': 'eldp4', 'dolt_text': '1,0', 'rad_text': 'Beraknas nar eldstaden ar placerad.', 'reglage': '1', ...}; assert 'taktackningen' in rad_text. 506 sager att felet finns redan pa 11d789b (505) utan 506:s andringar. Okant om det borjade i 505 eller tidigare (499-501f, 504), eller om det ar instabilt. Produktionen kor 1005343.

Las om den har filen efter varje kontextsammanfattning. Rapportera under AAN, AAO, exakt de och inga andra.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash (anvand absoluta sokvagar eller bash scripts/k.sh bash -c 'cd X && ...'). Ingen git stash, reset eller checkout som kastar andringar; for att prova aldre commits: git worktree add /Users/max/StartKlart_wt505c <sha> (eller output/wt505c), kor testet dar, git worktree remove efterat.
- 'Flakigt' ar ingen orsak. Inget test andras, tas bort eller skippas (Tillatna testandringar: inga befintliga; nya testfall far laggas till i tests/test_fasadritning_tva_blad_501.py eller ny fil tests/test_rad_taktackning_505c.py).

## AAN — orsak och rattning
git switch main, git pull --ff-only, HEAD = origin/main (40 tecken). Kor testet 3 ganger pa HEAD (seriellt, server enligt testets fixtur): antal fall. Kor det 3 ganger vardera pa 1005343 (produktionen), 488af25 (501f), 0df2571 (504), 25be524 (505) i worktree. Redovisa tabell commit x utfall. Hitta forsta commit dar det faller (git bisect med bara detta test om det behovs) och visa diffen som orsakar det. Las testet och koden for raden i eldp4 (texten 'Beraknas nar eldstaden ar placerad.' vs text med 'taktackningen'). Ratta orsaken i koden (inte testet) sa att beteendet blir som pa 1005343. Om felet visar sig vara timing i testet (faller ocksa pa 1005343): ratta inte, redovisa exakt varfor med bevis, STOPP for rattning.
Kor efter rattning: test_skorsten_nock_475.py (3 ganger), test_fasadritning_tva_blad_501.py, test_frontend_kontrakt, test_leaflet_lokal_506, test_docs_storlek. 0 failed, inga nya skipped.
Nyckelord: taktackningen.

## AAO — avslut
STATUS.md '## Session 505c (2026-11-12) — Test 475 dator' overst, 'Senast uppdaterad: 2026-11-12 (session 505c)', under 20000 byte; test_docs_storlek. Commit + push main. spegla_docs.py. Servern stoppad. Worktree borttagen. granska.py --session 505c --bas <HEAD fran AAN, 40 tecken> sist; rapporten aven till output/korningar/505c/rapport.md. Skriv ordet granska.
Nyckelord: granska.
