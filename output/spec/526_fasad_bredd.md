# Session 526 — Fasadritning: mattsatt skorstenens bredd i bada vyerna (Danderyd kraver bredd och hojd). Backlog prio 2, Claude 2026-11-13 (fasadutredning Claude Docs 93r1pvmLRo79iSUCrjxPnR). Pa main. Ingen deploy (deploy = Max separat).

Las om den har filen efter varje kontextsammanfattning. Rapportera under ADK, ADL, ADM, exakt de och inga andra.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash. Servern (startklart/) och flodena oforandrade utom ritningsgeneratorn for fasad. data/regler (inkl. _sparrar), docs/regler, data/byggr, hooken och .claude/ rors inte. Inga kommunkrav andras.
- Tillatna andringar: modulen/modulerna som ritar fasadritningen (blad F-01 langsida och F-02 gavel; hitta via grep pa 'F-01' och 'F-02' under startklart/ och scripts/), nya testfiler tests/test_fasad_bredd_526.py. Inga befintliga tester andras, tas bort eller skippas. Faller ett befintligt test: STOPP, redovisa test och orsak.
- static/ andras inte (om static/js eller static/css maste andras: STOPP, redovisa).
- HELA SVITEN KORS INTE (pytest tests/ och scripts/svit.sh forbjudna).

## ADK — kartlaggning och andring
git switch main, git pull --ff-only, HEAD = origin/main (40 tecken). Kartlagg kort: var skorstenens hojd mattsatts i dag i bada bladen (funktion, rad), vilken bredd skorstenen ritas med (kalla: produktdata/Neon-falt eller fast varde) och om bredden finns for utanpaliggande och genomgaende skorsten.
Andring: lagg till ett mattsatt bredd-matt for skorstenen i bada vyerna, i samma stil (linjetyp, pilar, typsnitt, enhet m med tva decimaler) som befintliga matt i samma blad. Mattet placeras ovanfor eller vid sidan av skorstenen sa att det inte krockar med hojdmatt, nivatrianglar, takfotsmatt, etiketter eller namnruta. Saknas bredd i data: rita inget bredd-matt (ingen gissning) och skriv det i rapporten.
Ny tests/test_fasad_bredd_526.py: (a) genomgaende skorsten: bredd-matt finns i bada bladen med vardet ur data; (b) utanpaliggande vid gavel: samma; (c) bredd saknas -> inget bredd-matt, inget fel; (d) inga overlapp mellan bredd-mattets text-bbox och ovriga texter i bladet (anvand samma overlappskontroll som befintliga fasadtester om den finns).
Kor test_fasad_bredd_526 + alla tests/test_fasad*.py + tests/test_skorsten*.py som inte kraver Playwright-server, samt test_docs_storlek. 0 failed, inga nya skipped.
Bilder: generera fasad-PDF for Taby LAHALL 12:9 (samma indata som exempel_523) genomgaende och utanpaliggande, rendera bada bladen till PNG under output/e2e_526/. Oppna varje bild och beskriv: bredd-mattet synligt, vardet, inga krockar.
Nyckelord: bredd.

## ADL — dokument
STATUS.md '## Session 526 (2026-11-14) — Fasadritning: skorstenens bredd mattsatt' overst, 'Senast uppdaterad: 2026-11-14 (session 526)', under 20000 byte; test_docs_storlek.
Nyckelord: STATUS.

## ADM — avslut
Commit + push main. spegla_docs.py. granska.py --session 526 --bas <HEAD fran ADK, 40 tecken> sist; rapporten aven till output/korningar/526/rapport.md. Skriv ordet granska.
Nyckelord: granska.
