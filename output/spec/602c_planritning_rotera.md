# 602c — Planritning med strikt skala (Lulea 1:100): rotera byggnaden till sin huvudaxel nar den inte ryms oroterad. Ingen deploy.

602b (70daf3f): med plan_skala 100 (2580) genereras INGEN planritnings-PDF for ERSNAS 18:22 ('Planritning ryms inte pa A2 i skala 1:100'), fast Lulea kraver planritning. Orsak: L-formad byggnad ca 28,5 x 18 m liggande ca 37 grader mot norr; axelparallell ram blir ca 32 x 32 m. Roterad efter byggnadens huvudaxel (samma minsta omslutande rektangel som fasadritningen anvander) ryms den pa A3 i 1:100 (ca 342 x 245 mm). Gren main. Startar efter 602b. Ingen deploy, inga mejl, inget mot produktion/VPS; Neon bara SELECT. data/regler, docs/regler, startklart/data/byggr och profilerna rors inte.

## ASQ — Kartlagg
1. git status ren, git pull --ff-only (70daf3f). Redovisa hur fasadritningen raknar byggnadens orientering (OBB/huvudaxel) och var planritning_inomhus.py transformerar koordinater (display_coords, minx/miny), norrpil och mattpilar.

## ASR — Ratta
1. Bara nar en strikt skala ar satt (plan_skala) och byggnaden inte ryms oroterad pa A3: rotera alla planritningens element (ytterkontur, innervaggslinje, eldstad, brandavstandsruta, mattpilar och mattetiketter, innervagg) runt byggnadens centrum sa att huvudaxeln ligger vagrat. Norrpilen roteras lika mycket sa att den fortfarande pekar mot verklig norr. Mattens varden andras inte (texterna horisontella och lasbara). Ryms den roterad pa A3: A3; annars A2; annars som 602b (ingen PDF, varning).
2. Inget annat beteende andras: utan plan_skala (alla andra kommuner) eller nar byggnaden ryms oroterad: exakt som i dag.

## ASS — Tester och bilder
1. Ny tests/test_planritning_rotera_602c.py: (a) L-formad byggnad 28,5 x 18 m vriden 37 grader med plan_skala 100 ger PDF i 1:100 pa A3, rubrik och namnruta '1:100 (A3)'; (b) norrpilens vinkel = -rotationen (inom 1 grad); (c) mattetiketternas varden lika som oroterat; (d) samma byggnad utan plan_skala ger samma resultat som fore 602c (ingen rotation); (e) 0160 LAHALL oforandrad.
2. Rendera ERSNAS 18:22 med riktig Lantmateriklient (lokal server MEJL_TRANSPORT=mock) till output/korningar/602c/planritning.png (PDF:en, 150 dpi). Oppna med Read: skala, format, namnruta 'Luleå kommun', norrpil, eldstadens lage och matt.
3. Kor test_plan_skala_602b, test_planritning_574, test_planritning_rubrik_574b, test_skala_pdf, test_kommunprofil_2580_596, test_kommunspecifika_handlingar_602 + den nya. Egen server bara om ingen lyssnar, stang den. HELA SVITEN KORS INTE.

## AST — Avslut
Commit 'Planritning: rotera vid strikt skala (602c)' + push main. granska.py --session 602c --bas 70daf3f. Rapport output/korningar/602c/rapport.md, Forslag sist, sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
