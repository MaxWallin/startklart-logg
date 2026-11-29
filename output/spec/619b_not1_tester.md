# 619b — Testerna foljer 618:s Not 1-text. Bara testandring. Gren main. Ingen deploy.

Deploy 619 STOPP: tests/test_a_matt_562.py::test_562c_not1_taklutning_fran_nockhojd_med_genomforing assertar gamla Not 1 ('Tillåtet enligt ... (fall N)'). 618 (c4ae37e) andrade Not 1 till 'Skorstenen når inte nock (X m under). Kravet i BFS 2024:7 4 kap. 16 § (minst 1,0 m över taktäckningen) uppfylls: Y m över taktäckningen.' (Max Godkanns 19:25).

## AVT — Ratta
grep -rln -E "Tillåtet enligt|tillverkarnas anvisningar \(fall|Not 1" tests/ och kor varje traffad fil. Rod pa gammal Not 1-text: uppdatera BARA den asserten till 618:s text (samma syfte; taklutning/fall-kontroller som inte langre finns i Not 1 flyttas till kravraden 'Krav i detta fall: ... (fall N)' om den finns, annars tas bara den delen bort och redovisas). Ingen produktionskod andras.
## AVU — Prova och avslut
Kor de traffade filerna + test_not_under_nock_618, test_not_under_nock_496, test_not_layout_496b: grona. Commit 'Tester foljer Not 1 (619b)' + push main. granska.py --session 619b. Rapport output/korningar/619b/rapport.md med fil:rad fore/efter. Sist: HEAD main, origin/main, raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
