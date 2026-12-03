# 757 - Fas C steg 1: profiler + kundguide for 0127 Botkyrka och 0138 Tyreso (Solna-monstret). pilot FALSE (ej valbara). Pa main, INGEN deploy.

Skrivet 2026-12-03 av Claude ur 756 (output/kartlaggning_756/diff.md, ordning 0127 -> 0138 -> ...). Max 2026-12-02: Fas C = resten av Stockholms lan. Kors forst EFTER deploy 754 och 755. Rapportera under BNQ, BNR, BNS, exakt de.

## Underlag (las HELA)
- output/kartlaggning_756/diff.md (Oversikt, 0127, 0138, per omrade)
- output/kartlaggning_756/forslag_0127.json, forslag_0138.json
- output/spec/kartlaggning_0127_2026-12-02.md, kartlaggning_0138_2026-12-02.md (facit; vid konflikt galler kartlaggningen, redovisa)
- Monster: startklart/data/kommuner/0184.json (Solna, samma plattform och sida) + output/granskning_regel/744.md, 745.md, 747.md, 749.md, 757.md (samma fel far inte upprepas).

## Tillatna filandringar
- Nya: startklart/data/kommuner/0127.json, 0138.json (pilot false); startklart/data/byggr/0127.json, 0138.json om 0184 har motsvarande fil; tests/test_kundguide_fasC_757.py.
- Andras bara om det kravs for att profilen ska lasas: startklart/data/kommun_register* (redovisa varfor). INTE static/js/kommuner.js PILOTKOMMUNER, scripts/pilotklart.py, data/regler/, ritmotorn, formularet eller produktionsconfig.
- Befintliga testforvantningar far andras bara om de foljer av andringen (testmandat 2026-11-27), med diff.

## BNQ - profilerna (D)
Skapa 0127.json och 0138.json ur forslagen, kontrollerade mot kartlaggningarna: plattform, etjanst_svar (exakta etiketter; de sex eldstadsfalten obligatorisk=false), fasadfraga 'Påverkas fasad av installationen eller ändringen? *' (exakt ur kartlaggningen), byggnadstyp exakt (0127 7 alternativ, 0138 5 alternativ), byggstart (som kartlaggningen, annars null), sista_knapp ur kartlaggningen (annars null -> generisk), kartpunkt_forvald (0138 true, 0127 false), bilagefalt med exakta rubriker och produktbladsregeln (0127: DoP under 'Produktbeskrivning'; 0138: DoP under 'Produktinformation'), kontaktfalt (E-post* + Telefon*, Mobil frivillig), 0138 Adress/Postnummer/Ort EJ forifyllda. 0138: sektionsritning = kand lucka (ritmotor del b), markeras som i 0114 men utan att pasta att kommunen kraver mer an kartlaggningen sager. 0127: kommunens krav pa mattsatt skorstenshojd + bredd pa fasadritning bara om det star ordagrant i kartlaggningen. Hitta inte pa: saknas uppgift -> null och redovisa. Citat bara ordagrant ur kartlaggningen med URL, annars 'kalla_saknas'. Aldrig 'bekräftelse via e-post'. Tillampa ALLA rattningar och tillagg i output/granskning_regel/757.md (regelgranskningen av forslagen) och redovisa varje. las_profil ska lasa bada utan fel; pilot false.
Nyckelord: etjanst_svar

## BNR - kundguiden (T)
Generera guide_0127.txt och guide_0138.txt (som 756/gen_guide, kringga pilotkontrollen bara i hjalpskriptet under output/korningar/757/) till output/kartlaggning_757/ och diffa mot output/kartlaggning_756/guide_<kod>.txt; visa diffen. Kontrollera: en sida, exakta faltnamn, ratt sista knapp, inga hittepa-varden, vikt-text som Fas B. Kodandring i kundguide.py bara om nagot inte gar med data - minsta mojliga, redovisa.
Nyckelord: kundguide

## BNS - tester, commit
1. tests/test_kundguide_fasC_757.py: profilen laddas (pilot false), Fyll i-avsnittet, etiketter exakta och i ordning, sista knapp, byggstart, en sida, inga forbjudna fraser ('bekräftelse via e-post', 'DoP', 'Se prestandadeklarationen').
2. Riktat: tests/*kundguide*, *profil*, *pilot*. Sedan sviten EN gang: bash scripts/svit.sh 757. Kanda instabila (ag2, iphone_oinzoomat, planritning_rum_ui_316, fasad_forhandsvisning_463, pyproj 0162) far koras om en gang med SVIT_FILER.
3. Bara gront: commit 'Ko 757: Fas C profiler + kundguide 0127 Botkyrka och 0138 Tyreso (ej valbara)' och git push origin main. Ingen deploy.
Nyckelord: SAMLAT
