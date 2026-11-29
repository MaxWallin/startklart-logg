# Session 495 — Kartlaggning (ingen kodandring): 'Avstand cc skorsten–nock' skiljer mellan fasadsteget och PDF:en. Dagtid pa main. Ingen deploy, inget mot produktionen.

Fynd i 494 (klicktest i produktion, Lahall 12:9 Taby, Contura i8 + Premodul 150, invandig, eldstaden i SO-hornet 0,1 m fran ostra och 0,2 m fran sodra ytterväggen, sadeltak, vagg 2,7, taklutning 27, fall 2): fasadsteget visar 'Avstånd cc skorsten–nock 4,05 m' (dator och iPhone, output/e2e_prod_494/steg4_fasad.png, steg4_iphone.png, resultat.json fasad_text), men 3_Fasadritning.pdf ur samma generering visar 'Avstånd cc skorsten–nock 3,75 m' (output/e2e_prod_494/fasad_prod.png). Forhandsvisningen sager 'Samma ritning som hamnar i din PDF'. Dessutom star 'Skorsten över nock -0,59 m' i PDF:en (fall 2, skorsten under nock — tillatet enligt 475; texten ar Max beslut, inte denna session).

Las om den har filen efter varje kontextsammanfattning. Rapportera under YN, YO, exakt de och inga andra.

## Regler
- Som output/spec/480_innervagg_genom_yttervagg.md ## Regler (las den), men INGEN kodandring och inga nya tester committas (hjalpskript under output/kartlaggning_495/). Lokal server via scripts/server.sh med KUNDFLODE=1. Inget mot produktionen, Neon bara SELECT.

## YN — reproduktion och orsak
git switch main, git pull --ff-only, HEAD = origin/main (40 tecken). Las output/e2e_prod_494/resultat.json och kor.py (vilka varden flodet skickade). Reproducera lokalt: samma byggnad/placering via samma API-anrop som klienten (fasad_forhandsvisning och /api/generate/eldstad) och via klientens berakning i static/js/eldstad.js. Visa for bada vagarna: indata (placering x/y, takform, taklutning, vagghojd, nock, vald fasad/gavel, skorstenens position) och utdata cc-avstand. Hitta var vardet raknas i klienten (eldstad.js) och i servern (startklart/generators/fasad_geometri.py, fasadritning.py, routes) och varfor de skiljer 0,30 m (t.ex. horisontellt vs langs takfallet, eldstadens mitt vs skorstenens mitt, OBB-projektion i 484 vs klientens rektangel, avrundning). Tabell: falt | klient | server | skillnad | orsak med fil:rad.
Nyckelord: BASLINJE.

## YO — forslag, avslut
output/kartlaggning_495/resultat.md: orsak, vilket varde som ar ratt enligt ritningens geometri (mat i PDF:en med get_drawings mot skalan 1:100), forslag till rattning (en kalla for vardet, test som jamfor klientens visade text med PDF-texten for samma indata), beraknad storlek. Inga andringar i startklart/ eller static/. STATUS.md '## Session 495 (2026-11-11) — Kartlaggning cc-avstand fasadsteg vs PDF' overst, 'Senast uppdaterad: 2026-11-11 (session 495)', under 20000 byte; test_docs_storlek. Commit (docs + output/kartlaggning_495) + push main. spegla_docs.py. Servern stoppad. granska.py --session 495 --bas <HEAD fran YN, 40 tecken> sist; rapporten aven till output/korningar/495/rapport.md. Skriv ordet granska.
Nyckelord: granska.
