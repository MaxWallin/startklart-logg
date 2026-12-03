# 745 - Fas B steg 5: profil + kundguide for 0114 Upplands Vasby (Sokigo) + rattning av 744-guide. Pa main, INGEN deploy.

Skrivet 2026-12-02 av Claude. Max 2026-12-02: Fas B hogst upp, ordning Godkanns (inkl. 0114). Regelgranskning: output/granskning_regel/745.md (las den; inarbetad nedan). Rapportera under BMC, BMD, BME, exakt de.

## Underlag (las HELA)
- output/spec/kartlaggning_0114_2026-12-01.md (facit; vid konflikt galler kartlaggningen, redovisa)
- output/kartlaggning_737/forslag_0114.json, diff.md avsnitt 0114
- startklart/data/kommuner/0184.json (samma eldstadssida som 0184), output/korningar/744/rapport.md

## Tillatna filandringar
- Nya: startklart/data/kommuner/0114.json, startklart/data/byggr/0114.json; tests/test_kundguide_fasB_745.py.
- Kommunregistret: lagg till 0114 Upplands Vasby (webbplats https://www.upplandsvasby.se, eldstadssida ur kartlaggningen) om profilen kraver det (Max godkande av Fas B inkl. 0114 omfattar denna rad). Inga andra registerandringar.
- startklart/generators/kundguide.py och/eller startklart/mejl/innehall.py for BMD.2-3. Inga andringar i data/regler/, ritmotorn, formularet eller produktionsconfig. Befintliga testforvantningar bara enligt testmandat 2026-11-27, med diff.

## BMC - profilen (D)
0114.json som 0184 med skillnaderna i kartlaggningen: 'Steg N av 35'; arendetyp 'Lov- eller anmälningspliktig åtgärd'; fastighetssok pa adress eller beteckning (ingen kartsokning); adresskryss FORKRYSSAT och kartpunkt FORVALD (kartpunkt_forvald true); 'Välj en åtgärd *' -> 'Eldstad'; eldstadssteget samma etiketter som 0184 (sex frivilliga falt, fasadfraga 'Påverkas fasad av installationen eller ändringen? *'), byggnadstyp med 'Annan byggnad'; bilagor (inga tvingande i e-tjansten, filtyper pdf, gif, jpeg, jpg, png, tif, tiff, doc, docx): Fasadritning, Planritning, Sektionsritning, Situationsplan, Förslag till kontrollplan, Prestandadeklaration (eget falt), Övrigt; sokande 'Privatperson'; fakturamottagare 'Samma person och adress som ovan'; medsokande 'Nej'; ny obligatorisk 'Planerar ni att anlita certifierade byggbedömare i byggprocessen? *' -> guiden: 'Nej om ni inte anlitar certifierad byggbedömare, annars Vet inte' (kundens avsikt, ingen regelgrund); byggstart frivillig; 'Hur många fastigheter gäller ärendet? *' -> 1; 'Vad vill du göra? *' -> 'Installation av eldstad eller rökkanal'; E-post * och Telefon * obligatoriska och inte forifyllda. Kartpunkten ar forvald men faltet ar obligatoriskt: guiden ber kunden kontrollera att punkten ligger pa ratt byggnad och flytta den annars. Sista knapp: kartlaggningen namner ingen -> null och generisk text, skriv inte 'Slutför'. Kopiera INTE ur forslag_0114.json: dop_skorsten.kalla.citat, 'kunden behover inte peka', skalor [100], sista_knapp, sok_fastighet_kryss. Ordet 'ByggR' far inte sta i kundtext for 0114. lage 'kravs' betyder kommunens krav (i e-tjansten ar inga bilagor tvingande); kontrollplan med i listan over kommunens krav. Kommunens sida kraver plan-, fasad- och SEKTIONSRITNING samt en GAVELFASAD som visar skorstenens hojd over taknock och taktackningsmaterial, och prestandadeklaration for eldstad och rokkanal: kontrollera vilka av dessa StartKlart genererar i dag. Det som inte genereras markeras i guiden som 'tas fram av entreprenoren/kunden' med kommunens exakta krav - hitta inte pa att vi levererar det. Ritmotorn andras inte; redovisa luckan under Forslag.
Nyckelord: etjanst_svar

## BMD - kundguiden (T)
1. guide_0114.txt till output/kartlaggning_745/, diff mot output/kartlaggning_737/guide_0114.txt hela i rapporten. Kontroll: en sida, exakta faltnamn, forvald kartpunkt (kontrollera att punkten ligger pa ratt byggnad), byggbedomarfragan, sektions/gavelkravet, inga hittepa-varden.
2. Ratta 744 (0191): bilageraderna i guiden visar interna id:n ('dop_eldstad', 'kontrollplan') i stallet for filnamn. Ska visa zip-filens filnamn (t.ex. 3a_..., 4_Kontrollplan.pdf) som for ovriga kommuner. Kontrollplan-texten i 'Övriga upplysningar' ska namna filnamnet.
3. Ratta 744 (0191): ta bort 'Du får en bekräftelse via e-post från kommunen.' i sista steget (kartlaggningen visar bara 'Notifieringar: E-post', inget om bekraftelse). Sok igenom alla guider efter meningen; den far inte finnas nagonstans om inte kartlaggningen for kommunen stoder den - redovisa traffar.
4. Visa att ovriga guider (fas A + 0184/0380/0183/0139/0187) ar oforandrade utom punkt 3.
Nyckelord: kundguide

## BME - tester, commit
1. tests/test_kundguide_fasB_745.py for 0114 + test att ingen bilagerad i nagon guide visar ett internt id (dop_eldstad, dop_skorsten, kontrollplan som ensamt ord) + test att meningen i punkt 3 saknas for 0191.
2. Riktat som 744, sedan sviten EN gang: bash scripts/svit.sh 745; vanta med grep '^SVIT RESULTAT' /tmp/svit_745.log. Kanda instabila far koras om en gang med SVIT_FILER.
3. Bara gront: commit 'Ko 745: Fas B profil + kundguide 0114 Upplands Vasby; 0191 filnamn och ogrundad mening' och git push origin main. Ingen deploy.
Nyckelord: SAMLAT
