# 614b — Skorstenshojd: hanvisningar enligt Max formulering A (BFS 2024:7 + tillverkarnas anvisningar). Berakningen oforandrad. Gren main. Ingen deploy.

Dagsession 2026-11-23. Max valde A 2026-11-23: 'Skorstenen mynnar minst 1,0 m över taktäckningen (BFS 2024:7 4 kap. 16 §). Höjden över nock följer tillverkarnas anvisningar (bl.a. Premodul, NVI).' Max Godkanns 2026-11-23 regelandring i data/regler/kontrollplan_eldstad.json och data/regler/_sparrar/kanda_forekomster.json. Underlag: output/korningar/614/rapport.md (alla K/T/S-rader med fil:rad och forslag). HEAD main 73a722d. Berakningen (startklart/rules/nvi3000.py, data/regler/skorstenshojd_nvi3000.json) andras INTE; regel-id, filnamn, endpoint och SVG-filnamn behalls.

## AUM — Texterna
1. Alla K-rader i 614-rapporten far nya texter enligt dess AUK-tabell, med: 'tillverkarnas anvisningar' (plural) overallt; Not 1: 'Tillåtet enligt tillverkarnas anvisningar (fall N): ...' utan produktnamn; fasadens anmarkning 'Skorsten' borjar med formulering A ordagrant, foljt av 'Krav i detta fall: minst X m över taktäckningen (fall N).' Ingen K-text far innehalla 'NVI 3000' eller 'branschstandard'.
2. Motiveringstexten fran 589 ('... (NVI 3000 fall N).', aven om den byggs via kortnamn()) blir '... (fall N enligt tillverkarnas anvisningar).'.
3. data/regler/kontrollplan_eldstad.json rad 91 och 94 enligt AUK (plural). tests/data/kontrollplan_eldstad_befintlig_fore.txt speglas.
4. data/regler/_sparrar/kanda_forekomster.json enligt AUK (S): uppdatera/ta bort poster for andrade rader; nya poster bara om ny K-text innehaller monstret. Ingen annan post rors.
5. Cacheversionen ?v= i static/index.html hojs (eldstad.js andras).

## AUN — Prova
1. Testfilerna pa raden Testfiler i 614-rapporten foljer de nya strangarna (samma syfte). Kor dem + tests/test_nvi3000_407.py, tests/test_regelgaranti_434.py, tests/test_frontend_kontrakt.py, tests/test_entreprenor_bara_namn_591.py, tests/test_kontrollplan*.py, och tests/test_skorsten_nock_475.py seriellt mot KUNDFLODE=1-server: grona.
2. Rendera LAHALL 12:9 fasad blad 1+2 (eldstad SO / genomforing NV som 612, samt ett fall 1 med genomforing nara nock) 120 dpi till output/korningar/614b/bilder/; oppna med Read; citera anmarkningen och Not 1 ordagrant; 'NVI 3000' i PDF-texten = 0 traffar.
3. bash scripts/svit.sh 614b EXAKT EN GANG; redovisa SVIT RESULTAT och fallna.

## AUO — Avslut
Commit 'Skorstenshojd: BFS 2024:7 + tillverkarnas anvisningar (614b)' + push main. granska.py --session 614b --bas 73a722d. Rapport output/korningar/614b/rapport.md: fore/efter per text, citerade ritningstexter, bilder, SVIT RESULTAT. Sist: HEAD main, origin/main, git branch --show-current, git status, raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
