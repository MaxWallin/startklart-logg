# Session 537 — Planritning: namnruta, norrpil och skalstock (som fasadritningen). Max B-537 2026-11-14 14:10 Godkanns. Regelexpert 535 (output/regelexpert/535/jamforelse.md): prio 1-luckor i planritningen. Pa main. Ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under AET, AEU, AEV, exakt de och inga andra.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash. data/regler, docs/regler, hooken och .claude/ rors inte. Brandregler, matt och befintliga texter i ritningen andras inte (bara tillagg).
- Tillatna andringar: startklart/generators/planritning_inomhus.py (och vid behov den modul som ritar fasadritningens namnruta, for att ateranvanda den utan att andra fasadens utseende), nya tests/test_planritning_namnruta_537.py. Befintliga tester andras inte; faller nagot: STOPP, redovisa.
- HELA SVITEN KORS INTE.

## AET — andring
Krav output/ko/534/KLAR eller AVBRUTEN. git switch main, git pull --ff-only, HEAD = origin/main (40 tecken).
1. Namnruta nere till hoger pa planritningen, samma utseende och falt som fasadritningens (startklart/generators/fasadritning.py): StartKlart-ruta, rubrik 'PLANRITNING', underrubrik 'Anmälan – installation av eldstad', Fastighet, Kommun, Innehåll ('Plan, eldstadens placering'), Skala ('1:100 (A4)'), Datum, Ritad av ('StartKlart'), Ritningsnummer ('A-01'), Blad ('1 / 1'), Status ('För anmälan'). Ateranvand fasadens funktion om mojligt.
2. Norrpil (samma symbol som fasadritningens nyckelplan) uppe till hoger, riktad efter husets verkliga orientering (norr = +y i varldskoordinater).
3. Grafisk skalstock 0-5 m (samma stil som fasadritningens) nere till vanster; ta bort eller behall texten 'Skala 1:100 (A4)' — behall om den inte krockar med skalstocken.
4. Inget far overlappa ritningen, legenden, texten under ritningen eller varandra. Ritningen far skalas om bara om skalan fortsatt ar exakt 1:100 pa A4.
Ny tests/test_planritning_namnruta_537.py: PDF-text innehaller 'PLANRITNING', fastighetsbeteckningen, 'A-01', 'För anmälan', '1:100'; norrpilens 'N' finns; skalstockens '0' och '5' finns; inga text-bbox overlappar (befintlig overlappskontroll om den finns); skalan ar exakt 1:100 (mat ett kant i PDF-enheter). Kor test_planritning_namnruta_537, test_pil_etikett_531, test_sidnamn_532, test_innervagg_knappar_528b, test_innervagg_matt_528, tests/test_plan*.py, tests/test_placering*.py, test_docs_storlek. 0 failed, inga nya skipped.
Bilder: kor om output/exempel_532/bild.py men skriv till output/exempel_537/ (samma filnamn), och generera aven planritningen utan innervagg for Lahall 12:9 med samma indata som output/exempel_523 (Planritning_exempel_Lahall_12_9.pdf) till output/exempel_537/. PDF + PNG. Oppna varje PNG och beskriv namnruta, norrpil, skalstock, pilar och etiketter.
Nyckelord: A-01.

## AEU — dokument
STATUS.md '## Session 537 (2026-11-14) — Planritning: namnruta, norrpil, skalstock' overst, 'Senast uppdaterad: 2026-11-14 (session 537)', under 20000 byte; test_docs_storlek.
Nyckelord: STATUS.

## AEV — avslut
Commit + push main. spegla_docs.py. granska.py --session 537 --bas <HEAD fran AET, 40 tecken> sist; rapporten aven till output/korningar/537/rapport.md. Skriv ordet granska.
Nyckelord: granska.
