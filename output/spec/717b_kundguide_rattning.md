# Session 717b - Rattning av 717 (kundguidens fyll-i-tabell) efter granskning. Pa main, INGEN deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BJA, BJB, exakt de och inga andra.

## Bakgrund
717 (9bca506) gav tabellen "Fyll i så här i e-tjänsten", svit 4655/0. Granskning (Claude) av output/kartlaggning_717/guide_*.txt hittade:
1. Marke/modell, vikt och installator blir "Fyll i" fast formularet och produktregistret har uppgifterna. Orsak troligen: varden lases bara ur etjanst_falt, inte ur genereringens egen data (vald eldstad/skorsten ur produktregistret, DoP-vikt, entreprenorens foretagsnamn). Aven gen_guide.py kan sakna realistiska indata.
2. Fritexten sager "Installation av eldstaden ..." - ska namnge produkten: "Installation av <tillverkare modell> med <skorstenstyp/modell> i <byggnadstyp>. Se bifogade handlingar."
3. Forslag utan data (forbranningsluft "Via befintliga tilluftsventiler i rummet", tilluft grannar "Nej, inga kända tilluftsintag i närheten") presenteras som fakta. Ska borja med "Kontrollera: " sa att kunden ser att det ar ett forslag.
4. Grammatik: "Fyll i dessa Svar i e-tjänsten enligt tabellen" -> "Fyll i fälten så här:".
5. 2380: etiketten ska vara exakt "Om det finns några tilluftsintag på grannhus som kan störas av röken *" (inte "Tilluftsintag på grannhus *"). Kontrollera alla etiketter mot output/spec/kartlaggning_<kod>_2026-11-30.md ordagrant.

## BJA - rattning
1. Hitta var genereringen har eldstadens tillverkare/modell, skorstenens modell, vikt (DoP/produktregister) och entreprenorens foretagsnamn (formulardata) och anvand dem i tabellen. Saknas vikt i underlaget: "Se prestandadeklarationen (bifogad)". Saknas vardet helt: "Fyll i". Hitta aldrig pa.
2. Punkt 2-5 ovan.
3. Uppdatera gen_guide.py-anropet (kopiera till output/kartlaggning_717b/gen_guide.py) sa att standardfallet har realistiska indata ur en befintlig testfixtur med vald produkt (t.ex. Contura/Jotul + NVI/Premodul ur produktregistret) och entreprenor; generera om guide_<kod>.txt till output/kartlaggning_717b/ och redovisa hela guiden for 0115 och 2380 i rapporten.
Nyckelord: Kontrollera.

## BJB - tester, commit
1. Utoka tests/test_kundguide_etjanst_717.py: med produktdata ska marke/modell och installator INTE vara "Fyll i"; forslag utan data borjar med "Kontrollera: "; 2380-etiketten exakt.
2. Riktat: tests/*kundguide*, *innehall*, *mejl_kund*. Sedan sviten EN gang (bash scripts/svit.sh 717b).
3. Commit 'Ko 717b: kundguidens fyll-i-tabell med produktdata och Kontrollera-forslag' + git push origin main. Ingen deploy.
Nyckelord: SAMLAT.
