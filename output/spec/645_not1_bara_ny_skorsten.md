# Session 645 — Fasadritningen: Not 1 (skorstenen nar inte nock) skrivs bara for ny skorsten, inte for befintlig (Max 2026-11-26 15:10, klickfraga 'Ta bort vid befintlig'). Pa main, ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BBH, BBI, BBJ, exakt de och inga andra.

## Bakgrund
Produktion ee7b7d9 (deploy 644b). output/e2e_prod_644/3_Fasadritning_au_befintlig_sida2.png (las med Read): LAHALL 12:9, befintlig skorsten 0,80 m under nock. Anmarkningen sager 'Befintlig skorsten: 1,0 m over taktackningen (uppmatt) / Krav i detta fall: minst 1,2 m ... (fall 2) / Uppfyller inte kravet'. Not 1 sager samtidigt 'Skorstenen nar inte nock (0,80 m under). Kravet i BFS 2024:7 4 kap. 16 § (minst 1,0 m over taktackningen) uppfylls: 1,2 m over taktackningen.' - motstridigt. Max beslut: Not 1 skrivs inte alls vid befintlig skorsten; dar star bara uppmatt hojd och om kravet uppfylls.

## BBH — rattning
1. Hitta var Not 1 och not-hanvisningen '(se not 1)' skapas (startklart/generators/fasadritning.py och ev. static/js/eldstad.js for forhandsvisningen). Vid rokkanal_typ=befintlig: ingen Not 1 och ingen '(se not 1)'-hanvisning i mattlinjen. Ny invandig och utanpaliggande: oforandrat ordagrant.
2. Anmarkningen 'Befintlig skorsten: ... / Krav i detta fall ... / Uppfyller (inte) kravet' oforandrad.
Nyckelord: Not 1.

## BBI — tester
1. Lagg till test i tests/test_fasad_befintlig_eldstad_642.py: LAHALL 12:9 befintlig under nock -> PDF-text saknar 'Not 1' och 'se not 1' pa bada bladen men innehaller 'Befintlig skorsten'; ny invandig under nock -> 'Not 1' finns.
2. Kor riktat: tests/test_fasad_befintlig_eldstad_642.py tests/test_befintlig_skorsten_424.py tests/test_lahall_vyer_449.py tests/test_a_matt_562.py tests/test_fasadritning_tva_blad_501.py samt alla tests/*.py som innehaller 'not 1' eller 'Not 1' (grep -il). Fallerar ett BEFINTLIGT test for att det kraver Not 1 vid befintlig skorsten: andra INTE testet, STOPP for commit, redovisa testnamn och rad. Ovriga fel: redovisa.
3. Hela sviten EXAKT EN GANG (bash scripts/svit.sh 645). Krav: failed == 0 eller bara kanda instabila (test_etiketter_overlapp_362, test_skorsten_nock_475, test_fasad_forhandsvisning_463, test_steg3_355) grona vid seriell omkorning.
4. Rendera F-02 befintlig och ny invandig (LAHALL 12:9, under nock) till PNG i output/korningar/645/ (las med Read, beskriv).
Nyckelord: passed.

## BBJ — avslut
Commit pa main med 645 i meddelandet, push. git status ren. Rapport output/korningar/645/rapport.md.
Nyckelord: SAMLAT.
