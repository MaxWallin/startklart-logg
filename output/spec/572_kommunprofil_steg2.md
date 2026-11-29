# 572 — Kommunprofiler steg 2: Sollentuna 0163, Jarfalla 0123, Lidingo 0186 in i piloten (eldstad). Bara main, ingen deploy.

Bakgrund: Max 2026-11-20 12:45 Godkanns: steg 2 med andrade kommunlistor i befintliga tester och ny pilottext. Steg 1 = 571 (main c31fa72): profiler startklart/data/kommuner/<kod>.json + loader startklart/kommuner/profil.py. Kalla for de nya kommunerna: output/spec/kartlaggning_0163_2026-11-19.md, kartlaggning_0123_2026-11-19.md, kartlaggning_0186_2026-11-19.md (inloggat lage, Max BankID) och output/korningar/569/rapport.md (ANL, ANN, Implementationssteg punkt 2). Testfastigheter (Max): 0163 EREMITEN 20, 0123 VIKSJO 5:43, 0186 JARVEN 3. Bara eldstad; rivning tas inte med for de nya.

## AOC — kartlaggning
- git status, git log --oneline -3 (main c31fa72 eller senare fran 566c; redovisa).
- Las de tre kartlaggningarna i sin helhet. Redovisa per kommun: e-tjanstens URL, plattform, steg i ordning, bilagerubriker, byggnadstyper, kontrollplan.
- Prova att Lantmateridata gar att hamta for de tre testfastigheterna med samma kod som flodet (find_fastighet_by_beteckning / dl1-cache), bara GET. Gar det inte for en kommun: STOPP for den kommunen (Geotorget-scope ar Max sak), fortsatt med ovriga.

## AOD — profiler och data
- Ny profil startklart/data/kommuner/<kod>.json per kommun (pilot true) med eldstad-krav ur kartlaggningen i samma format som de fem (bilagor med kommunens rubriker och ordning, fasad_rokkanal_typer, kalla med URL och datum 2026-11-19, kundguide_noter). Inget pahittat: fakta som inte finns i kartlaggningen lamnas tomma och redovisas.
- NYA filer startklart/data/byggr/0163.json, 0123.json, 0186.json (BlockPage-struktur som 0160/0162, _meta.login_url, steg och bilagefalt ur kartlaggningen). Befintliga byggr-filer rors inte.
- config/__init__.py: KOMMUNNAMN for 0123 Jarfalla, 0163 Sollentuna (0186 finns). PILOTKOMMUNER_TEXT genereras ur profilernas namn (alfabetiskt, svensk stavning, 'och' fore sista).
- static/js/kommuner.js:297 PILOTKOMMUNER = samma koder som profilerna med pilot true.
- mejl/innehall.py steg_lista och sokanderoll_steg: grenar for de tre ur kartlaggningen (569: 0163/0123/0186 passar sokanderoll-varianten for 0115/0117/0162/0188; steg_lista egna steg).
- config/testfastigheter.csv: tre nya rader (godkand_av max, datum 2026-11-19).
- De fem gamla kommunernas utdata andras inte: kor scripts/kommunprofil_baslinje_571.py och jamfor de fem gamla kodernas poster med tests/fixtures/kommunprofil_baslinje_571.json (ska vara identiska utom PILOTKOMMUNER/PILOTKOMMUNER_TEXT och KOMMUNNAMN for de nya). Fixturen far uppdateras BARA for dessa nycklar och de tre nya koderna; redovisa diffen.

## AOE — tester
- Befintliga tester: andra BARA hardkodade kommunlistor/dictar/parametrize med dagens fem koder eller namn, och forvantad pilottext (lista i 569-rapporten ANN). Inga andra assertions. Redovisa varje fil och rad.
- Ny testfil tests/test_kommunprofil_572.py: a) de tre profilerna validerar; b) krav_for(kod, 'eldstad') har kommunens bilagerubriker i kartlaggningens ordning; c) etjanst_lank ger kartlaggningens URL; d) /api/generate/eldstad for respektive testfastighet ger 200 och zip med kommunens namn i namnrutan (lokal server MEJL_TRANSPORT=mock; hoppas over med tydlig orsak om Lantmateridata saknas enligt AOC); e) de fem gamla kommunernas poster identiska med baslinjen.
- Kor: test_kommunprofil_571, test_kommunprofil_572, test_kommunkrav, test_etjanst, test_zip_i_guide_och_mejl, test_mejl_facit, test_pilotkommuner_180, test_rivning_pilot_223, test_kommunnamn_241, test_etjanst_lank_x3, test_fasad_niva, test_pilotklart, test_kundguide_j2, test_observera_ordning, test_testfastigheter samt alla andrade testfiler. HELA SVITEN KORS INTE.

## AOF — bilder och avslut
- Generera eldstadspaket for en testfastighet per ny kommun (lokalt, mock), rendera planritning + fasad blad 1 (150 dpi) till output/korningar/572/bilder/ och kundguidens text till output/korningar/572/guide_<kod>.txt.
- Commit 'Kommunprofiler steg 2: Sollentuna, Jarfalla, Lidingo (572)' och push pa main. Rapport output/korningar/572/rapport.md, sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
