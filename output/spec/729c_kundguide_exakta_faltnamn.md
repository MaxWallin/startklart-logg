# Session 729c - Kundguiden: e-tjanstens faltnamn och svar exakt (ratta 729b:s kompakta rendering). Kod pa main, ingen deploy. Max 2026-12-01 Godkanns (alternativ A).

Las om den har filen efter varje kontextsammanfattning. Rapportera under BKP, BKQ, BKR, exakt de och inga andra.

## Bakgrund
729b (1c779ba) fick kundguiden pa en sida for alla 10 genom en kompakt andra rendering (_kompakt_d i startklart/generators/kundguide.py). Den kortar e-tjanstens faltnamn och svar, t.ex. 'Vikt pa eldstaden *' -> 'Vikt *', 'Vem eller vilket foretag som utfor installationen *' -> 'Foretag som utfor installationen *', 'Se prestandadeklarationen (bifogad)' -> 'Se DoP (bifogad)', 'Beskriv atgard i fritext *' -> 'Beskriv i fritext *', och flyttar byggstartsraden ('Ange nar ni onskar borja bygga sokt atgard *') ur tabellen. Kunden letar efter faltnamnen i e-tjansten; de ska sta EXAKT som i kommunprofilen/kartlaggningen (output/spec/kartlaggning_<kod>_2026-11-30.md). Max beslut: en sida om det gar, annars far 0186 och 2380 tva sidor.

## BKP - kartlaggning
Lista for alla 10 pilotkommuner (indata och mock exakt som output/korningar/729b/kor_lokalt.py) vilka rader i 'Fyll i sa har i e-tjansten'-tabellen som skiljer mellan normal rendering och 729b:s kompakta rendering (etikett och varde), samt vilka ovriga delar kompaktpasset andrar. Redovisa i output/korningar/729c/diff_kompakt.md.
Nyckelord: faltnamn.

## BKQ - rattning och test
Tillatna filer: startklart/generators/kundguide.py, startklart/generators/kundguide_layout.py (bara layout: radavstand, marginaler, teckenstorlek inte under dagens minsta, tidslinjens hojd), tests/test_kundguide_en_sida_729.py, ny tests/test_kundguide_faltnamn_729c.py.
1. Tabellens etiketter (faltnamnen) och varden ska i kompaktpasset vara IDENTISKA med normal rendering: ta bort etikett- och vardekortningarna (_ETIKETT_KORT_MAP, _VARDE_KORT_MAP och liknande for tabellen), inklusive 'DoP'. Byggstartsraden ligger kvar i tabellen. Sotarprotokoll-kryssets text oforandrad.
2. Kompaktpasset far bara korta: steg-texter (samma innehall), noter (sammanslagning utan att information forsvinner), efter-startbeskedet-punkter, tidslinjen (far tas bort i kompaktpasset), 'Se bifogade handlingar.' i fritextforslaget, samt layout (tillatna layoutandringar ovan).
3. Mal: en sida for alla 10. Ryms 0186 eller 2380 inte med exakta faltnamn: de far 2 sidor (Max beslut); ovriga 8 maste ha 1 sida.
4. Ny test tests/test_kundguide_faltnamn_729c.py, parametriserad over alla 10 med 729b:s indata: varje etikett och varde i normal renderings tabell finns ordagrant i den slutliga kundguidens text; 'DoP' forekommer inte; 'prestandadeklarationen' finns; 'Ange nar ni onskar borja bygga sokt atgard' finns dar profilen har byggstart. tests/test_kundguide_en_sida_729.py: krav sidor == 1 for de 8, sidor <= 2 for 0186 och 2380 (bara om de inte ryms; redovisa diff - testmandatet: andring som foljer av Max beslut).
5. Kor: de tva testfilerna, tests/test_kundguide_z3.py, tests/test_kundguide_etjanst_717.py, tests/test_produktblad_720.py, tests/test_kundguide.py, sedan HELA sviten EN gang: bash scripts/svit.sh 729c. Vanta i forgrunden med en sleep-slinga (bash scripts/k.sh bash -c 'until grep -q "^SVIT RESULTAT" /tmp/svit_729c.log; do sleep 20; done; grep -E "RESULTAT|STOPP" /tmp/svit_729c.log | tail -8') med timeout 1800000 ms, inte TaskOutput, inte .fasA-filen. Kanda instabila (362, 475, 282, 425, 439, test_admin Neon) far koras om seriellt en gang per fil; ar omkorningen bara 'skipped' = AVVIKELSE.
Redovisa sidantal per kommun fore/efter och git diff --stat.
Nyckelord: passed.

## BKR - commit
En commit pa main: 'Ko 729c: kundguiden med e-tjanstens exakta faltnamn (kompaktpasset kortar bara steg/noter/tidslinje)'. git push origin main. Ingen deploy.
Nyckelord: SAMLAT.
