# 741 - Stabilisera test_ordning_steg3_284 och test_ag2_pilotrutan (rotorsak 738)

Skrivet 2026-12-02 av Claude (dagchatten). Inom gransen: testinfrastruktur, inga andrade forvantningar, ingen produktkod.

## Bakgrund
738 (output/korningar/738/rapport.md, BLM): 284 hanger pa omockad /api/produkter/eldstad/varumarken (live Neon under xdist); ag2 har fast wait_for_timeout(400) utan synk mot eld-pilot-info.

## Tillatna filandringar (inga andra)
- tests/test_ordning_steg3_284.py
- tests/test_ag2_pilotrutan.py

## Tillatna testandringar
- 284: i _mock() lagg en p.route for '**/api/produkter/eldstad/varumarken' som svarar 200 JSON med samma form som routen returnerar (las startklart/routes/produkter.py rad 127-136), minst 2 varumarken. Samma monster som tests/test_fasad_forhandsvisning_463.py. Rör inte timeouten 30 s och inga asserts.
- ag2: ersatt p.wait_for_timeout(400) (rad ca 77) med p.wait_for_function pa att eld-pilot-info finns och inte har klassen hidden, timeout=10000, i kundflodesfallet. I montorsfallet (rad ca 117) vanta i stallet pa window._KUNDFLODE === false. Inga asserts andras.
- Inga tester tas bort, hoppas over eller smalnas.

## BLP - rattning
Gor andringarna. Visa diff i rapporten. Nyckelord: PASS

## BLQ - verifiering
1. SVIT_FILER=tests/test_ordning_steg3_284.py bash scripts/svit.sh 741 tre ganger, samma for tests/test_ag2_pilotrutan.py tre ganger. Alla failed=0.
2. Hela sviten en gang: bash scripts/svit.sh 741. Vanta enligt CLAUDE.md (grep '^SVIT RESULTAT' /tmp/svit_741.log, sleep 60 i forgrunden). Krav failed=0 errors=0. Andra fel: redovisa med filnamn, ratta inte.
Nyckelord: SVIT RESULTAT

## BLR - commit
Bara om BLQ helt gront: commit av de tva filerna pa main, push till origin. Annars ingen commit, STOPP. Nyckelord: SAMLAT
