Harmonisera skip-skalen: installera `piexif`/`PIL` och `node` pa ko-servern eller konvertera skippen till `@pytest.mark.skipif` med motivering, sa att diffen mellan Mac och ko-server blir 0 (eller noll forutom darwin-specifika). Mindre brus i framtida jamforelser.
Installera `qrcode` inte pa servern? Alternativt lagga till en forsvarare i testet pa servern sa det skippas aven dar. Liten sak, men gor skip-raderna symmetriska.
Tester fran `test_ordning_steg3_284.py` foll denna gang utan AVVIKELSE - lampligt att overvaka utan egen atgard forran de rammer igen.
