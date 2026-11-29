# 617 — Kundguiden for blankettkommun (Åre 2321): bort med e-tjanst/BankID/uppladdning, ratt svenska. Gren main. Ingen deploy.

Dagsession 2026-11-23. Deploy 616 (produktion 1b9edf2) visade Åre-guiden (output/e2e_prod_616/guide_2321.txt) med fel for en blankettkommun: 'Du behöver eget BankID', '5 filer att ladda upp', knappen 'Öppna e-tjänsten · e-tjanster.are.se', avsnittet 'Fyll i uppgifter' med 'Fråga i e-tjänsten'/'Vad vill du göra', 'Oppna den i webblasaren' (saknar å/ä/ö), 'm.m..' (dubbel punkt), samt sokanderoll-steget. Kalla: output/spec/kartlaggning_2321_2026-11-23.md. HEAD main 38ba23d.

## AVF — Guiden
For kommuner med inskicksvag 'blankett' (bara 2321 idag; ovriga tio oforandrade, baslinjen 571 och deras guider byte for byte lika):
- Rubrikraden: 'Tar cirka 10 minuter', inte BankID; filraden: '5 filer att bifoga' (antal ur zip).
- Steg 1 'Öppna blanketten': knapp/lank 'Öppna blanketten · e-tjanster.are.se' till blankettlanken; text 'Blanketten heter Ansökan om bygglov, anmälan m.m. Öppna den i webbläsaren eller ladda ner PDF:en.' (en punkt, svenska tecken).
- Steg 2 'Fyll i blanketten': under 'Ärendet avser' kryssa 'Eldstad/rökkanal'; under 'Bifogade handlingar' kryssa de bifogade; uppgifterna ur nuvarande 'Fyll i uppgifter'-tabell far finnas kvar men rubriken blir 'Uppgifter att skriva i blankettens Beskrivning av projekt' och kolumnen 'Fråga i e-tjänsten' blir 'Uppgift'.
- Steg 3 'Skicka': 'Skicka den ifyllda blanketten och filerna från paketet till byggenheten@are.se.'
- Inget sokanderoll-steg, ingen QR/'Skanna med mobilen' mot e-tjansten, inga orden 'e-tjänst', 'BankID' eller 'ladda upp' i 2321-guiden.
- kundguide_layout.py far andras for detta. Mejltexten (mejl/innehall.py) for 2321 granskas med samma krav.
## AVG — Prova
Nya/andrade asserts i tests/test_kommunprofil_2321_615.py (guidetext: forbjudna ord saknas, blankettlank, byggenheten@are.se, inga ASCII-ersattningar 'Oppna'/'webblasaren'). Kor test_kommunprofil_2321_615, test_kundguide_j2, test_kommunprofil_571, test_zip_i_guide_och_mejl, test_mejl_facit, test_observera_ordning, test_kundguide*.py, test_frontend_kontrakt. Generera ÅRE LIEN 3:18 lokalt (mock), rendera kundguiden (alla sidor) 120 dpi till output/korningar/617/bilder/ och oppna med Read; guidetext till guide_2321.txt. Kontrollera att guiden for 0160 LAHÄLL 12:9 ar oforandrad (diff mot fore). HELA SVITEN KORS INTE.
## AVH — Avslut
Commit 'Kundguide for blankettkommun (617)' + push main. granska.py --session 617 --bas 38ba23d. Rapport output/korningar/617/rapport.md, Forslag sist. Sist: HEAD main, origin/main, git branch --show-current, git status, raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
