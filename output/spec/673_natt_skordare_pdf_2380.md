# 673 - Natt: skordaren PDF-filnamn som bilageindikation + 2380 via sok_kommun.py

Bakgrund: 653 (output/korningar/653/rapport.md, ihopslagen i 656, main 3b1769e) gav bilagetraff 25/36 = 69,4 % (mal 70), eldstadsspecifik 9/10 utan 0163. Saknade bilagor finns bara som PDF-lankar (t.ex. 0123 Kontrollplan_installation_eldstad.pdf). 2380 Ostersund saknar eldstadssida. Gren natt/2026-11-28 fran origin/main. Bara scripts/skordare_290/, tests/test_skordare_621.py och output/kartlaggning_621/ far andras.

## BEN - grund
git status (smutsig utom output/: STOPP), git fetch, git checkout -b natt/2026-11-28 origin/main, git push -u origin natt/2026-11-28. Redovisa git log -1. Skriv raden 'gren natt/2026-11-28'.

## BEO - PDF-filnamn och 2380
1. PDF-lankar (href som slutar pa .pdf, aven med query) pa den valda sidan: filnamn och lanktext normaliseras (gemener, _ - %20 till mellanslag, a/a/o-varianter) och matchas mot samma bilagenamn som i dag. Traff ger bilaga med falt 'kalla': 'pdf' och 'url' (exakt href, absolut). PDF:en laddas aldrig ner. Galler bara lankar i sektionen eller i stycken som enligt 653-regeln far komplettera (eldstadsord). Finns bilagan redan fran sektion/sida laggs ingen dubblett.
2. 2380: kor sok_kommun.py 2380 (befintlig logik, hitta aldrig pa URL). Redovisa kandidatlistan med poang. Byt INTE 2380:s url i data om ingen kandidat ar eldstadsspecifik enligt befintlig regel; skriv da 'ingen kandidat' och citat ur basta kandidaten. Troskelvarden andras inte.
Nyckelord: pdf-indikation.

## BEP - kalibrering och avslut
Kor alla 11. Tabell per kommun: url, eldstadsspecifik ja/nej, sektion, bilagetraff X/Y, bilagor per kalla (sektion/sida/pdf). Mal: bilagetraff minst 70 % utan 0163, eldstadsspecifik minst 9/10 utan 0163, ingen kommun lagre bilagetraff an i 653, och ingen pdf-traff pa en sida som inte ar eldstadsspecifik. Status OK bara om alla fyra nas; annars AVVIKELSE med siffror och orsak per kommun.
Tester (nya) i tests/test_skordare_621.py: PDF-lank med matchande filnamn i sektionen ger bilaga kalla 'pdf'; PDF-lank i stycke utan eldstadsord ger ingen; dubblett laggs inte. pytest tests/test_skordare_621.py tests/test_grundprofil_620.py tests/test_docs_storlek.py. HELA SVITEN KORS INTE.
Commit 'Skordare 673: PDF-filnamn som bilageindikation', push till natt/2026-11-28. Rapport till output/korningar/673/rapport.md. Sist: git checkout main (ren), HEAD natt/2026-11-28, origin/natt/2026-11-28, origin/main, git branch --show-current (ska vara main), raden SAMLAT. VPS ej kontrollerad.
