# Session 501 — Bygge: fasadritningen som tva A3-blad med namnruta (Max 2026-11-11 19:35 'Den ska vi ha'; 20:40 'Ja, avgör själv' om detaljerna). Pa main. Ingen deploy (deploy 502 efter granskning; Max 'Deploya allt grönt').

Underlag (las bada): output/kartlaggning_499/resultat.md (generator, fall, lasare, tester rad for rad) och Max godkanda forslag (artefakten 'Fasadritning – ny layout'), beskrivet i output/spec/499_kartlagg_fasadritning_tva_blad.md overst.

## Claudes beslut (Max mandat 20:40; loggade, kan andras)
1. Typsnitt: Inter (finns i repo). Inget nytt typsnitt.
2. Skala per blad: 1:50 om vyn ryms i sin yta pa A3 (blad 1: langsidan + mattkedjor inom 300 mm bredd; blad 2: gaveln inom 200 mm), annars 1:100 for just det bladet; rubrik, skalstock och namnrutans 'Skala' visar bladets skala. (Lahall 12,4 x 8,7 m -> 1:50 pa bada.)
3. Forhandsvisningen i steg 4: bada bladen staplade i EN PNG (blad 1 overst), samma png_base64-falt som i dag, inga JS-andringar.
4. Kundguiden namner inte sidantal (ingen andring). Zip-namnet 3_Fasadritning.pdf oforandrat, en PDF med 2 sidor.
5. Blad 1: liten 'Nyckelplan – vyriktning A' (byggnadskontur + pil A + nordpil, ingen skala). Blad 2: 'PLANSKISS' med 'Skala 1:200' och vypilar A och B, eldstaden markerad med ledare 'Eldstad / skorsten'.
6. cc-mattet ritas pa det blad dar det ritas i dag (gavelvyn for sadeltak; for valmat dar dagens kod ritar det) — inga nya regler.

## Layout (som artefakten; matt i mm pa A3 liggande 420 x 297)
- Ram 10 mm in fran arkkanten, linje 0,5 mm. Namnruta nere till hoger 180 x 48 mm, 10 mm fran ramens hoger/nederkant: vanster kolumn 45 mm 'StartKlart' + 'Ritad utifrån Lantmäteriets byggnadsdata och angivna mått.'; overst 'FASADRITNING' + 'Anmälan – installation av eldstad'; tre rader x tre celler: Fastighet | Kommun | Innehåll / Skala | Datum | Ritad av / Ritningsnummer (F-01, F-02) | Blad ('1 / 2', '2 / 2') | Status 'För anmälan'. Etiketter grå, varden halvfeta.
- Linjer: kontur 0,5 mm, mattlinjer/hjalplinjer 0,18 mm, mattandar som snedstreck 45 grader. Markskraffering under marklinjen.
- Blad 1: langsidan (A) med mattkedjor vanster (Takfot, Nock), hoger (Skorstenens topp; Under/Over nock enligt 496 med '(se not 1)'), bredd under; nivaangivelser +nock / +takfot / ±0,00 till hoger om fasaden; rubrik 'FASAD MOT <VÄDERSTRECK> (A)' + '<Långsida> · Skala 1:50'; skalstock 0–5 m nere till vanster; hogerkolumn ANMÄRKNINGAR: Skorsten (kravrad + cc-rad, ur samma funktioner som i dag), Not 1 (nar den finns), Allmänt ('Mått och höjder i meter. Höjder från färdig mark (±0,00).' + 'Byggnadens mått ur Lantmäteriets byggnadsdata; vägghöjd och taklutning angivna av sökanden.'); nyckelplan under.
- Blad 2: gaveln (B) med taklutningsbage + grad, cc-matt overst, '1,20'-mattet, under-nock-etikett vagratt vid mattet, topp, bredd; rubrik 'FASAD MOT <VÄDERSTRECK> (B)' + 'Gavel · Skala 1:50'; skalstock; planskiss till hoger; ANMÄRKNINGAR i tva kolumner ovanfor namnrutan.
- Ingen text far korsas av en linje (496b-regeln), ingen radbrytning mellan tal och enhet, all text inom ramen, ingen overlapp. Alla tal ur samma berakning som i dag; inga nya regelvarden i koden (test_regelgaranti_434 gron). Nya fasta texter med å/ä/ö som unicode-escapes.
- Fall (resultat.md ZG2): sadeltak (vyer pa langsida/gavel), pulpettak (flip lika pa bada blad), valmat, platt tak (ingen bage), invandig/befintlig/utanpaliggande (vyn dar skorstenen sitter), sma och stora byggnader (skalregeln), OBB-rotation.

