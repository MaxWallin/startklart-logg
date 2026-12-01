# Session 720 - Produktbladsregeln (Max 2026-11-30) + kundguiden en sida for alla 10 + 'Skicka in'-texter. Pa main, INGEN deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BJL, BJM, BJN, exakt de och inga andra.

## Beslut (Max 2026-11-30, chatten)
Produktblad: ladda upp PRESTANDADEKLARATIONEN (DoP) i kommunens produktblads-/produktinformationsfalt FORUTSATT att e-tjansten INTE har ett separat falt for prestandadeklaration. Har kommunen ett separat DoP-falt: DoP dar, och produktbladsfaltet far tillverkarens MONTERINGSANVISNING om registret har en for vald eldstad/skorsten (doktyp monteringsanvisning finns redan), annars tomt. Ingen migration (006 rors inte), ingen ny skordning.
Kommuner (kartlaggning 2026-11-30, output/spec/kartlaggning_<kod>_2026-11-30.md):
- 0162 Danderyd: "Broschyr", inget DoP-falt -> DoP (eldstad + skorsten) i Broschyr.
- 2380 Ostersund: "PRODUKTBESKRIVNING", inget DoP-falt -> DoP i Produktbeskrivning.
- 2580 Lulea: "Teknisk beskrivning och prestandadeklaration" (ett falt) -> DoP dar (som idag).
- 0186 Lidingo: "Produktinformation" + separat "Prestandadeklaration" -> DoP i Prestandadeklaration; monteringsanvisning(ar) i Produktinformation om de finns.
- Ovriga 6: oforandrat (DoP dar profilen redan lagger den).

## BJL - produktblad
1. Las nuvarande bilagemappning (upload_rader / profilernas bilagor) for 0162, 2380, 2580, 0186 och redovisa i en tabell: falt -> filer idag.
2. Andra bara det som avviker fran beslutet. For 0186: hamta monteringsanvisning via befintlig registerfunktion (samma som DoP men doktyp monteringsanvisning); finns ingen: inget i faltet, ingen text som pastar att den finns. Lagg filen i zip-paketet med beskrivande namn och i kundguidens bilagetabell.
3. Redovisa tabellen efter andring.
Nyckelord: prestandadeklaration.

## BJM - kundguiden
1. tests/test_kundguide_z3.py: utoka _KODER till alla 10 kartlagda kommuner (0160, 0115, 0188, 0117, 0162, 0123, 0163, 0186, 2380, 2580) i test_en_sida och ovriga tester dar det ar rimligt. Ingen kod tas bort ur testet.
2. Fa alla 10 att rymmas pa en sida (2380 var 2 sidor i deploy 718) utan att ta bort innehall och utan mindre brodtext an idag; redovisa hur.
3. Stegrubriken 'Granska och skicka in' -> 'Granska och klicka <sista_knapp>' (Slutför / Signera och skicka in) dar profilen har sista_knapp. Texten om att skicka in kontrollplan och sotarintyg efter startbeskedet far sta kvar (den handlar om senare inskick), men ska inte innehalla knappnamnet 'Skicka in' med versal som om det vore en knapp.
Nyckelord: en sida.

## BJN - tester, commit
1. Nya/andrade tester: produktbladsregeln per kommun (0162, 2380, 2580, 0186 med och utan monteringsanvisning), en sida for alla 10.
2. Riktat: tests/*kundguide*, tests/*bilag*, tests/*dop*, tests/*eldstad*. Sedan hela sviten EN gang (bash scripts/svit.sh 720), maste vara gron (kanda instabila far koras om seriellt en gang).
3. Commit 'Ko 720: produktbladsregeln (DoP dar inget separat DoP-falt, Lidingo monteringsanvisning) + kundguiden en sida for alla 10' + git push origin main. Ingen deploy.
Nyckelord: SAMLAT.
