# 571 — Kommunprofiler steg 1: profilformat + loader, de fem pilotkommunerna flyttas UTAN beteendeandring. Bara main, ingen deploy.

Bakgrund: Max godkande 2026-11-20 08:20 forslaget output/spec/forslag_kommunprofil.md (en profil per kommun styr flodet). Kodkartlaggning: output/korningar/569/rapport.md (ANL-ANN, 'Implementationssteg' punkt 1). Detta ar BARA steg 1: inga nya kommuner, PILOTKOMMUNER oforandrad (0115, 0117, 0160, 0162, 0188), alla texter, zip och guider exakt som i dag.

## ANV — kartlaggning och baslinje FORE andring
- git status, git log --oneline -3 (main ska vara b1035c7 eller senare fran 566b; redovisa).
- Las 569-rapporten ANL och ANN. Bekrafta fil:rad for: config/__init__.py PILOTKOMMUNER/PILOTKOMMUNER_TEXT/KOMMUNNAMN, rules/kommunkrav.py _KRAV['eldstad'] for de fem, mejl/innehall.py steg_lista/sokanderoll_steg, mejl/upload.py etjanst_lank.
- Skriv skriptet scripts/kommunprofil_baslinje_571.py som for VARJE kod i KOMMUNNAMN dumpar till JSON (sorterade nycklar): krav_for(kod, 'eldstad'), krav_for(kod, 'rivning'), steg_lista(kod), sokanderoll_steg(kod), etjanst_lank(kod), KOMMUNNAMN[kod], kod in PILOTKOMMUNER, samt PILOTKOMMUNER och PILOTKOMMUNER_TEXT. Kor det och spara till tests/fixtures/kommunprofil_baslinje_571.json. Redovisa sha256 och storlek.

## ANW — profilformat och loader
- Ny katalog startklart/data/kommuner/ med en fil per pilotkommun <kod>.json: kod, namn, pilot (true), eldstad (exakt innehallet i dagens _KRAV['eldstad'][kod]), byggr ('<kod>.json' = hanvisning till befintlig startklart/data/byggr/<kod>.json, som INTE flyttas eller andras), _meta (kalla: 'flyttad fran kommunkrav.py 571', datum).
- Ny modul startklart/kommuner/profil.py: las_profil(kod) och alla_profiler() med cache, validering (obligatoriska nycklar, kod 4 siffror = filnamn), tydligt fel vid trasig fil.
- kommunkrav.py: _KRAV['eldstad'] for de fem byggs ur profilerna (rivning/komplementbyggnad oforandrade). Fallback _BILAGOR_DEFAULT_ELDSTAD oforandrad for kommuner utan profil.
- config/__init__.py: PILOTKOMMUNER = koder med pilot true i profilerna (samma ordning som i dag). PILOTKOMMUNER_TEXT genereras ur profilernas namn men ska bli EXAKT samma strang som i dag (jamfor med baslinjen). KOMMUNNAMN for de fem ur profilerna, ovriga koder oforandrade.
- static/js/kommuner.js:297 rors INTE i detta steg (redovisa att den maste synkas i steg 2).
- mejl/innehall.py if-kedjorna rors INTE i detta steg (flyttas i senare steg; redovisa).
- data/byggr, data/regler, docs/regler, hooken och .claude/ rors inte.

## ANX — sparrtest
- Ny testfil tests/test_kommunprofil_571.py: a) kor samma dump som baslinjeskriptet och jamfor med tests/fixtures/kommunprofil_baslinje_571.json — maste vara identisk; b) varje profil validerar; c) en trasig profil (tmp_path) ger tydligt fel; d) PILOTKOMMUNER och PILOTKOMMUNER_TEXT ordagrant som i dag.
- Kor baslinjeskriptet igen EFTER andringen och visa diff mot fixturen (ska vara tom).

## ANY — tester och avslut
- Kor: test_kommunprofil_571, test_kommunkrav, test_etjanst, test_zip_i_guide_och_mejl, test_mejl_facit, test_pilotkommuner_180, test_rivning_pilot_223, test_kommunnamn_241, test_etjanst_lank_x3, test_fasad_niva, test_pilotklart, test_kundguide_j2, test_observera_ordning. HELA SVITEN KORS INTE.
- Faller ett befintligt test: rattat i koden (inte testet) tills baslinjen ar identisk; gar det inte: redovisa och STOPP.
- Commit 'Kommunprofiler steg 1: profilformat + loader, pilotkommunerna flyttade utan beteendeandring (571)' och push pa main. Rapport output/korningar/571/rapport.md, sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
