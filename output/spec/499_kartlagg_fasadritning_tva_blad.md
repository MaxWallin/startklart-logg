# Session 499 — Kartlaggning (ingen produktionskodandring): ny layout for fasadritningen — tva A3-blad med namnruta. Fore bygget (500). Ingen deploy.

Max 2026-11-11 19:35: 'Jättebra! Den ska vi ha' om Claudes forslag i artefakten 'Fasadritning – ny layout' (claude.ai, canvas med tva artboards). Forslaget (Lahall 12:9 som exempel):
- Blad 1 (F-01): langsidan ensam i 1:50 (i dag 1:100), mattkedjor med snedstreck, nivaangivelser (+4,92 nock / +2,70 takfot / ±0,00 mark), markskraffering, skalstock 0–5 m, rubrik 'FASAD MOT ÖSTER (A)' + 'Långsida · Skala 1:50'; till hoger block ANMÄRKNINGAR (Skorsten: kravraden, cc-raden; Not 1; Allmänt: matt i meter, hojder fran fardig mark, kalla Lantmateriet + sokandens matt) och liten nyckelplan med vypil A och nordpil.
- Blad 2 (F-02): gaveln i 1:50 med taklutningsbage (27°), cc-matt overst, '1,20' (over taktackning), 'Under nock 0,54 (se not 1)' som vagrat text vid mattet, skorstenens topp; planskiss 1:200 med nordpil, vypilar A/B, eldstaden markerad med ledare 'Eldstad / skorsten', skalstock 0–10 m; ANMÄRKNINGAR i tva kolumner.
- Namnruta nere till hoger pa bada bladen (180 x 48 mm): StartKlart + 'Ritad utifrån Lantmäteriets byggnadsdata och angivna mått.' | FASADRITNING + 'Anmälan – installation av eldstad' | Fastighet | Kommun | Innehåll | Skala | Datum | Ritad av | Ritningsnummer | Blad | Status 'För anmälan'. Ram 10 mm runt bladet.
- Typsnitt smal sans (IBM Plex Sans Condensed eller den som redan finns i generatorn — kartlagg), linjebredder: kontur 0,5 mm, matt 0,18 mm.
Alla tal och texter kommer ur samma berakning/regelkalla som i dag (496/496b/497b). Ingen ny regeltext.

Las om den har filen efter varje kontextsammanfattning. Rapportera under ZG, ZH, exakt de och inga andra.

## Regler
- Som output/spec/495_kartlagg_cc_avstand_ui_pdf.md ## Regler (las den): INGEN andring i startklart/, static/, tests/. Hjalpskript och bilder under output/kartlaggning_499/. Lokal server bara om det behovs (KUNDFLODE=1). Inget mot produktionen.

## ZG — kartlaggning
git switch main, git pull --ff-only, HEAD = origin/main (40 tecken). Svara med fil:rad:
1. Generatorn: startklart/generators/fasadritning.py (+ fasad_geometri, rules/nvi3000) — sidformat, skala, val av vyer (valj_vyer/narmaste_vaggar), textblocket, planskissen, ramen/namnrutan i dag; vilka fonter som finns inbaddade (startklart/fonts eller motsv.).
2. Alla fall som layouten maste klara: takformer (sadeltak, pulpettak, valmat, platt), skorsten pa langsida vs gavel, invandig/befintlig/utanpaliggande, fall 1/2/3, sma och stora hus (passar langsidan i 1:50 pa A3 for en byggnad >18 m? annars 1:100 — regel), byggnad med OBB-rotation. Tabell fall | i dag | i nya layouten | risk.
3. Allt som laser fasadritningen: fasad_forhandsvisning (bilden i steg 4 — en eller tva sidor? forslag), zip-medlemmen 3_Fasadritning.pdf (en fil med 2 sidor), kundguiden/resultatsidan/mejlet (sidantal, filnamn), test som raknar sidor, rivningsflodet om det anvander samma generator.
4. Befintliga tester som laser layouten (grep i tests/ efter fasadritning, rita_fasadritning, Fasad mot, Skala 1:100, textblock-koordinater, get_drawings, sidantal): lista exakta filnamn och vilka asserts som andras med ny layout (forvantan) — underlag for raden 'Tillatna testandringar' i 500.
5. Namnrutans falt: varifran kommer kommun, fastighet, datum, ritningsnummer (nytt), status — finns de i dict:en till generatorn?
Nyckelord: BASLINJE.

## ZH — forslag, avslut
output/kartlaggning_499/resultat.md: byggplan for 500 i ordning (vad, fil, storlek), beslut som kravs av Max (t.ex. 1:50 eller 1:100-regel for stora hus, forhandsvisningens form, sidantal i kundguiden), exakt lista 'Tillatna testandringar' med skal per fil, nya tester (layout utan textoverlapp/linje genom text pa bada bladen, namnrutans falt, skala matt i PDF med get_drawings mot 1:50), uppskattad tid. STATUS.md '## Session 499 (2026-11-11) — Kartlaggning fasadritning tva blad' overst, 'Senast uppdaterad: 2026-11-11 (session 499)', under 20000 byte; test_docs_storlek. Commit + push main. spegla_docs.py. granska.py --session 499 --bas <HEAD fran ZG, 40 tecken> sist; rapporten aven till output/korningar/499/rapport.md. Skriv ordet granska.
Nyckelord: granska.
