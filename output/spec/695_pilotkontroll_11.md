# Session 695 - Pilotkontrollen 11/11: detaljkrav for 0123, 0163, 0186, 2321, 2380, 2580 i scripts/pilotklart.py MATRIS. Lokal commit pa main, INGEN push.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BGX, BGY, exakt de och inga andra.

## Bakgrund
694: pilotkontrollen 5/11 PASS; de 6 ger 'Okand kommun_kod i MATRIS'. Plan fas A2 (output/spec/plan_kartlaggning_inloggad.md). Lokal main 28aafad ligger 1 fore origin (GitHub-token fornyas av Max) - committa lokalt, pusha INTE.

## BGX - MATRIS
1. Las MATRIS-strukturen for de 5 befintliga (scripts/pilotklart.py) och vilka kontroller som anvander den.
2. Lagg till de 6 med samma nycklar. Kalla for vardena: kartlaggningsfilerna output/spec/kartlaggning_<kod>_*.md (bilagerubriker, obligatoriska bilagor, fasad-krav) - INTE profilen (annars kontrollerar profilen sig sjalv). Saknas uppgiften i kartlaggningen: ta profilens varde och markera med kommentar-fri nyckel 'kalla': 'profil' i den kommunens post om strukturen tillater extra nycklar, annars redovisa i rapporten.
3. Kor pilotkontrollen lokalt (TestClient + mock, som 694). Mal 11/11 PASS. FAIL dar kartlaggning och profil skiljer sig: andra INTE profilen eller MATRIS for att fa gront - redovisa skillnaden som AVVIKELSE (det ar underlag till kvallens kartlaggning).
Nyckelord: MATRIS.

## BGY - tester och commit
1. tests/test_pilotklart.py: forvantningen 'set(MATRIS.keys()) == {5 koder}' andras till de 11 (inom gransen, diff i rapporten). Inga andra forvantningar andras.
2. Kor riktat: tests/test_pilotklart.py tests/test_pilotkontroll_657.py. Grona: lokal commit 'Ko 695: pilotkontrollen MATRIS for alla 11'. Ingen push. Ingen svit (bara testverktyg + dess test andras; produkten rors inte).
Nyckelord: SAMLAT.
