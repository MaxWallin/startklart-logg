# 742 - Fas B steg 1-2: profiler + kundguide for 0184 Solna och 0380 Uppsala. Pa main, INGEN deploy.

Skrivet 2026-12-02 av Claude. Max 2026-12-02: Fas B hogst upp (1A) och ordningen 0184 -> 0380 -> 0183/0139/0187 -> 0191 -> 0114 Godkanns (2). Rapportera under BLS, BLT, BLU, exakt de.

## Underlag (las HELA)
- output/kartlaggning_737/diff.md (avsnitt Oversikt, 0184, 0380, ordning)
- output/kartlaggning_737/forslag_0184.json, forslag_0380.json
- output/spec/kartlaggning_0184_2026-12-01.md, kartlaggning_0380_2026-12-01.md (de ar facit; vid konflikt galler kartlaggningen, redovisa)
- Monster: startklart/data/kommuner/0186.json (Lidingo, samma plattform) och 717/729c-strukturen (etjanst_svar, exakta faltnamn).

## Tillatna filandringar
- Nya: startklart/data/kommuner/0184.json, 0380.json; startklart/data/byggr/0184.json, 0380.json om fas A-kommunerna har motsvarande fil; tests/test_kundguide_fasB_742.py.
- Andras bara om det kravs for att profilen ska lasas: startklart/data/kommun_register* eller listor over kommunkoder (redovisa varfor). Inga andringar i data/regler/, ritmotorn, formularet eller produktionsconfig.
- Befintliga testforvantningar far andras bara om de foljer av den godkanda andringen (testmandat 2026-11-27), med diff i rapporten.

## BLS - profilerna (D)
Skapa 0184.json och 0380.json ur forslagen, kontrollerade mot kartlaggningarna: plattform, etjanst_svar (exakta etiketter, frivilliga falt markerade obligatorisk=false; 0380 marke/modell obligatorisk), fasadfraga (0184 'Paverkas fasad av installationen eller andringen? *', 0380 'Kommer byggnadens yttre utseende att paverkas? *' - exakt stavning ur kartlaggningen), byggnadstyp (0184 utan Annan byggnad), byggstart (0184 null, 0380 tvingande ÅÅÅÅ-MM-DD), sista_knapp 'Slutför', kartpunkt_forvald false, bilagefalt med exakta rubriker, produktbladsregeln (0184: DoP i Produktinformation; 0380: DoP eldstad under EU-forsakran, DoP skorsten under Ovriga filtyper), skala situationsplan 0380 1:400, 0380 ensidiga filer + 40 MB/fil 100 MB totalt, 0184 fakturamottagare + medsokande tvingande. Hitta inte pa: saknas uppgift i kartlaggningen -> null och redovisa. las_profil ska lasa bada utan fel.
Nyckelord: etjanst_svar

## BLT - kundguiden (T)
Generera guide_0184.txt och guide_0380.txt (som 737/gen_guide) till output/kartlaggning_742/ och diffa mot output/kartlaggning_737/guide_<kod>.txt; visa hela diffen i rapporten. Kontrollera: en sida, exakta faltnamn (aldrig kortade), ratt sista knapp, byggstart tvingande for 0380, varning ensidiga filer/MB for 0380, inga hittepa-varden ('Fyll i' nar data saknas). Kodandring i kundguide.py/innehall.py bara om nagot av detta inte gar med data - minsta mojliga, redovisa.
Nyckelord: kundguide

## BLU - tester, commit
1. tests/test_kundguide_fasB_742.py: for 0184 och 0380 - profilen laddas, avsnittet Fyll i finns, etiketter i ratt ordning och exakta, sista knapp, byggstart (0380 tvingande, 0184 saknas), en sida.
2. Riktat: tests/*kundguide*, *innehall*, *mejl_kund*, *pilotklart*, *profil*. Sedan sviten EN gang: bash scripts/svit.sh 742; vanta med grep '^SVIT RESULTAT' /tmp/svit_742.log. Kanda instabila far koras om en gang med SVIT_FILER.
3. Bara helt gront: commit 'Ko 742: Fas B profiler + kundguide 0184 Solna och 0380 Uppsala (kartlaggning 2026-12-01)' och git push origin main. Ingen deploy.
Nyckelord: SAMLAT
