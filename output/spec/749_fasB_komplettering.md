# 749 - Fas B: profiler + kundguide efter kartlaggningens komplettering 2026-12-02 (0184, 0183, 0139). Pa main, INGEN deploy.

Skrivet 2026-12-02 av Claude. Regelgranskning output/granskning_regel/749.md: Godkand med andringar, inarbetade. Underlag: avsnitten '## Komplettering 2026-12-02 kväll' sist i output/spec/kartlaggning_0184_2026-12-01.md, _0183_, _0139_ (LAS HELA filerna) + output/korningar/748/rapport.md + output/granskning_regel/749.md. Rapportera under BMO, BMP, BMQ, exakt de.

## Tillatna filandringar
- startklart/data/kommuner/0184.json, 0183.json, 0139.json (+ 0187.json bara for punkt BMO.3); startklart/generators/kundguide.py och startklart/mejl/innehall.py bara om data inte racker.
- Befintliga testforvantningar enligt testmandatet, med diff. Inga andringar i regler, ritmotor, formular, produktionsconfig.

## BMO - profilerna (D)
1. 0184: stegordning enligt kompletteringen (Typ ansökan/anmälan -> Välj fastighet -> Information om fastigheten -> Vad ska du göra? -> Eldstad -> Bilagor -> Privatperson/företag -> Uppgifter om sökande -> Övrig information -> Sammanfattningssida). sista_knapp 'Slutför' (nu med kalla). byggstart {etikett 'Ange önskat datum för byggstart', tvingande false, format null, steg 'Övrig information'}. Kontaktfalt obligatoriska ej forifyllda: Adress, Postnummer, Ort, E-post, Telefon. Fragan om Bolagsverkets 'Mina ombud' -> Nej (bara om den visas).
2. 0183 och 0139: sista steg 'Personuppgifter' (Namn, Personnummer, Adress forifyllda; Telefon och E-postadress frivilliga), sista_knapp 'Ansök' som skickar direkt utan granskningssida (nu med kalla for bada). byggstart {etikett 'Ange tidpunkt för planerad byggstart', steg 'Anmälan', format 'MM/DD/ÅÅÅÅ', tvingande false, villkorad true, not 'visades 2026-12-01, ej 2026-12-02'}. Telefon/E-postadress: guiden rekommenderar att de fylls i.
3. 0187: sista steg Personuppgifter + 'Ansök' enligt egen kartlaggning; byggstart villkorad som 0183/0139 (samma formular); markera INTE Telefon/E-postadress som frivilliga (ingen kalla).
Nyckelord: etjanst_svar

## BMP - kundguiden (T)
Generera guide_0184/0183/0139/0187.txt till output/kartlaggning_749/, diff mot 748. Kontroll: 0184 sista steget 'Klicka Slutför' efter Sammanfattningssidan, kontaktfalten listade, byggstart frivillig i Övrig information; 0183/0139/0187 'Klicka Ansök. OBS: anmälan skickas direkt — det finns ingen granskningssida.' och villkorad byggstartsrad: 'Om fältet Datum för byggstart visas på sidan Anmälan: ange planerat startdatum (MM/DD/ÅÅÅÅ). Fältet är inte obligatoriskt. Arbetet får inte påbörjas förrän kommunen gett startbesked.' (byggstart aldrig obligatorisk; i Python-kod skrivs icke-ASCII som \u-escapes); en sida; inga hittepa-varden. Ovriga 14 guider oforandrade (visa).
Nyckelord: kundguide

## BMQ - tester, commit
1. tests/test_kundguide_fasB_749.py for punkterna ovan.
2. Riktat tests/*kundguide*, *pilotklart*, *profil*, sedan sviten EN gang: bash scripts/svit.sh 749; vanta med grep '^SVIT RESULTAT' /tmp/svit_749.log; kanda instabila far koras om en gang med SVIT_FILER. python3 scripts/pilotklart.py --alla --ut output/korningar/749/pilotklart: 17 PASS + 0114 KAND LUCKA, 0 FAIL.
3. Bara gront: commit 'Ko 749: Fas B efter kartlaggningens komplettering (0184, 0183, 0139)' och git push origin main. Ingen deploy.
Nyckelord: SAMLAT
