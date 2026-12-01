# Session 717 - Kundguiden: tabell "Fyll i sa har i e-tjansten" (eldstadsfalt med fardiga svar, fasadfraga, byggnadstyp, byggstart, sista knappen) for de 10 kartlagda kommunerna. Pa main, INGEN deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BIX, BIY, BIZ, exakt de och inga andra.

## Bakgrund
Max 2026-11-30 (klickfraga): "Profiler + kundguide". Underlag: output/kartlaggning_716/diff.md (las HELA), output/spec/kartlaggning_<kod>_2026-11-30.md, output/kartlaggning_716/gen_guide.py (genererar guide_<kod>.txt for standardfallet). Kod: startklart/generators/kundguide.py (_bygg_steg m.fl.), startklart/mejl/innehall.py (stegtexter), startklart/data/kommuner/<kod>.json, startklart/data/byggr/<kod>.json. Kommunernas krav och regler (data/regler/) andras INTE.

## BIX - data i profilerna (D)
For de 10 kommunerna (0160, 0115, 0188, 0117, 0162, 0123, 0163, 0186, 2380, 2580) lagg till i profil-JSON under "eldstad" ett nytt block "etjanst_svar" (eller motsvarande namn som passar befintlig struktur) med EXAKTA etiketter ur kartlaggningen 2026-11-30:
- "falt": lista over eldstadsfalten i kommunens ordning: {"etikett": <exakt text>, "obligatorisk": true/false, "kalla": "marke_modell"|"marke_modell_rokkanal"|"vikt"|"underlag"|"installator"|"forbranningsluft"|"tilluft_grannar"|"fritext"}. 0160 har inga falt (punktlista) -> tom lista + "fritext_falt". 0162 bara tilluft + fritext. 0123 saknar installator, fritext heter "Ev kommentar". 2380 har eldstad och rokkanal separat.
- "fasadfraga": exakt etikett eller null (0188, 2580 null).
- "byggnadstyp": {"etikett": <exakt fragetext>, "alternativ": [...exakta...], "val_enbostadshus": <alternativet som ska valjas for villa>} eller null (0117).
- "byggstart": {"etikett": ..., "tvingande": true/false} eller null.
- "sista_knapp": "Slutför" (Sokigo) / "Signera och skicka in" (2580).
- "kartpunkt_forvald": true/false; "sok_fastighet_kryss": true/false.
- 2380: "sotarprotokoll_kryss": exakt text. 2580: "referens_tvingande": true, "ange_rum": true, "avkryssa_uppdatera_kontakt": true.
- 2580: fasadritning kravs vid ny skorsten (bugg enligt 716 Forslag) - satt lage sa att guiden sager det.
Nyckelord: etjanst_svar.

## BIY - kundguiden (T)+(N)
1. Nytt avsnitt i kundguiden (samma stil som bilagetabellen "Falt i e-tjansten | Fil i zip-filen"): rubrik "Fyll i så här i e-tjänsten", tabell "Fält i e-tjänsten | Skriv/välj". Rader i kommunens ordning ur etjanst_svar. Svar hamtas ur formulardata/DoP som redan finns i genereringen:
   - marke_modell: tillverkare + modell for eldstaden (och rokkanalen dar kommunen fragar separat / "<eldstad> med <skorsten>" dar ett falt).
   - vikt: eldstadens vikt i kg om den finns i underlaget, annars "Se prestandadeklarationen (bifogad)".
   - underlag: ur formularets bjalklag/platta om det finns, annars "Se konstruktionshandling (bifogad)" om sadan genereras, annars "Bjälklag" ska INTE gissas - skriv "Fyll i: platta på mark eller bjälklag".
   - installator: entreprenorens foretagsnamn ur formularet.
   - forbranningsluft: fast text "Via befintliga tilluftsventiler i rummet" ENDAST om formularet saknar uppgift - annars formularets varde. Om osakert: "Fyll i".
   - tilluft_grannar: "Nej, inga kända tilluftsintag i närheten" som forslag med markering att kunden ska kontrollera.
   - fritext: kort standardtext "Installation av <eldstad> med <skorsten> i <byggnadstyp>. Se bifogade handlingar."
   - fasadfraga: "Ja" vid utanpaliggande skorsten / ny skorsten genom tak synlig fasad enligt profilens fasad_paverkas.mappning, annars "Nej".
   - byggnadstyp: val_enbostadshus (eller motsvarande ur formularets byggnadstyp).
   - byggstart: "Ett datum efter att du fått startbesked (t.ex. om 6 veckor), format ÅÅÅÅ-MM-DD" - tvingande markeras.
   Hitta pa INGA varden: saknas uppgift -> "Fyll i" (kunden fyller sjalv).
2. Stegtexter: sista steget anvander sista_knapp ("Klicka Slutför" i stallet for "Skicka in"); kartpunkt utan forval -> "Klicka på huset i kartan"; sok_fastighet_kryss -> "Kryssa i Sök fastighet om du inte äger fastigheten själv"; 2380 sotarprotokoll; 2580 Referens/Ange rum/avkryssa uppdatera kontaktuppgifter. 0162: "En ritning per fil". 0188: "Flera ritningar i samma PDF laddas bara upp under Övriga bilagor" (bara om paketet har samlad PDF).
3. Generera om guide_<kod>.txt for alla 10 med gen_guide.py till output/kartlaggning_717/ och diffa mot output/kartlaggning_716/: redovisa diffen for 0115, 0162, 2380, 2580 i rapporten (hela), ovriga i sammandrag.
Nyckelord: kundguide.

## BIZ - tester, commit
1. Nya tester tests/test_kundguide_etjanst_717.py: for varje av de 10 kommunerna att avsnittet finns, att raderna kommer i ratt ordning med exakta etiketter, att inga "hittepa"-varden uppstar nar data saknas ("Fyll i"), att sista steget har ratt knapptext.
2. Befintliga kundguidetester som andras av den godkanda andringen far uppdateras (testmandat 2026-11-27), varje andring med diff i rapporten. Faller annat: regression, ratta koden.
3. Riktat: alla tests/*kundguide*, *innehall*, *mejl_kund*, *pilotklart*. Sedan sviten EN gang (bash scripts/svit.sh 717). STOPP-regel som tidigare (kanda instabila tester far koras om seriellt en gang).
4. Commit 'Ko 717: kundguiden fyll-i-tabell per kommun ur inloggad kartlaggning 2026-11-30' och git push origin main (timeout 600000 ms). Ingen deploy.
Nyckelord: SAMLAT.
