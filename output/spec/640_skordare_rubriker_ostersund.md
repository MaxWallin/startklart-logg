# 640 - Natt: skordaren 9/10 eldstadsspecifik (h2/h3 + Ostersund)

Bakgrund: 637b (output/korningar/637b/rapport.md, 0299511) gav eldstadsspecifik sida 8/10 (mal 9/10, 0163 Sollentuna robots godtas) och bilagetraff 26/36 = 72 %. Kvar: 0186 Lidingo (h2 'Eldstad, installation eller andring' lases inte av ar_eldstadsspecifik) och 2380 Ostersund (generisk anmalningssida utan eldstadslank). Beslut 2026-11-25 20:11: resten ar nattarbete inom gransen. Gren natt/2026-11-26 fran origin/main (402a4cd eller senare docs). Bara scripts/skordare_290/, tests/test_skordare_621.py och output/kartlaggning_621/ far andras.

## BAW - grund
git status (smutsig: STOPP), git fetch, git checkout -b natt/2026-11-26 origin/main, git push -u origin natt/2026-11-26. Redovisa git log -1. Skriv raden 'gren natt/2026-11-26'.

## BAX - rubriker och sektion
1. ar_eldstadsspecifik: las aven h2/h3 i huvudinnehallet. En h2/h3 med eldstadsord racker bara om sidan ocksa har minst tva HANDLING_ORD-traffar i den sektionen (fran rubriken till nasta h2/h3).
2. Nar traffen ar en sektion: bilagor och citat plockas fran den sektionen i forsta hand. Nytt falt 'sektion' (rubriktexten) i <kod>.json, annars null.
3. 2380 Ostersund: sok kandidat i denna ordning - sitemap/sok pa ostersund.se efter eldstad|kamin|skorsten|rokkanal, sedan WebSearch 'site:ostersund.se eldstad anmalan'. Bara publika las-bara GET. Hittas en eldstadsspecifik sida (enligt kontrollen i punkt 1): lagg den forst i kandidater.json for 2380. Hittas ingen: redovisa vilka URL:er som provats och lat 2380 vara eldstadsspecifik false. Hitta aldrig pa en URL.

## BAY - kalibrering och avslut
Kor alla 11. Tabell per kommun: url, eldstadsspecifik ja/nej, sektion, 3 citat ordagrant ur sidan, bilagetraff X/Y. Mal: eldstadsspecifik minst 9 av 10 (utan 0163) OCH bilagetraff minst 70 % (utan 0163), och ingen av de 8 som var ja i 637b far bli nej. Status OK bara om alla tre malen nas; annars AVVIKELSE med siffror och orsak per kommun. Skriv inte 'ratt' om sidan ar generisk.
Tester i tests/test_skordare_621.py: h2-sektion med eldstadsord + handlingsord ger ja; h2 med eldstadsord utan handlingsord ger nej; bilagor plockas ur sektionen. pytest tests/test_skordare_621.py tests/test_grundprofil_620.py tests/test_docs_storlek.py. HELA SVITEN KORS INTE.
Commit 'Skordare 640: h2/h3-sektion och Ostersund', push till natt/2026-11-26. Rapport till output/korningar/640/rapport.md. Sist: git checkout main (ren), HEAD natt/2026-11-26, origin/natt/2026-11-26, origin/main, git branch --show-current (ska vara main), raden SAMLAT. VPS ej kontrollerad.
