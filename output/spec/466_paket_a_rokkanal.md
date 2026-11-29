# Session 466 — Paket A ur kartlaggning 464: enklare eldstadsflode i kundflodet (KUNDFLODE=1), lika for 'Ny invändig rökkanal' och 'Befintlig skorsten' (och utanpaliggande dar faltet ar gemensamt). Dagtid pa main. Ingen deploy.

Beslut av Max 2026-11-09 12:0x: B-464-A Godkanns, 'se till att det stämmer överens med befintlig rökkanal'. Underlag: output/spec/464_kartlaggning_resultat.md (fälttabell + forslag 1, 3, 4, 7, 8, 10). Montorsflodet (KUNDFLODE=0) oforandrat (fast regel). Inga kundhandlingar, kommunfalt eller regler andras.

Las om den har filen efter varje kontextsammanfattning. Rapportera under UE, UF, UG, exakt de och inga andra.

## Regler
- Som output/spec/459_kontrollplan_firma_bock_rivningstext.md ## Regler. Kor test_frontend_kontrakt.py (eldstad.js/routes andras). Nya texter med å/ä/ö som unicode-escapes + test for stavningen.
- Payload till /api/generate/eldstad och e-tjanstfalten (data/byggr, etjanst_falt) far inte andras: varden som doljs ska fortfarande skickas (fran registret eller som i dag), inget falt som kommunen kraver forsvinner. Visa diff av payload fore/efter for invandig och befintlig (samma indata) — ska vara lika utom ordningsfoljd.
- Testandringar bara i filerna pa promptens rad och bara dar en andring nedan kraver det (redovisa fil:rad gammal -> ny med beslutet). Hittar grep i UE fler testfiler som laser ett andrat beteende: gor INTE den delen, redovisa (AVVIKELSE), fortsatt med resten.

## UE — baslinje
git switch main, git pull --ff-only, HEAD = origin/main (alla 40 tecken, efter 465). Las 464-resultatfilen. Grep i tests/ efter eld-barande-konstruktion, eld-barande-wrap, eld-typ-wrap, 'eld-typ', eld-foton, eld-matt-ruta, eld-sk-ytter-diam, eld-sk-max-temp, eld-sk-material, eld-sk-ce, 'Tillverkare' och listan jamfors med promptens Tillatna-rad. Kor flodet lokalt (KUNDFLODE=1, Taby LAHÄLL 12:9) for invandig OCH befintlig och lista synliga falt per steg (fore). Skriv BASLINJE.
Nyckelord: BASLINJE.

## UF — andringar (KUNDFLODE=1, alla rokkanalstyper dar faltet finns)
1. Skorsten 'Min modell finns inte': bara Varumärke, Modell och Innerdiameter (mm) synliga; ytterdiameter, max rokgastemperatur, material och CE-markt doljs (skickas som i dag om de har varden; validering i rules/produktdata.py far inte krava dolda falt — CE-kontrollen utgar fran standardvardet).
2. 'Konstruktion eldstad placeras på' (+ fritext vid Annat) flyttas fran steg 2 till placeringssteget (steg 3), efter vaningsval och klick i ritningen, for invandig, befintlig och utanpaliggande. Obligatoriskt som i dag; Nasta i steg 3 kraver det.
3. 'Typ av eldstad' doljs alltid i kundflodet (registret satter typ; vid manuellt lage satts typ fran manuella valet eller lamnas som i dag i payload).
4. Fotofaltet (eld-foton) doljs i kundflodet (bifogas aldrig).
5. Faktarutan efter vald modell blir en kompakt rad 'Ur registret: <effekt> kW · verkningsgrad <x> % · rökrör <d> mm (tillverkarens uppgift) · <EN-standard>' — samma varden och samma kalltext som i dag, bara layout. Saknas ett varde: utelamna det ledet.
6. 'Tillverkare' blir 'Varumärke' i eldstadens och skorstenens manuella lage (bara etiketter i UI).
Stegordningen i kundflodet ska vara identisk for invandig och befintlig (samma steg, samma sektioner i samma ordning; befintlig har sina egna hojdfalt).
Nyckelord: befintlig.

## UG — tester, bilder, avslut
Nytt tests/test_paket_a_466.py (Playwright, mockat unpkg/OSM, riktiga Nasta-knappar): for invandig och befintlig — falten i 1, 3, 4 syns inte; konstruktion finns i steg 3 och kravs; faktarutan en rad med 'Ur registret'; ingen 'Tillverkare' i synlig text; payload till /api/generate/eldstad innehaller samma nycklar som fore. Kor nya + Tillatna-filerna + test_frontend_kontrakt + test_frontend_eldstad_behavior + test_steg4_rader_414 + test_hojdreglage_449 + test_befintlig_skorsten_424 + test_fasad_forhandsvisning_463 + test_etjanst + test_kundguide_154 + test_docs_storlek med lokal server: 0 failed, inga nya skipped.
Bilder via riktiga flodet -> output/e2e_466/: steg2 och steg3 for invandig och befintlig pa dator 1440 och iPhone (8 bilder, aktivt steg i stegmataren kontrolleras). Oppna med Read och beskriv falten per steg ordagrant.
Commit med STATUS.md i SAMMA commit ('## Session 466 (2026-11-09) — Enklare eldstadsflode (paket A)' overst, 'Senast uppdaterad: 2026-11-09 (session 466)', under 20000 byte). Push main. spegla_docs.py. Servern stoppad. granska.py --session 466 --bas <HEAD fran UE, alla 40 tecken> sist; rapporten aven till output/korningar/466/rapport.md. Skriv ordet granska.
Nyckelord: granska.