Las om den har filen efter varje kontextsammanfattning. Rapportera under ZL, ZM, ZN, ZO, exakt de och inga andra.

## Regler
- Som output/spec/496_cc_klamp_not_under_nock.md ## Regler (las den). Hela sviten kors INTE (deployen gor det). Inga andringar i data/, data/regler, data/byggr, .claude/, montorsflodets falt, payload eller e-tjanstfalt.
- Tillatna testandringar (bara de asserts resultat.md ZG4 namner, till den nya layoutens forvantan; redovisa varje andrad rad fore/efter): tests/test_fasadritning_y4.py, tests/test_fasadritning_z5.py, tests/test_fasadritning_aa.py, tests/test_skala_ritningar_409.py, tests/test_fasadlayout_449.py, tests/test_rattning_411.py, tests/test_not_layout_496b.py, tests/test_cc_samma_ui_pdf_496.py, tests/test_steg4_rader_414.py. Ny fil: tests/test_fasadritning_tva_blad_501.py. Faller nagot annat befintligt test: STOPP for den delen och redovisa.

## ZL — baslinje
git switch main, git pull --ff-only, HEAD = origin/main (40 tecken). Kor de nio testfilerna ovan + test_regelgaranti_434 + test_skorsten_sida_484 + test_not_under_nock_496 och spara resultat (baslinje). Rendera dagens fasadritning for Lahall 12:9 SO-fallet (som 496) till output/korningar/501/fore.png.
Nyckelord: BASLINJE.

## ZM — generatorn
startklart/generators/fasadritning.py enligt Layout ovan (två figurer, PdfPages; namnruta; skalregel; nyckelplan; linjebredder), forhandsvisningen staplad i en PNG. Hall funktionerna for berakning, vyval, NVI-text och Not 1 orarda. Rendera Lahall-fallet (blad 1 + blad 2 + forhandsvisnings-PNG) och fem fall till: pulpettak, valmat, platt tak, utanpaliggande pa gavel, stor byggnad 20 x 9 m (skalregeln) — PNG 120 dpi i output/korningar/501/, oppna och beskriv varje bild.
Nyckelord: namnruta.

## ZN — tester
Uppdatera de tillatna testfilerna (bara forvantan pa layouten, per blad). Ny tests/test_fasadritning_tva_blad_501.py enligt resultat.md 'Nya tester' (2 sidor A3; rubriker; namnrutans falt och storlek 180 x 48 mm inom ramen pa bada blad; skala via get_drawings: langsida 248,0 mm och gavel 174,0 mm for Lahall ± 0,3; linjebredder 0,5/0,18 mm; inga textspans korsade av linjer pa nagot blad; ingen radbrytning tal/enhet; skalregeln for 20 m-byggnaden ger 1:100 pa blad 1). Kor: de tio filerna + test_regelgaranti_434 + test_skorsten_sida_484 + test_not_under_nock_496 + test_frontend_kontrakt + test_samtidighet_476 + test_docs_storlek + ovriga testfiler som grep traffar pa rita_fasadritning/fasad_forhandsvisning/3_Fasadritning (kundflodesfiler med KUNDFLODE=1). 0 failed, inga nya skipped.
Nyckelord: get_drawings.

## ZO — avslut
STATUS.md '## Session 501 (2026-11-11) — Fasadritningen som två A3-blad' overst, 'Senast uppdaterad: 2026-11-11 (session 501)', under 20000 byte; test_docs_storlek. Commit(s) + push main. spegla_docs.py. Servern stoppad. granska.py --session 501 --bas <HEAD fran ZL, 40 tecken> sist; rapporten aven till output/korningar/501/rapport.md. Skriv ordet granska.
Nyckelord: granska.
