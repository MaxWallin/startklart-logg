# Session 170 — Takformsbilderna i mobilen ryms i sin ruta

Rättning av fel som Max sett 2026-10-17: bilderna på hustyperna (takformskorten Sadeltak/Pulpettak/Valmat tak/Platt tak) ser dåligt ut i mobilen, de är för stora för sin ruta. Claudes beslut inom godkänd riktning (fasadsteget, Max 2026-10-13 och 2026-10-16). Körs på main. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under DG, DH, DI, DJ, exakt de och inga andra.

## Orsak (Claudes analys, prövas i DG)
static/css/main.css: '.fasad-col-left .takform-card img { width: 100px; height: 60px; }' och '.fasad-col-left .takform-grid { grid-template-columns: repeat(4, minmax(0, 1fr)) }' gäller även i mobil. Regeln '@media (max-width: 520px) { .takform-grid { grid-template-columns: repeat(2, 1fr); } }' vinner inte eftersom .fasad-col-left-regeln är mer specifik. Vid 375 px bred skärm blir varje kort ca 70 px brett men bilden är 100 px.

## DG — baslinje och mätning före
Hela sviten med bash scripts/k.sh. Förväntat 2211 passed 1 skipped. Skriv BASLINJE.
Starta servern i standardmiljö med KUNDFLODE=1. Playwright (chromium, headless), viewport 375x812 och 390x844: gå till fasadsteget (steg 4) för Täby LAHÄLL 12:9 som scripts/e2e_167.py gör. Mät för varje takform-kort: kortets och bildens bounding_box. Skriv till output/e2e_170/fore.txt rader 'vp kort bild_b kort_b overflow' (overflow = ja om bildens högra kant > kortets högra kant - kortets kantlinje eller bilden är bredare än kortets innerbredd). Skärmbild output/e2e_170/fore_375.png. Mät också steg 2:s fastighetstypskort (.bygg-grid) på samma sätt, rad med prefix 'steg2'.

## DH — rättning
Bara static/css/main.css (och index.html bara om det behövs för att bilden ska skalas):
- Bilden i takform-kortet får aldrig vara bredare än kortets innehållsyta: width: 100%; max-width: 100px (fasadsteget) respektive 72px (övrigt); height: auto; aspect-ratio som i dag (100/60 respektive 72/48); object-fit: contain.
- Under 520 px: takformsgriden i fasadsteget får 2 kolumner (2 x 2), med samma specificitet som .fasad-col-left-regeln så att den vinner. Kortens min-height får minska så att 2 x 2 inte blir onödigt högt.
- Desktop (1280 bred) oförändrat: 4 kolumner, bild 100x60.
- Visar DG att steg 2:s kort också svämmar över: rätta på samma sätt; annars rör inte .bygg-grid.
- kundguide_layout.py, eldstad.js och montörsflödet ändras inte.
Nytt test i ny fil tests/test_takform_mobil.py (Playwright, samma mönster som befintliga frontend-tester): vid 375 och 390 bred ryms varje takformsbild inom sitt kort och griden har 2 kolumner; vid 1280 bred har griden 4 kolumner och bilden är 100 px bred. Inget befintligt test ändras.
Nyckelord: max-width.

## DI — bevis
Samma mätning som i DG efter rättningen till output/e2e_170/efter.txt (alla overflow = nej). Skärmbilder output/e2e_170/efter_375.png, efter_390.png och efter_1280.png av fasadsteget. Öppna efter_375.png och efter_1280.png med Read och beskriv dem: antal kolumner, att hela bilden syns inne i kortet, att texten under bilden syns. Inga påhittade mått.
Nyckelord: efter_375.

## DJ — svit och avslut
- Hela sviten. 2211 passed + nya, inga nya fel. Inget befintligt test ändras.
- Commit 1 (kod) och push, commit 2 'docs: uppdatera CLAUDE.md och STATUS.md' och push. STATUS.md: session 170 överst, ej deployad.
- Kopiera STATUS.md och CLAUDE.md till output/docs/ (spegla_docs.py).
- bash scripts/k.sh bash scripts/server.sh stop. granska.py --session 170 sist, rapporten efter. Skriv ordet granska.
