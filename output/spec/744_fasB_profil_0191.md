# 744 - Fas B steg 4: profil + kundguide for 0191 Sigtuna (Open ePlatform) + rattning av 743-text. Pa main, INGEN deploy.

Skrivet 2026-12-02 av Claude. Max 2026-12-02: Fas B hogst upp, ordning Godkanns. Bygger pa 742/743. Regelgranskning: output/granskning_regel/744.md (las den; dess FEL-rader ar redan inarbetade nedan). Rapportera under BLZ, BMA, BMB, exakt de.

## Underlag (las HELA)
- output/spec/kartlaggning_0191_2026-12-01.md (facit; vid konflikt med forslaget galler kartlaggningen, redovisa)
- output/kartlaggning_737/forslag_0191.json, diff.md avsnitt 0191
- output/korningar/743/rapport.md, startklart/data/kommuner/0183.json (struktur), Lulea 2580 (samma plattformsfamilj Open ePlatform)

## Tillatna filandringar
- Nya: startklart/data/kommuner/0191.json, startklart/data/byggr/0191.json; tests/test_kundguide_fasB_744.py.
- startklart/generators/kundguide.py och/eller startklart/mejl/innehall.py: minsta gren for plattform open_eplatform-sigtuna om 2580-grenen inte racker. Befintliga guider (alla andra kommuner) far inte andras utom punkt BMA.2.
- Befintliga testforvantningar bara enligt testmandat 2026-11-27, med diff. Inga andringar i data/regler/, ritmotorn, formularet eller produktionsconfig.

## BLZ - profilen (D)
0191.json enligt kartlaggningen: plattform Open ePlatform; inga eldstadsfalt; adress soks pa GATUADRESS (inte fastighetsbeteckning); 'Anmälan avser' kryss 'Installation eller väsentlig ändring av eldstad och/eller rökkanal' (exakt text ur kartlaggningen); Byggnadstyp 'En- och tvåbostadshus'; 'Gäller ärendet eldstad, rökkanal eller båda två?' -> Båda vid ny eldstad + ny rokkanal, Eldstad vid befintlig rokkanal; Kontrollansvarig 'Nej'; Medanmälare 'Nej'; byggstart null; sista knappar 'Gå till signering' och sedan 'Signera och skicka in'. Kontaktuppgifter: fastighetsagare-fragan och fakturaadress-fragan (obligatoriska) -> Ja som standard. Bilagor (pdf, Fotografi aven jpg; en handling per fil, max 100 MB): Situationsplan (valfri i formularet men kommunen begar den, 1:500 eller 1:1000), Planritning * (1:100), Fasadritningar (1:100), Prestandadeklaration * (DoP eldstad; DoP rokkanal bara vid Båda; insats i oppen spis: DoP for insatsen - som separata filer i samma falt), Fotografi (bara insats i oppen spis). Fasadritningar: guiden ber kunden ladda upp den trots att faltet ar valfritt. Byggnadstyp: fritidshus om kundens hus ar fritidshus (exakt alternativ ur kartlaggningen). Ta INTE med forslag_0191.json dop_skorsten.kalla.citat (finns inte i kartlaggningen) - anvand kartlaggningens text ordagrant. Kontrollplan: inget eget falt -> Claudes beslut (andringsbart): kunden laddar upp forslaget till kontrollplan i Prestandadeklaration-faltet som egen fil med filnamnet 'Forslag_till_kontrollplan.pdf' och skriver i 'Övriga upplysningar': 'Förslag till kontrollplan finns som egen fil under Prestandadeklaration.' Reserv i guiden: kommunen kan begara komplettering; kontrollplanen kravs for startbesked. Kontrollera att vara genererade situationsplaner har skala 1:500 eller 1:1000 for 0191; om inte: redovisa, andra inte ritmotorn.
Nyckelord: etjanst_svar

## BMA - kundguiden (T)
1. guide_0191.txt till output/kartlaggning_744/, diff mot output/kartlaggning_737/guide_0191.txt hela i rapporten. Kontroll: en sida, exakta faltnamn, gatuadress-sok, 'en handling per fil', tva knappar i ratt ordning, kontrollplan-instruktionen, inga hittepa-varden.
2. Ratta 743: meningen 'Du får en bekräftelse via e-post från kommunen.' i sokigo_medborgarservice-steget finns inte i kartlaggningen -> ta bort den (behall 'OBS: anmälan skickas direkt — det finns ingen granskningssida.'). Uppdatera test_kundguide_fasB_743 om den kontrollerar meningen. Regenerera guide_0183/0139/0187 och visa diffen (bara den meningen).
3. Visa att guide_0184/0380/0186 och 2580 ar oforandrade.
Nyckelord: kundguide

## BMB - tester, commit
1. tests/test_kundguide_fasB_744.py for 0191 (profil laddas, etiketter/ordning, inga eldstadsfalt, gatuadress, bada knapparna, kontrollplan-instruktion, en sida) + ett test att ingen medborgarservice-guide innehaller 'bekräftelse via e-post'.
2. Riktat som 743, sedan sviten EN gang: bash scripts/svit.sh 744; vanta med grep '^SVIT RESULTAT' /tmp/svit_744.log. Kanda instabila far koras om en gang med SVIT_FILER.
3. Bara gront: commit 'Ko 744: Fas B profil + kundguide 0191 Sigtuna; 743 bort ogrundad mening' och git push origin main. Ingen deploy.
Nyckelord: SAMLAT
