# 749b - Cacheversion-bump + commit av 749:s ostagade andringar. Pa main, INGEN deploy.

Skrivet 2026-12-02 av Claude (inom gransen). 749 BMQ STOPP: test_cacheversion_519::test_v_nyare_an_senaste_js_css_commit foll (static/index.html ?v=20261128a aldre an 748:s andringar i static/js). 749:s andringar ligger ostagade (las output/korningar/749/rapport.md). Rapportera under BMV, exakt den.

## BMV
1. Start: HEAD = origin/main = a521acf; ostagat ska vara exakt 749:s filer (lista i 749-rapporten) + otrackad logs/server.pid; annat: STOPP.
2. Bumpa ?v=20261128a -> ?v=20261202a pa alla rader i static/index.html (och ev. andra html som testet kontrollerar). Inga andra andringar.
3. SVIT_FILER=tests/test_cacheversion_519.py bash scripts/svit.sh 749b, sedan hela sviten en gang: bash scripts/svit.sh 749c; vanta med grep '^SVIT RESULTAT' /tmp/svit_749c.log. Kanda instabila far koras om en gang med SVIT_FILER.
4. Bara gront: commit 'Ko 749: Fas B efter kartlaggningens komplettering (0184, 0183, 0139) + cacheversion 20261202a' med 749:s filer + index.html, git push origin main. Ingen deploy.
Nyckelord: SAMLAT
