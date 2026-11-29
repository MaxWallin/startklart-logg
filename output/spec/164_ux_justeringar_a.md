# Session 164 — UX-justeringar i eldstadsflödet (del A: steg 2–4)

Beslut av Max 2026-10-16 20:49 (klickfrågor Godkänns). Gäller kundflödet (KUNDFLODE=1). Montörsflödet (KUNDFLODE=0) ska fungera som förut. Ingen deploy.

Läs först: CLAUDE.md, STATUS.md, static/index.html (eldstadsdelen, id eldp2/eldp3/eldp4), static/js/eldstad.js, static/css/main.css. Filer hittas med grep, inte hårdkodade sökvägar.

## CA — Baslinje och kartläggning
- Kör hela sviten med bash scripts/k.sh och notera antal passed/skipped (förväntat cirka 2193 passed 1 skipped). Skriv ordet BASLINJE och siffrorna i rapporten.
- Kartlägg vilka tester och e2e-skript som klickar på .seg-btn i #eld-atgard, #eld-antal-van, #eld-rokror-seg, #eld-vaning-seg, #eld-rum-seg, eller som läser #eld-vagghojd-m, #eld-taklutning-grader, #eld-nockhojd-m, #eld-tak-val. De ska fortsätta fungera utan att ändras.

## CB — Rutor i samma stil som Fastighetstyp och Varumärke (Justering 1)
Följande fem val ska se ut som rutorna för Fastighetstyp (#eld-bygg-grid) och Varumärke (#eld-brand-grid): ram, rundade hörn, samma markering för valt alternativ, i ett rutnät. Bara text, inga ikoner.
1. Åtgärd (#eld-atgard)
2. Antal våningar (#eld-antal-van)
3. Rökrördiameter (#eld-rokror-seg)
4. Bottenvåning/Övervåning (#eld-vaning-seg)
5. Rum (#eld-rum-seg)
Krav: id, data-value, klassen seg-btn och klassen active behålls, så att segGet() och befintliga tester fungerar. Lös det med en ny CSS-klass på behållaren (t.ex. 'ruta-grid') som återanvänder samma regler som bygg-grid/brand-grid. Dela regler i CSS i stället för att kopiera. Inga funktioner för val ändras. Fungerar i mobilbredd 390 px (rutorna radbryts, ingen vågrät rullning).

## CC — Annat hus försvinner inte (Justering 2)
Fel: väljer man 'Tvåbostadshus eller annat' och sedan 'Annat', och därefter klickar på Villa/småhus (eller Fritidshus/Flerbostadshus) i #eld-bygg-grid, ligger raden #eld-bygg-mer kvar. Rätt beteende: när ett val i #eld-bygg-grid görs döljs #eld-bygg-mer igen och länken #eld-bygg-mer-link visas igen (som eldByggReset gör), med det klickade valet aktivt. Val i #eld-bygg-mer ska inte dölja raden.

## CD — Stavfel (Justering 3)
- 'Fri stående kamin' blir 'Fristående kamin' (index.html, och överallt i kod, PDF-generatorer, data och tester där texten visas för kunden).
- 'vrumärke' blir 'varumärke' (eldstad.js, två ställen: Välj vrumärke).
- 'vägghojd' (saknar ö) blir 'vägghöjd' i eldstad.js och fasadritning.py.
- Total genomsökning efter stavfel i allt kunden ser: static/*.html, static/js/*.js, startklart/generators/*.py (texter i PDF), mejltexter och guidetexter. Avkoda \uXXXX-escapes innan du läser. Skriv listan över alla fynd (fil, rad, fel, rättning) till output/korningar/164/stavfel.md. Rätta bara uppenbara stavfel och särskrivningar. Ändra inte facktermer, produktnamn, kommunernas fältnamn (data/byggr/*.json ändras inte) eller texter du är osäker på; lista dem under 'Osäkert' i stavfel.md.
- kundguide_layout.py ändras inte. Ligger ett stavfel där: lista det under 'Osäkert'.
- Ett test som jämför exakt med en felstavad text får INTE ändras. Lista det i rapporten som AVVIKELSE, och låt texten stå kvar.

## CE — Knappen efter planritningen (Justering 5)
Knappen i steg 3 (#eld-btn-gen-inner) säger 'Generera handlingar' även när nästa steg är fasadsteget. Rätt: när eldFasadStegAktivt() är sant ska knappen säga 'Fasadritning' med samma pil. Annars står 'Generera handlingar' kvar. Texten uppdateras när steg 3 öppnas och när rökkanalvalet ändras. Efter eldGenerate (spinner, sedan återställning) ska rätt text komma tillbaka.

## CF — Fasadsteget: standardvärden med Justera (Justering 6)
Gäller #eld-fasad-sec (fasadsteget, skissläget). Takformsrutorna är oförändrade.
Varje rad visar först bara standardvärdet i klartext och en länk 'Justera'. Reglaget och textfältet syns först när man klickat Justera. Det ska vara tydligt att värdet är förifyllt standard:
- Vägghöjd: 'Vägghöjd 2,7 m (standard)'. Standardvärdet ändras från 2,6 till 2,7 (reglage, textfält, placeholder och eventuell standard i backend).
- Taklutning: 'Taklutning 27° (standard)'.
- Nockhöjd: beräknas ur vägghöjd, taklutning, takform och byggnadens bredd (samma formel som backend/_rakna_nock och förhandsvisningen använder). Visas som 'Nockhöjd X,X m (beräknad)'. Justerar man nockhöjden räknas taklutningen om ur den nya nockhöjden och raden för taklutning visar '(beräknad)'. Vid platt tak döljs nockhöjd och taklutning som i dag.
- Skorsten över nock: 'Skorstenens höjd över nock 1,0 m (standard)', Justera visar −/+ som i dag.
- När användaren har justerat ett värde ersätts '(standard)' med '(justerat)'.
- Växeln 'Jag vet taklutningen'/'Jag vet nockhöjden' (#eld-tak-val) tas bort i kundflödet. Om ett test kräver #eld-tak-val: dölj den i stället för att ta bort elementet, och skriv det i rapporten.
- Värdena som skickas till backend (FormData till förhandsvisning och generering) ska bli exakt desamma som i dag för samma inmatning. Förhandsvisningen uppdateras när något värde ändras.
- Texten 'Dra i reglagen – ritningen till höger ändras direkt.' ändras till 'Standardvärden är ifyllda. Klicka Justera om ditt hus avviker – ritningen till höger ändras direkt.'

## CG — Tester i webbläsaren
Playwright mot lokal server (bash scripts/k.sh bash scripts/server.sh start|stop), KUNDFLODE=1, Täby LAHÄLL 12:9, ny skorsten (inte befintlig) så att fasadsteget visas. Värden läses från sidan och sparas som textfiler i output/e2e_164/. Inga påhittade värden.
1. Skärmbilder av steg 2 och steg 3 (1280 px och 390 px bred): output/e2e_164/steg2_1280.png, steg2_390.png, steg3_1280.png, steg3_390.png.
2. CC: klicka Tvåbostadshus eller annat → Annat → Villa/småhus. Spara synligheten för #eld-bygg-mer till cc_mer_synlig.txt (ska vara 'nej') och #eld-byggnadstyp till cc_typ.txt (ska vara 'enbostadshus').
3. CD: spara textinnehållet i #eld-typ till cd_typ.txt (ska innehålla 'Fristående kamin').
4. CE: spara knapptexten i steg 3 till ce_knapp.txt (ska vara 'Fasadritning').
5. CF: skärmbild av fasadsteget före Justera (fasad_standard.png) och efter Justera på vägghöjd (fasad_justera.png). Spara radtexterna för vägghöjd, taklutning, nockhöjd och skorsten till cf_rader.txt. Justera nockhöjd och spara den nya taklutningen till cf_lutning.txt.
6. Kör hela flödet till nedladdning: handlingar genereras, Fasadritning finns i zip. Spara listan över zip-medlemmar till zip.txt.
7. Montörsflödet (KUNDFLODE=0): steg 2 öppnas och genererar som förut. Spara resultat till montor.txt.
Nyckelord för avsnittet: KUNDFLODE.

## CH — Svit och avslut
- Hela sviten igen. Samma antal passed som baslinjen eller fler. Inga nya fel.
- Commit 1 (kod) och push, sedan commit 2 'docs: uppdatera CLAUDE.md och STATUS.md' och push. STATUS.md: lägg till 164 under läget och skriv att 164 inte är deployad.
- Kopiera STATUS.md och CLAUDE.md till output/docs/.
- Kör granska.py sist av alla kommandon, skriv rapporten efter. Skriv ordet granska i avsnittet.
