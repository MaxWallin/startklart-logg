# Session 480 — Rattning: egna innervaggar i planritningen kan dras igenom ytterväggen. Dagtid pa main. Ingen deploy. Max 2026-11-10 09:5x: 'När jag bygger egna innerväggar i planritningen så kan innerväggarna gå igenom ytterväggen. Fixa det.'

Las om den har filen efter varje kontextsammanfattning. Rapportera under WD, WE, WF, exakt de och inga andra.

## Regler
- Som output/spec/477_tokenmanager_las.md ## Regler (las den). Ingen fetch-mock av /api/eldstad/*; bara unpkg/OSM/kartbilder far mockas. Bilder bara via riktiga flodet (steg 1 -> Nasta-knapparna), aktivt steg kontrolleras innan bilden sparas. Montorsflodet (KUNDFLODE=0) far samma rattning om det har samma innervaggsverktyg (redovisa); inget annat andras dar.
- Inga befintliga tester andras, tas bort eller skippas. Hela sviten kors inte.

## WD — baslinje
git switch main, git pull --ff-only, HEAD = origin/main (3d8de89 eller senare, alla 40 tecken). Kartlagg 'bygg egna innervaggar' i steg 3 (eldstad.js: funktioner och rader for att rita, flytta, dra i andpunkter, snappa; ev. 'ett omrade innervagg' fran 356 och inre linjen _eldPolygonInat). Reproducera med Playwright via riktiga flodet (0160 LAHÄLL 12:9, huvudbyggnaden): rita en innervagg som borjar inne i huset och slutar utanfor ytterväggen; dra en andpunkt utanfor. Spara bild fore (output/e2e_480/fore_dator.png). Visa ocksa hur innervaggarna kommer till servern (payload-falt) och ritas i 2_Planritning.pdf (generator och rader) — ritas de dar ocksa genom ytterväggen? Skriv BASLINJE.
Nyckelord: BASLINJE.

## WE — rattning
1. Klienten: en innervagg kan aldrig ga utanfor husets inre linje (innerkanten av ytterväggen). Andpunkter som hamnar utanfor — vid ritning, drag och flytt — klipps/snappas till narmaste punkt pa inre linjen; ett segment som korsar ytterväggen klipps vid inre linjen. Innervagg helt utanfor huset ritas inte. Fungerar for oregelbundna polygoner (L-form), inte bara bbox.
2. Servern (forsvar i djupet): samma klippning i planritningens generator innan ritning, sa att aldrig nagot ritas genom ytterväggen i PDF:en aven om klienten skickar fel. Ingen andring av placeringslogik for eldstad eller av avstand/regler.
3. Ingen ny kundtext.
Nyckelord: innervagg.

## WF — tester, bilder, avslut
Nytt tests/test_innervagg_klipp_480.py: (a) enhetstest pa serverns klippning (segment inne, korsar, helt utanfor, andpunkt pa linjen, L-form) med shapely covers mot inre polygonen, tolerans 0; (b) Playwright dator 1440 och iPhone 390 via riktiga flodet: rita innervagg ut genom ytterväggen och dra en andpunkt utanfor -> alla innervaggspunkter inom inre polygonen. Kor nya + testfiler som ror innervaggar/planritning (grep innervagg, _eldPolygonInat, planritning) + test_frontend_kontrakt + test_docs_storlek med lokal server (KUNDFLODE som i svit.sh): 0 failed, inga nya skipped.
Bilder via riktiga flodet -> output/e2e_480/efter_dator.png och efter_iphone.png (steg 3 aktivt, innervaggen stoppad vid ytterväggen) + planritningens PDF ur /api/generate/eldstad renderad till output/e2e_480/planritning.png (120 dpi). Oppna alla med Read och beskriv.
Commit med STATUS.md i SAMMA commit ('## Session 480 (2026-11-10) — Innervaggar stannar vid ytterväggen' overst, 'Senast uppdaterad: 2026-11-10 (session 480)', under 20000 byte). Push main. spegla_docs.py. Servern stoppad. granska.py --session 480 --bas <HEAD fran WD, alla 40 tecken> sist; rapporten aven till output/korningar/480/rapport.md. Skriv ordet granska.
Nyckelord: granska.
