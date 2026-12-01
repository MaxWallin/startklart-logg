# 709 - Natt: andra pass via startsidan for kommuner utan eldstads-URL (forts. 706)

Bakgrund: 706 (natt/2026-11-30, 082d0ff) behandlade bara de 4 kommuner i output/kartlaggning_685/ som hade eldstad_url med http; 0 vinnare. 132 kommuner har eldstad_url 'kalla_saknas' men ofta en nadd startsida (webb borjar med http). Forslag 706: prova startsida -> bygglovssida -> eldstadssida, och en markor sa ateruppta kan na kvar 0. config/ och output/kartlaggning_685/ lases bara. Bara scripts/skordare_290/, tests/test_skordare_621.py, output/kartlaggning_706/ och cachen output/kartlaggning_621/cache/ (via hamta.py) far andras.

## BIC - grund
git status (smutsig utom output/: STOPP), git fetch, git checkout natt/2026-11-30, git pull --ff-only. HEAD ska vara 082d0ff eller senare pa grenen. Skriv raden 'gren natt/2026-11-30'.

## BID - startsidelage
1. andra_pass.py: nytt lage for json dar eldstad_url inte borjar med http men webb gor: hamta webb, valj hogst 3 navsidor pa samma vard vars lanktext eller sokvag innehaller bygga, bygglov, bo-och-bygga, bygg-och-miljo, anmalan eller eldstad (eldstad forst). Fran startsidan och navsidorna: samla lankar och rangordna med befintlig rangordning i _pass2_lib.py; hamta hogst 6 kandidater. Hogst 15 hamtningar per kommun totalt, hamta.py-reglerna oforandrade. Forsta kandidat (eller navsida) dar ar_eldstadsspecifik ar sann vinner -> rad via las_eldstadssida med metod 'pass2_start' i output/kartlaggning_706/andra/<kod>.json.
2. Markor: varje behandlad kod utan vinnare far tom fil output/kartlaggning_706/andra/.gjort/<kod>; ateruppta hoppar over bade json och markor. samla_706.py ignorerar .gjort/. 706-lagets beteende i ovrigt oforandrat.
Nyckelord: pass2_start.

## BIE - korning, kalibrering och avslut
Kor andra_pass.py upprepat (varje anrop under 9 min) tills 'kvar 0' eller klockan 03:40 UTC. Kor samla_706.py, rapport_290.py --dir output/kartlaggning_706/samlat, kalibrera.py --dir output/kartlaggning_706/samlat. Mal: (a) alla kommuner med http-webb och utan eldstadssida behandlade (antal redovisas), (b) eldstadsspecifika >= 153 och niva 1-kandidater >= 120, fore/efter, (c) kalibreringen inte lagre an 27/40 och ingen pilot lagre, (d) rapport.md i samlat/ med lista over nya eldstadsspecifika (kod, namn, url). Status OK bara om alla fyra nas; annars AVVIKELSE med siffror och orsak. Granska stickprov: for 5 vinnare, skriv sidans titel och de forsta 200 tecknen av eldstadssektionen i rapporten (sa Claude kan bedoma falska traffar).
Tester (nya) i tests/test_skordare_621.py: navsidevalet (eldstad fore bygglov, annan vard bort) och markoren (ateruppta hoppar over, samla ignorerar), utan natverk. pytest tests/test_skordare_621.py tests/test_grundprofil_620.py tests/test_docs_storlek.py. HELA SVITEN KORS INTE.
Commit 'Skordare 709: andra pass via startsidan' (bara scripts/ och tests/), push till natt/2026-11-30. Rapport till output/korningar/709/rapport.md. Sist: git checkout main (ren), HEAD natt/2026-11-30, origin/natt/2026-11-30, origin/main, git branch --show-current (ska vara main), raden SAMLAT. VPS ej kontrollerad.
