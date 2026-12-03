# 741b - Commit av 741-andringarna (Claude 2026-12-02, inom gransen)

741 BLR stoppade pa en orelaterad pyproj-flake (test_hela_flodet_0162, DataDirError, gron vid omkorning) i 284 rond 1. Hela sviten 741 var gron 4739/0/21 med andringarna. Granskat av Claude: diffen ar bara mock + wait_for_function, inga asserts andrade -> commit.

## BLV - commit
1. git -C /Users/max/StartKlart diff --stat ska visa exakt tests/test_ag2_pilotrutan.py och tests/test_ordning_steg3_284.py (inga andra andrade filer; otrackad logs/server.pid ok). Annat: STOPP.
2. Visa diffen i rapporten, jamfor mot output/korningar/741/rapport.md BLP-diffen. Skiljer: STOPP.
3. SVIT_FILER=tests/test_ag2_pilotrutan.py bash scripts/svit.sh 741b en gang (failed=0 kravs).
4. git add de tva filerna, commit 'Ko 741: stabilisera test 284 (mocka varumarken) och ag2 (vanta pa eld-pilot-info)', git push origin main.
Nyckelord: SAMLAT
