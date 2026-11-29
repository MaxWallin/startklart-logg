# 653 - Natt: skordaren bilagetraff 70 % (0186) + sok_kommun.py

Bakgrund: 640 (output/korningar/640/rapport.md, 3d55141, ihopslagen i 643) gav eldstadsspecifik 9/10 utan 0163 men bilagetraff 25/36 = 69,4 % (mal 70). 0186 Lidingo gick 4/5 -> 3/5 nar bilagor bara tas ur sektionen (sektionsritning namns under h2 Fasadandring). sok_ostersund.py ar kommunspecifik. Gren natt/2026-11-27 fran origin/main (aefb0ac eller senare docs). Bara scripts/skordare_290/, tests/test_skordare_621.py och output/kartlaggning_621/ far andras.

## BBZ - grund
git status (smutsig utom output/: STOPP), git fetch, git checkout -b natt/2026-11-27 origin/main, git push -u origin natt/2026-11-27. Redovisa git log -1. Skriv raden 'gren natt/2026-11-27'.

## BCA - komplettering och generalisering
1. Nar traffen ar en sektion: bilagor tas fortfarande forst ur sektionen. Komplettera med bilagor ur ovriga stycken pa samma sida ENBART om stycket (eller dess narmaste h2/h3) innehaller eldstadsord (eldstad|kamin|skorsten|rokkanal). Varje kompletterad bilaga far falt 'kalla': 'sektion' eller 'sida'. Sidor utan sektionstraff andras inte.
2. sok_ostersund.py -> sok_kommun.py med argument kommunkod och domain (las domain ur befintlig data i scripts/skordare_290/ om den finns, annars argument). Samma logik som i dag (sitemap + WebSearch, bara publika las-bara GET, hitta aldrig pa URL). sok_ostersund.py blir ett tunt omslag som anropar sok_kommun.py med 2380 sa att befintligt anrop fungerar.
3. For 0123 Jarfalla (2/4) och 0160 Taby (2/4): redovisa per saknad bilaga varfor den inte hittas (citat ur sidan eller 'finns inte pa sidan'). Andra inte logiken for dem i denna session.
Nyckelord: komplettering.

## BCB - kalibrering och avslut
Kor alla 11. Tabell per kommun: url, eldstadsspecifik ja/nej, sektion, bilagetraff X/Y, kompletterade bilagor med kalla. Mal: bilagetraff minst 70 % utan 0163, eldstadsspecifik fortsatt 9/10 utan 0163, och ingen kommun far lagre bilagetraff an i 640. Status OK bara om alla tre malen nas; annars AVVIKELSE med siffror och orsak per kommun.
Tester i tests/test_skordare_621.py: sektionstraff + stycke med eldstadsord utanfor sektionen ger kompletterad bilaga med kalla 'sida'; stycke utan eldstadsord ger ingen komplettering; sok_kommun.py med 2380 ger samma kandidatlista som sok_ostersund.py (mockad natverk). pytest tests/test_skordare_621.py tests/test_grundprofil_620.py tests/test_docs_storlek.py. HELA SVITEN KORS INTE.
Commit 'Skordare 653: komplettering ur sidan och sok_kommun', push till natt/2026-11-27. Rapport till output/korningar/653/rapport.md. Sist: git checkout main (ren), HEAD natt/2026-11-27, origin/natt/2026-11-27, origin/main, git branch --show-current (ska vara main), raden SAMLAT. VPS ej kontrollerad.
