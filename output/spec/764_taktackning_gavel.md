# 755 - Taktackningsmaterial: formfalt + etikett pa gavelfasaden (fasadritning blad 2) + regelpost kommunkrav_0114_eldstad. Pa main, INGEN deploy.

Skrivet 2026-12-02 av Claude ur 750 (output/korningar/750/rapport.md + forslag.md, del a). Max 2026-12-02: "Utveckla Upplands Vasby och gavel". 0114 forblir ej valbar (753); sektionsritning for eldstad ar del b (senare). Rapportera under BNJ, BNK, BNL, exakt de.

## Kalla (Upplands Vasby, eldstadssidan, hamtad 2026-12-02)
URL: https://www.upplandsvasby.se/bygga-bo-och-miljo/bygga-nytt-andra-eller-riva/kaminer-och-eldstader
Ordagrant (under "Din anmälan ska innehålla"): "en ritning med gavelfasad som visar skorstenens höjd över taknock och taktäckningsmaterial."
Ingen annan text far anvandas som citat. citat_kontext: 'Del av punkt 2 i listan "Din anmälan ska innehålla", efter "...placera eldstaden samt".'

## Tillatna filandringar
- data/regler/kommunkrav_0114_eldstad.json (ny): status facit, kalla {url, citat ordagrant enligt ovan, hamtad 2026-12-02, kontrollerad_av 'Claude (webbsidan), regelgranskning output/granskning_regel/755.md'}, krav: gavelfasad med skorstenens hojd over taknock och taktackningsmaterial. Folj formatet i data/regler/skorstenshojd_nvi3000.json. Passerar sparrarna i data/regler/_sparrar (kor dem).
- static/js/eldstad.js + static/index.html: nytt FRIVILLIGT falt "Taktäckningsmaterial" som foljdfraga i eld-takform-grid (static/js/eldstad.js ca rad 507). Val: Betongpannor | Tegelpannor | Plåt | Papp | Shingel | Fibercement (eternit) | Annat. Annat ger fritextfalt (max 40 tecken); vid Annat skrivs fritexten ut, aldrig ordet 'Annat'. Ingen forvaljning. Cacheversion ?v= till 20261203a (test_cacheversion_519).
- startklart/routes/eldstad.py (och den modell/validering faltet passerar): taktackningsmaterial valfritt; valen kontrolleras mot vitlistan (exakt strangarna ovan); fritext trimmas, max 40 tecken, bara bokstaver (aao inkl.), siffror, mellanslag, bindestreck; annat -> 422 med svensk text. Saknas -> inget fel.
- startklart/generators/fasadritning.py: nar varde finns, skriv "Taktäckning: <värde>" i gavelvyn (_rita_vy_gavel, blad 2) som etikett vid taket, och i ANMARKNINGAR under Skorsten en rad "Taktäckning: <värde> (angivet av sökanden)." pa bada blad. Saknas varde: ingenting nytt ritas (ritningen identisk med i dag, pixel/byte-jamforelse i test). Krockar inte med matt/etiketter (kontrollera med befintlig overlap-kontroll om sadan finns).
- Tester (nya + foljdandringar, testmandat 2026-11-27). Inga andringar i kundguide, mejltexter, profiler, pilotlista, NVI-regler eller ovriga ritningar.

## BNJ - regelpost + falt
Skapa regelposten, faltet och valideringen. Visa: falt syns efter takform-valet, Annat visar fritext, API tar emot/avvisar enligt ovan (4 fall: tomt, Plåt, Annat 'Lertegel 1800-tal', ogiltigt '<script>'). Nyckelord: taktackning

## BNK - ritning
Kor 750:s mock (output/korningar/750/mock_paket.py som mall, egen kopia under output/korningar/764/) med taktackningsmaterial 'Betongpannor' och utan. Spara output/korningar/764/fasad_med.png (blad 2 = gavel) och fasad_utan.png + PDF:er. Redovisa att etiketten syns pa blad 2, inte overlappar, och att 'utan' ar oforandrad mot fac9d6c-beteendet. Nyckelord: gavel

## BNL - tester, commit
Riktat nya tester + tests/*fasad*, *eldstad*, *regel*. Sedan sviten EN gang: bash scripts/svit.sh 764. Kanda instabila (ag2, iphone_oinzoomat, planritning_rum_ui_316, fasad_forhandsvisning_463, pyproj 0162) far koras om en gang med SVIT_FILER. Bara gront: commit 'Ko 764: taktackningsmaterial pa gavelfasad + regelpost kommunkrav_0114_eldstad' och git push origin main. Ingen deploy. Nyckelord: SAMLAT
