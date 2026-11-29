# 595 — Kommunprofil Ostersund 2380 in i piloten (eldstad). Bara main, ingen deploy.

Bakgrund: Max 2026-11-22: gor Ostersund och Lulea fore produktbladen. Tidigare beslut (Max 2026-11-19/20): skorstenshojd foljer NVI 3000 aven i 2380; montoren far varning med kommunens ordval (Godkanns 2026-11-20 08:20); kommunprofil-formatet (571/572). Kalla: output/spec/kartlaggning_2380_2026-11-19.md (inloggat lage, Max BankID), output/korningar/569/rapport.md (2380-rader, implementationssteg 3). Mall: output/spec/572_kommunprofil_steg2.md och 0163/0186 (samma BlockPage-plattform). Testfastighet (Max): MASEN 6, Ostersund. Bara eldstad. Startar efter deploy 593.

## ARH — kartlaggning
- git status, git pull --ff-only, git log --oneline -3. Las kartlaggning_2380 i sin helhet och 0163.json/0186.json + profil.py.
- Prova att Lantmateridata gar att hamta for MASEN 6 med samma kod som flodet (bara GET; mot Neon bara SELECT). Gar det inte: STOPP for d) i ARJ och redovisa exakt vad som saknas (Geotorget-scope/lokal cache ar Max sak), fortsatt med ovrigt.

## ARI — profil och data
- startklart/data/kommuner/2380.json (pilot true) ur kartlaggningen: bilagor i kommunens ordning och med kommunens rubriker: PLANRITNING -> planritning; FASADRITNING -> fasad; FOTO/MONTAGE -> inget eget dokument (befintlig skorsten: kunden bifogar foto; kundguide_not); KARTA SOM REDOVISAR SOKT BYGGNAD/OMRADE -> situationsplan; PRODUKTBESKRIVNING -> dop_eldstad (+ dop_skorsten om finns) med etiketten 'Produktbeskrivning'; Ovriga filtyper/Ovriga upplysningar -> valfria tomma. Ingen kontrollplan-uppladdning (kommunen har kryssrutan om sotarprotokoll): kundguide_not 'Kryssa i att du skickar in ett godkant sotarprotokoll innan eldstaden tas i bruk.' 'Du maste antingen bifoga en bilaga eller skriva en kommentar' som kundguide_not. Byggnadstyper enligt kartlaggningen (Fritidshus finns). kalla med URL och datum 2026-11-19. Inget pahittat: saknade fakta tomma och redovisade.
- Skorstensvarning: nytt valfritt profilfalt skorsten_kommuntext = 'minst 1 meter over taktackning samt lagst upp till nock' (svensk stavning). Nar profilen har faltet OCH skorstenens topp (skorsten_hojd()) ligger under nock: visa under fasadvarningen i webben och i kundguiden: 'Östersunds kommun skriver att skorstenen ska vara "minst 1 meter över taktäckning samt lägst upp till nock". Ritningen följer branschstandarden NVI 3000 och här når skorstenen inte upp till nock. Kommunen kan begära komplettering.' NVI-berakningen andras inte. Kommuner utan faltet: ingen andring.
- NY startklart/data/byggr/2380.json (BlockPage-struktur som 0186, _meta.login_url, steg och bilagefalt ur kartlaggningen). Befintliga byggr-filer rors inte.
- config/__init__.py KOMMUNNAMN 2380 'Östersund'; PILOTKOMMUNER/PILOTKOMMUNER_TEXT och static/js/kommuner.js PILOTKOMMUNER ur profilerna (9 kommuner). mejl/innehall.py steg_lista + sokanderoll_steg-gren for 2380 ur kartlaggningen (kartklick + adresskryssning; sokande som 0115/0117/0162/0188-varianten, Mina ombud-fragan). config/testfastigheter.csv: MASEN 6 (godkand_av max, 2026-11-19).
- De atta gamla kommunernas utdata andras inte: kor baslinjeskriptet (571) och jamfor; fixturen far uppdateras BARA for pilotlista/pilottext/KOMMUNNAMN och 2380. Hoj ?v= (20261122c) om static andras.

## ARJ — tester
- Befintliga tester: andra BARA hardkodade kommunlistor/pilottext med dagens atta koder (redovisa fil och rad).
- Ny tests/test_kommunprofil_2380_595.py: a) profilen validerar; b) krav_for('2380','eldstad') har rubrikerna i kommunens ordning; c) etjanst_lank = kartlaggningens URL; d) /api/generate/eldstad MASEN 6 ger 200, namnrutan 'Östersunds kommun' (lokal server, MEJL_TRANSPORT=mock; skip med orsak om ARH STOPP); e) skorstensvarningen visas for 2380 nar topp < nock och inte for 0160; f) gamla kommuner = baslinjen; g) Playwright 375x812: varningen syns, scrollWidth <= 375, skarmbild output/korningar/595/varning_375.png.
- Kor de testfiler som 572 AOE listar + test_kommunprofil_572 + alla andrade + den nya. Kundflodesfiler mot KUNDFLODE=1-server som i 585. Starta egen server bara om ingen lyssnar och stang den du startade. HELA SVITEN KORS INTE.

## ARK — bilder och avslut
- Generera paket for MASEN 6 lokalt (mock), rendera situationsplan, planritning och fasad blad 1 (150 dpi) till output/korningar/595/bilder/ och kundguiden till guide_2380.txt.
- Commit 'Kommunprofil Ostersund 2380 (595)' + push main. granska.py --session 595 --bas <HEAD fore>. Rapport output/korningar/595/rapport.md, Forslag sist, sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
