# 748 - Slutfor 747 (pilot=True, ostagat i working tree) + rattningar efter riktig pilotkontroll och regelgranskning 747. Pa main, INGEN deploy.

START: working tree har 747:s ostagade andringar i exakt dessa 9 filer: scripts/pilotklart.py, static/js/kommuner.js, startklart/data/kommuner/{0114,0139,0183,0184,0187,0191,0380}.json. Det ar forvantat - behall dem. Andra ostagade filer: STOPP. Las output/korningar/747/rapport.md HELA.

Skrivet 2026-12-02 av Claude. Underlag: output/granskning_regel/747.md (LAS HELA - den ar facit for vad som ska andras) + kartlaggningarna output/spec/kartlaggning_<kod>_2026-12-01.md. Rapportera under BML, BMM, BMN, exakt de.

## Tillatna filandringar
- 747:s 9 filer ovan.
- startklart/rules/bilagor.py: BARA robusthet - max_mb som inte ar ett tal (t.ex. 'kalla_saknas' fran _grund.json) behandlas som _DEFAULT_MAX_MB; okant bilagor.format behandlas som 'separata' (inte 'bada'). Ingen annan logik andras.
- startklart/data/kommuner/0184.json, 0380.json, 0183.json, 0139.json, 0187.json, 0191.json, 0114.json; data/byggr/<samma>.json
- startklart/generators/kundguide.py, startklart/mejl/innehall.py (bara for BMM.3-4)
- tests/test_kundguide_fasB_74*.py, nya tests/test_kundguide_fasB_748.py; befintliga testforvantningar enligt testmandatet med diff.
- Inga andringar i data/regler/, ritmotor, formular, produktionsconfig.

## BML - profilerna (D)
0. 747-felen: (a) 0183/0139/0187 HTTP 500 (max_mb str) - rattas via bilagor.py-robustheten ovan OCH profilernas max_mb/max_mb_totalt ur kartlaggningen (200 MB totalt) dar kalla finns. (b) 0191 format 'en_handling_per_fil' och 0380 'ensidiga' -> bilagor.format 'separata'; den kommunspecifika regeln flyttas till ny nyckel bilagor.filkrav (samma varde) och kundguiden ska fortfarande varna (kontrollera texten oforandrad).
1. Ta bort pahittade citat: 0184 fasad_kalla.citat 'Fasadritning som separat rubrik'; dop_skorsten.citat med e-tjanstens URL i 0184/0380/0183/0139 -> ersatt med kalla {beskrivning: 'StartKlart produktbladsregel (Max 2026-11-30)', typ: intern} utan citat/URL; 0187 prestandadeklaration.kalla + dop_skorsten.citat 'kommunen kraver alltid DoP' -> bort (ingen kalla; behall faltet som e-tjanstens rubrik).
2. 'Äganderatt' -> 'Äganderätt' i 0183/0139/0187 (under_enbostadshus, val_agande, kundguide_noter).
3. Fasadritning: 0380 och 0139 - fasadritning med vid ny invandig skorsten (kommunens sida enligt kartlaggningen; 0380: 1:100, placering, hojd, material, kulor). Satt fasadritningsnivan sa att paketet och guiden tar med den. 0183: ingen andring i krav, men note att bygglov kan kravas om ny skorsten andrar yttre utseende (kartlaggningens text, ordagrant om den finns).
4. Obligatoriska val som saknas: 0184 'Ange ärendetyp *', 'Välj en åtgärd *' -> 'Eldstad', 'Vad vill du göra? *' -> 'Installation av eldstad eller rökkanal'; 0380 'Välj en åtgärd *' -> 'Eldstad och rökkanal', 'Vad gäller ditt ärende? *' (alternativ ur kartlaggningen). Exakta etiketter ur kartlaggningen.
5. Pastaenden utan kalla -> null/bort: 0184 skalor och sista_knapp/byggstart om kartlaggningen inte nar dit (den slutar ca 73 %): sista_knapp null, byggstart null med not 'okand - kartlaggning ofullstandig'; 0183/0139 sista_knapp 'Ansök' + 'ingen granskningssida' bara om respektive kartlaggning visar det, annars null (generisk text) - Vaxholms (0187) varde far inte kopieras; 0139/0187 skalor 1:100 bort om ej i kalla; 0183/0139/0187 byggstart tvingande=false -> null om ej i kalla. 0187: Hojdberakning-pdf som bilagerad om kartlaggningen anger den som handling, annars kvar som not.
Nyckelord: etjanst_svar

## BMM - kundguiden (T)
1. Kontaktsteg: lista exakt de obligatoriska falten som inte ar forifyllda per kartlaggning (0184: Adress, Postnummer, Ort, E-post, Telefon; 0380: Adress, Postnummer, Ort, E-post, Telefon).
2. 0380: byggstart i ratt steg (sista steget enligt kartlaggningen).
3. Vikt (ALLA kommuner med vikt-falt, aven fas A): 'Se prestandadeklarationen' -> 'Fyll i eldstadens vikt i kg (står i produktbladet eller monteringsanvisningen)' nar vikt saknas i underlaget. Vikt finns inte i en DoP.
4. Kolumnen 'Fil i zip-filen': kontrollera via PRODUKTIONSVAGEN (routes/eldstad.py::_arcname_map, generate_kundguide) att inga interna id (dop_eldstad, dop_skorsten, kontrollplan, situationsplan) visas for nagon kommun. Finns de bara i diagnostikskript: redovisa, ingen andring.
5. Generera alla guider (18) till output/kartlaggning_748/ och visa diff mot 745 per kommun.
Nyckelord: kundguide

## BMN - tester, commit
1. tests/test_kundguide_fasB_748.py: inga citat-falt med URL utan kalla i fas B-profilerna, 'Äganderätt' stavat ratt, fasadritning med for 0380/0139 vid ny invandig skorsten, obligatoriska val i 0184/0380, ingen 'Se prestandadeklarationen' for vikt i nagon guide, inga interna id i bilagekolumnen.
2. Riktat tests/*kundguide*, *pilotklart*, *profil*, sedan sviten EN gang: bash scripts/svit.sh 748; vanta med grep '^SVIT RESULTAT' /tmp/svit_748.log. Kanda instabila far koras om en gang med SVIT_FILER. Kor python3 scripts/pilotklart.py --alla --ut output/korningar/748/pilotklart (lokalt, riktig generering). Krav: 17 PASS + 0114 KAND LUCKA (ritningsgap), 0 FAIL. FAIL: redovisa och STOPP fore commit.
   747:s testandringar (18 pilotkommuner) ingar: test_kommunprofil_571, test_rivning_pilot_223, test_pilotkommuner_180, test_etjanst (422-texten), test_pilotklart_fasB_746, test_kundguide_fasB_745 (pilot True), test_kommunnamn_241 (+7 namn/fastigheter ur MATRIS), fixtures/kommunprofil_baslinje_571.json.
3. Bara gront: commit 'Ko 747/748: Fas B som pilotkommuner + rattningar efter pilotkontroll och regelgranskning' och git push origin main. Ingen deploy.
Nyckelord: SAMLAT
