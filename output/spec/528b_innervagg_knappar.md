# Session 528b — Innervagg: anvandaren anger avstandet med - / + (5 cm) i steg 3, planritningen ritar vaggen pa det avstandet. Max 2026-11-14 08:10 ('anvandaren behover kunna justera med +/- knappar', steg 5 cm). Fortsattning pa 528 (som bara gjorde serverdelen: '0,80 m' nar rummets vagg finns, annars '< 1 m'). Pa main. Ingen deploy.

Underlag: output/korningar/528/rapport.md (las hela: innervaggen skickas som innervagg_finns/innervagg_sidor/innervagg_brannbar, ingen koordinat; placering_zoner.pilar_tva; planritning_inomhus._hitta_innervagg_linje; JS _eldInnervaggSegment, ELD_GRANS_M). Las om den har filen efter varje kontextsammanfattning. Rapportera under ADW, ADX, ADY, exakt de och inga andra.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash. data/regler (inkl. _sparrar), docs/regler, data/byggr, hooken och .claude/ rors inte. Brandregeln (1 m-zonen, vad som ar godkant) andras inte.
- Tillatna andringar: static/js/eldstad.js, static/css/, static/index.html (?v= hojs enligt test_cacheversion_519), startklart/routes/eldstad.py (nytt falt), startklart/rules/placering_zoner.py, startklart/generators/planritning_inomhus.py, nya tests/test_innervagg_knappar_528b.py. Inga befintliga tester andras, tas bort eller skippas (tests/test_innervagg_matt_528.py far andras: 528 ej deployad, redovisa varje andring). Faller ett befintligt test: STOPP, redovisa.
- HELA SVITEN KORS INTE.

## ADW — andring
Krav output/ko/529b/KLAR eller AVBRUTEN. git switch main, git pull --ff-only, HEAD = origin/main (40 tecken).
1. Steg 3 (bada floden): for varje vald innervaggssida visas raden 'Avstånd till innervägg (<sida>)' med knapparna '−' och '+' och vardet emellan ('0,50 m'). Steg 0,05 m; min 0,05, max 0,95 (knappen inaktiv vid gransen). Startvarde 0,50 m och hjalptexten 'Mät från eldstadens kant till väggen'. Knappar minst 44x44 px, aria-label 'Minska avstånd 5 cm'/'Öka avstånd 5 cm', fungerar med tangentbord. Ingen ny literal 1 m i JS (anvand ELD_GRANS_M). Andras vardet uppdateras plan-forhandsvisningen (innervaggslinjen flyttas) om den ritas dar.
2. Payload: nytt falt innervagg_avstand_m = {sida: meter}. Servern validerar 0.05-0.95, steg 0.05 (avrunda till narmaste 0.05; utanfor -> 400 med svensk text). Saknas faltet: dagens beteende exakt (bakatkompatibelt).
3. Planritningen: finns innervagg_avstand_m for sidan -> vaggen ritas pa det avstandet fran eldstadens kant (samma referens som yttervaggspilarna) och pilen far etiketten med tva decimaler ('0,65 m'). Annars som efter 528. FEL i 528 som ska bort (output/e2e_528/Planritning_exempel_innervagg_Lahall_12_9_sida1.png): med innervagg 'framfor' ritades den lila innervaggen PA yttervaggens linje till vanster och tva pilar gick till samma vagg ('0,8 m' och '0,80 m'). Innervaggen ska alltid ritas som en egen linje inne i rummet pa den valda sidan (framfor = i eldstadens framriktning), aldrig pa en yttervagg, och bara en pil per vagg.
Ny tests/test_innervagg_knappar_528b.py: (a) API: avstand 0,65 framfor -> PDF-text '0,65 m', vagglinjen 0,65 m fran kanten (geometri); (b) faltet saknas -> som 528; (c) 0,03 och 1,20 -> 400; (d) Playwright KUNDFLODE=1 iphone + dator (mocka unpkg/OSM som test_steg4_rader_414): innervagg framfor -> raden syns, tre klick + fran 0,50 -> '0,65 m', '-' inaktiv vid 0,05, '+' inaktiv vid 0,95, genererad planritning innehaller '0,65 m'; (e) KUNDFLODE=0 samma rad syns; (f) Lahall 12:9-exemplet fran 525/528 (eldstad vid vastra ytterväggen, innervagg framfor 0,80): innervaggslinjen ligger inte pa nagon yttervagg, ligger i eldstadens framriktning, och exakt en pil har etiketten '0,80 m'. Kor test_innervagg_knappar_528b, test_innervagg_matt_528, tests/test_plan*.py, tests/test_placering*.py, tests/test_innervagg*.py, test_frontend_sektioner, test_frontend_kontrakt, test_frontend_eldstad_behavior, test_cacheversion_519, test_docs_storlek. 0 failed, inga nya skipped.
Bilder via riktigt flode till output/e2e_528b/: steg 3 med knappraden (iphone + dator) och planritningen (PNG). Oppna och beskriv varje bild.
Nyckelord: innervagg_avstand_m.

## ADX — dokument
STATUS.md '## Session 528b (2026-11-14) — Innervagg: avstand med - / +' overst, 'Senast uppdaterad: 2026-11-14 (session 528b)', under 20000 byte; test_docs_storlek.
Nyckelord: STATUS.

## ADY — avslut
Commit + push main. spegla_docs.py. Servern stoppad. granska.py --session 528b --bas <HEAD fran ADW, 40 tecken> sist; rapporten aven till output/korningar/528b/rapport.md. Skriv ordet granska.
Nyckelord: granska.
