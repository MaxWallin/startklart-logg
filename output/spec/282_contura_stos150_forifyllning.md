# Session 282 — Rokror: forifyll 150 mm for de 48 Contura med bara utvandigt stosmatt, med klartext + Justera. Ingen deploy.

Beslut av Max i chatten 2026-10-26 (alternativ 1, andrar punkt 2 i Max beslut 2026-10-25/session 273 for just detta fall): Session 281 visade att ingen av de 48 Contura-anvisningarna anger invandigt matt, bara 'Anslutningsstosens diameter ar/mater 150 mm utvandigt'. For produkter vars rokrorsdiameter i registret bara ar stosens utvandiga matt (flaggan endast_ytterdiameter eller motsvarande, se docs/ref/rokror_contura_invandigt.md och inbox/dop/rokror_281.csv) ska kunden INTE langre behova fylla faltet. I stallet:
- Rokrorsdiametern forifylls med registervardet (150).
- I steg 2 visas en rad med exakt texten 'Rokrorsdiameter 150 mm (anslutningsstos 150 mm utvandigt enligt tillverkaren)' (med svenska tecken via unicode-escapes: Rökrörsdiameter, utvändigt) och knappen Justera. Siffran tas ur registret, inte hardkodad.
- Justera oppnar det vanliga rokrorsfaltet med vardet ifyllt; kunden kan andra. Andrat varde skickas som i dag.
- Ovriga fall oforandrade enligt 273: modell med riktigt registervarde (inte bara ytter) = faltet dolt, vardet skickas; modell utan varde = faltet syns; manuellt lage = faltet syns forst nar tillverkare+modell ifyllda; byte av marke/modell nollstaller.
- Bada flodena (KUNDFLODE=1 och 0). Handlingarna (PDF, guide, mejl) visar 150 mm som for ovriga registervarden.

Las om den har filen efter varje kontextsammanfattning. Rapportera under UN, UO, UP, UQ, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md (session 281), docs/ref/ko.md och docs/ref/rokror_contura_invandigt.md forst. All korning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i JS/Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Hogst 60 rader per Write/Edit. Registret i Neon andras inte (bara SELECT). Befintliga tester far andras BARA i filerna pa raden 'Tillatna testandringar' i prompten och BARA dar de provar att en produkt med bara utvandigt stosmatt visar det tomma rokrorsfaltet; varje andrat test redovisas med gammal och ny forvantan. Testandringar gors med Edit-verktyget, aldrig via python/sed/redirect. Inga tester tas bort eller skippas. Nya tester i ny fil tests/test_rokror_stos150_282.py. Kommunernas krav (data/byggr/*.json), resolver.py och kundguide_layout.py oforandrade. Anvand aldrig ScheduleWakeup eller Monitor; hela sviten med nohup + disown och sleep 500 + tail i forgrunden; avsluta aldrig turen medan nagot kor. Doda aldrig processer utanfor Playwrights egen Chromium. Stang aldrig av TLS-verifiering. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. gallra_lokalt.py --radera enligt CLAUDE.md ar tillaten, ingen annan radering. Status OK bara nar det provats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fraga pa main. Avsluta utan fragor.

## UN — baslinje
Krav output/ko/281/KLAR. git switch main, git pull --ff-only, HEAD = origin/main = a9f5b4a (visa). Baslinje enligt CLAUDE.md. Visa med grep var 273:s villkor for att visa #eld-rokror-wrap finns och hur 'bara utvandigt' kanns igen (specs-nyckel/flagga i API-svaret). Bilder FORE (iPhone 390x844 + dator 1280x900, KUNDFLODE=1, eldstad 0162 MENJA 6): steg 2 med Contura 510 Style vald, och med en modell med riktigt registervarde (t.ex. Jotul F 305) -> output/korningar/282/fore_*.png. Skriv BASLINJE.

## UO — forifyllning och klartext
Infor regeln ovan i static/js/eldstad.js (och route/API om flaggan inte redan nar klienten). Validering: kraver inget handinmatat varde nar raden visas. Nyckelord: stos.

## UP — tester och kontroll
Nya tester i tests/test_rokror_stos150_282.py: (1) Contura 510 Style: raden med exakt text syns, faltet dolt, 150 skickas i fd; (2) Justera oppnar faltet med 150, andrat varde (t.ex. 130) skickas; (3) byte till modell med riktigt varde: raden dold, faltet dolt; (4) byte till modell utan varde: faltet syns tomt; (5) manuellt lage oforandrat; (6) montorsflodet visar samma rad. Riktig generering via routen for Contura 510 Style i 0162: rokrorsdiametern 150 mm star i handlingen (visa raden ur PDF-texten). Nyckelord: rokror.

## UQ — avslut
Bilder EFTER (samma vyer som UN) -> output/korningar/282/efter_*.png; las dem och beskriv. Hela sviten mot nystartad server, mal 0 fel. Commit med STATUS.md i SAMMA commit ('## Session 282 (2026-10-26) — ...' overst, 'Senast uppdaterad: 2026-10-26 (session 282)'); test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 282 --bas <HEAD fran UN> sist; rapporten aven till output/korningar/282/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
