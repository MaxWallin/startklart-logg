# Session 219 — Steg 2: dölj stosens ledtext när rökrörsdiametern är förifylld, och texten '(enligt installationsanvisningen)' när källan är en anvisning. Godkänd av Max i chatten 2026-10-20.

Max beslut 2026-10-20: (1) när rökrörsdiametern förifylls ur registret visas inte ledtexten 'Anvisningen anger Ø... mm utvändigt — ange invändigt mått enligt installationsanvisningen.' (den visas fortfarande när bara stosens ytterdiameter finns, som för Contura i20). (2) Den förifyllda raden lyder 'Rökrörsdiameter 150 mm (enligt installationsanvisningen)' när kalla_falt.rokror_diameter_mm = 'anvisning'; annars som i dag '(tillverkarens uppgift)'. Ingen deploy (separat), inga mejl, inga kommandon mot servern, mot Neon bara SELECT, ingen ändring i registret. Montörsflödet (KUNDFLODE=0) oförändrat. kundguide_layout.py och data/byggr/*.json orörda.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under KO, KP, KQ, KR, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md och session 211 i docs/status_arkiv.md först. All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Högst 60 rader per Write/Edit. Texter i JS med unicode-escapes. Inget test tas bort eller skippas. Tillatna testandringar: tests/test_rokror_forifyllning_211.py (bara den förväntade texten '(tillverkarens uppgift)' byts mot '(enligt installationsanvisningen)' för produkter med kalla 'anvisning'; inga andra ändringar). Nya tester i nya filer. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga på main. Avsluta utan frågor.

## KO — baslinje
git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Visa var ledtexten och den förifyllda raden byggs (grep i static/js/eldstad.js och routes). SELECT: antal produkter med rokror_diameter_mm per kalla. Skriv BASLINJE.

## KP — ändring
- Ledtexten döljs när förifyllning sker (eldRokrorForifyll eller motsvarande) och visas igen om användaren väljer en annan modell utan förifyllt värde.
- Radtexten väljs efter rokror_diameter_mm_kalla: 'anvisning' → '(enligt installationsanvisningen)', annat → '(tillverkarens uppgift)'.
- Cache-buster för eldstad.js höjs (nytt datum-suffix).
- Ny testfil tests/test_stosledtext_219.py (Playwright mot lokal server): Contura 510 Style → raden med '(enligt installationsanvisningen)', ingen ledtext synlig; Contura i20 → ledtext synlig, knapparna 100/150/200/Annat; byte 510 Style → i20 → ledtexten tillbaka.
Nyckelord: installationsanvisningen.

## KQ — kontroll
Skärmbilder output/e2e_219/rokror_510.png och rokror_i20.png (lokal server), öppna med Read och beskriv. Montörsflödet: starta servern med KUNDFLODE=0 och visa att steg 2 laddas.
Nyckelord: e2e_219.

## KR — avslut
Hela sviten; ett test som faller körs en gång till för sig; går det: AVVIKELSE (instabilt). Commit med STATUS.md i SAMMA commit ('## ⏳ Session 219 ... (ej deployad)' överst, 'Senast uppdaterad: 2026-10-20 (session 219)'); STATUS.md under 20000 byte; test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 219 --bas <HEAD från KO> sist; rapporten även till output/korningar/219/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
