# 566b — Efter 566: tva fallande tester. Bara main, ingen deploy.

Bakgrund: 566 KLAR (main 37c9948, pushad). Vaderstreck ar ratt med Lahalls riktiga polygon (azimut 168,69: langsida mot oster, gavel mot soder), orienteringslogiken oforandrad, A/B borttaget. SAMLAT STOPP: 2 befintliga tester faller (output/korningar/566/rapport.md, ALG). Claude granskade bilderna 2026-11-20: ratt.

## ANS — test_fasadritning_aa rad 116-117
- Max beslut 2026-11-19 11:50 (Godkanns): fasader bara vaderstreck, A/B bort. Andra BARA tests/test_fasadritning_aa.py rad 116 och 117: 'FASAD MOT SÖDER (A)' -> 'FASAD MOT SÖDER' och 'FASAD MOT ÖSTER (B)' -> 'FASAD MOT ÖSTER'. Inga andra rader. Sparrar hooken andringen: STOPP for den delen, ga aldrig runt.
- Kor test_fasadritning_aa.py.

## ANT — test_501q (valmat_15x10 blad 1, matt vid x=1079,3 pt y=602,0 pt saknar hjalplinje)
- Testet andras INTE (inte godkant av Max).
- Ta fram vilket matt det ar (fasadritning.py fil:rad) och om hjalplinjen verkligen saknas i ritningen (rendera valmat_15x10 blad 1, 150 dpi, till output/korningar/566b/bilder/, titta pa omradet).
- Saknas hjalplinjen pa riktigt: rita den i fasadritning.py (samma stil som ovriga hjalplinjer). Andra inte texten 'Nyckelplan' och inga andra positioner.
- Finns den, eller ar mattet en del av nyckelplanen/planskissen: andra INGET, redovisa exakt orsak och STOPP for den delen (Max beslutar om testet).

## ANU — tester, avslut
- Kor test_fasadritning_aa, test_fasadritning_tva_blad_501, test_nock_vaderstreck_566, test_a_matt_562, test_planritning_565, test_pdf_layout_370, test_etiketter_overlapp_362, test_planritning_namnruta_537. HELA SVITEN KORS INTE.
- Commit 'Tester: A/B bort i aa, hjalplinje 501q (566b)' och push pa main. Rapport output/korningar/566b/rapport.md, sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
