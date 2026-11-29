# 584 — Svitfel efter 577-582, del 2 (kundflode-Playwright) + hel svit. Main, ingen deploy.

Bakgrund: output/korningar/582/rapport.md (fas B1): test_mejl_kund_541_playwright.py::test_iphone_steg5_via_riktigt_flode och ::test_dator_steg5_via_riktigt_flode, test_skorsten_nock_475.py::test_playwright_nvi_rad_fylls_med_taktackningen_dator (gron riktat i 582, faller i fas B1). Del 1 = 583 (las output/korningar/583/rapport.md forst).

Regel som i output/spec/583_svit_efter_577_del1.md: verklig regression -> ratta produkten; testet hoppar over genomforingssteget -> ratta testet. Redovisa per test.

## APV — orsak och andring
- git status, git log --oneline -3 (583 KLAR).
- Kor de tva filerna med lokal server KUNDFLODE=1 MEJL_TRANSPORT=mock, seriellt. Orsak per fallet test (fil:rad, commit), kategori, ratta.
- 475 i fas B1: om det bara faller parallellt, hitta orsaken (delad server/state, timeout) och redovisa; ratta bara om det ar testets vantan pa genomforingssteget.

## APW — tester, hel svit, avslut
- Kor de tva filerna + tests/test_genomforing_steg_577.py + tests/test_frontend_eldstad_behavior.py.
- Kor darefter EN GANG bash scripts/svit.sh 584 (nohup & disown + sleep i forgrunden). Redovisa SVIT RESULTAT. Fel: redovisa, ratta inte. test_etiketter_overlapp_362 far ga gront pa omkorning.
- Commit 'Svitfel efter genomforingssteget, del 2 (584)' och push. Rapport output/korningar/584/rapport.md, sista raden 'SAMLAT: OK' (bara om SVIT RESULTAT failed=0) eller 'SAMLAT: STOPP'.
