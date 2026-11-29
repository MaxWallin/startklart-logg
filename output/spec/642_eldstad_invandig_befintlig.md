# Session 642 — Fasadritningen: eldstad + schematisk rokkanal ritas invandigt aven vid befintlig skorsten (Max 2026-11-26 09:10 'fixa det'). Pa main, ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BBC, BBD, BBE, exakt de och inga andra.

## Bakgrund
Max skarmdump (output/spec/641_max_skarmdump.png, las med Read): Taby LAHALL 12:9, anmarkningen 'Befintlig skorsten: 1,0 m over taktackningen (uppmatt)'. 641 (output/kartlaggning_641/rapport.md) visade att invandig ny skorsten ritar Eldstad-ruta + streckad 'Rokkanal (invandig, schematisk)' i alla deploys, men startklart/generators/fasadritning.py ca rad 1607 och 1714 (`if not utanpa and not befintlig:`) hoppar over _rita_invandig_rokkanal nar rokkanal_typ=befintlig. Max vill se eldstadens invandiga placering aven da.

## Regler
Som output/spec/640_skordare_rubriker_ostersund.md ## Regler i prompten, men arbete pa main (commit + push pa main), inga natt-grenar. Bara startklart/generators/fasadritning.py, static/js/eldstad.js (bara om forhandsvisningen har egen ritning av detta) och en ny testfil tests/test_fasad_befintlig_eldstad_642.py far andras. Inga kundtexter utover etiketten nedan. Kommunkrav, data/regler, docs/regler rors inte. Ingen deploy.

## BBC — rattning
1. Vid rokkanal_typ=befintlig (invandig befintlig skorsten, inte utanpaliggande): rita samma Eldstad-ruta och samma streckade lodrata rokkanal fran eldstaden upp till skorstenen som for ny invandig, i F-01 och F-02 (och i forhandsvisningen om den ritas separat). Etikett 'Rökkanal (befintlig, schematisk)' i stallet for '(invändig, schematisk)'. Ingen A-matt, ingen sneddragning, ingen genomforing, NVI-/hojdtexterna oforandrade.
2. Utanpaliggande skorsten: oforandrat.
Nyckelord: befintlig.

## BBD — tester
1. Ny tests/test_fasad_befintlig_eldstad_642.py: LAHALL 12:9 befintlig -> PDF-text innehaller 'Eldstad' och 'befintlig, schematisk' pa bada bladen; ny invandig -> 'invändig, schematisk' oforandrat; utanpaliggande -> ingen 'schematisk'.
2. Kor riktat: den nya filen + tests/test_lahall_vyer_449.py tests/test_a_matt_562.py tests/test_fasadritning_tva_blad_501.py tests/test_befintlig_skorsten_424.py. Fallerar ett BEFINTLIGT test for att det forutsatter att befintlig saknar eldstad/rokkanal: andra INTE testet, STOPP for commit, redovisa testnamn och rad (Max beslutar). Ovriga fel: redovisa.
3. Hela sviten EXAKT EN GANG (bash scripts/svit.sh 642). Krav: failed == 0 eller bara de tre kanda instabila (test_etiketter_overlapp_362, test_skorsten_nock_475, test_fasad_forhandsvisning_463) grona vid seriell omkorning.
4. Rendera F-01 och F-02 for befintlig och ny invandig till PNG i output/korningar/642/ (las med Read, beskriv).
Nyckelord: passed.

## BBE — avslut
Commit pa main med '642' i meddelandet, push. git status ren. Rapport output/korningar/642/rapport.md.
Nyckelord: SAMLAT.
