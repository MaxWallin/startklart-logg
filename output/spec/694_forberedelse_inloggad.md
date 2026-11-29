# Session 694 - Forberedelse inloggad kartlaggning: inventering av de 11, testfastigheter for 7 nya, SCB-rangordning. Las-bar mot repot, inga commits.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BGU, BGV, BGW, exakt de och inga andra. Plan: output/spec/plan_kartlaggning_inloggad.md.

## BGU - inventering av de 11
For varje kod i startklart/data/kommuner/ (utom _grund): niva, testfastighet i config/testfastigheter.csv (ja/nej), senaste output/spec/kartlaggning_<kod>_*.md (filnamn, och om den nar granska-/sista sidan - citera raden om var den stannade), pilotkontroll PASS/FAIL (kor scripts/pilotklart.py lokalt med TestClient + mock som 657 - ingen produktion, inga mejl), kundguidens fil om den finns. Tabell + kolumn 'Kvar inloggat' (exakt vilka steg/sidor) och 'Kvar utan Max'.
Nyckelord: inventering.

## BGV - testfastigheter for 0191, 0139, 0184, 0183, 0114, 0187, 0380
Hitta hur produkten soker fastighet lokalt (Lantmateriet-modulen i startklart/, samma som formularet). For varje kommun: 2 kandidater som ar villor (smahus, en huvudbyggnad, byggnadsdata finns och en byggnad hittas, ingen tomtratt/samfallighet). Redovisa fastighetsbeteckning, adress om den finns, BYA, byggnadstyp. Inga agaruppgifter hamtas eller skrivs. Hogst 40 Lantmateriet-anrop totalt. Skriv output/kartlaggning_694/testfastigheter_forslag.csv (kommun_kod;fastighet;adress;byggnadstyp;bya;kalla). config/testfastigheter.csv rors INTE (Max godkanner forst).
Nyckelord: testfastigheter.

## BGW - rangordning resten
Hamta fran SCB:s oppna API (api.scb.se, PxWeb) antal lagenheter i smahus per kommun senaste ar (BO0104) och folkmangd (BE0101) - redovisa tabell-id och ar. Skriv output/kartlaggning_694/rangordning.csv: kod;namn;smahus;folkmangd;plattform_685;niva1_kandidat_685;eldstadssida_685, sorterad pa smahus fallande, 0180 och de 18 i planen (11 + 7) borttagna. Gar SCB inte att na: redovisa felet, rangordna pa folkmangd ur config/kommun_register.csv om den finns, annars STOPP for BGW.
Nyckelord: SAMLAT.
