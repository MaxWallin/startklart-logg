# Session 538 — Planritningens namnruta visar 'Stockholm kommun' for Lahall 12:9 (Taby). Fel hittat av Claude i output/exempel_537/*.png (granskad 2026-11-14 15:20). Pa main. Ingen deploy.

Underlag: output/korningar/537/rapport.md, output/exempel_537/bild.py. Rapportera under AEW, AEX, AEY, exakt de och inga andra.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash. Tillatna andringar: startklart/generators/planritning_inomhus.py och startklart/generators/fasadritning.py (namnrutans kommunfalt), startklart/routes/ bara om kommunen inte skickas vidare till planritningen, ny tests/test_namnruta_kommun_538.py. Befintliga tester andras inte; faller nagot: STOPP.
- HELA SVITEN KORS INTE.

## AEW — rattning
Krav output/ko/537/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (40 tecken).
1. Ta reda pa varfor kommunen blev 'Stockholm': default i generatorn/namnrutan, i bild.py-indata, eller i routen. Redovisa med fil och rad.
2. Ingen default-kommun far finnas i namnrutan (varken plan eller fasad). Saknas kommunen: skriv '—' i faltet. Kommunen ska alltid tas ur fastighetens kommunkod/val i flodet (samma kalla som fasadritningen anvander i dag).
3. Kontrollera via lokal server (KUNDFLODE=1) att /api/generate/eldstad for Taby LAHALL 12:9 ger planritning och fasadritning med 'Täby kommun' i namnrutan (las PDF-texten).
Ny tests/test_namnruta_kommun_538.py: (a) planritning med kommun Taby -> 'Täby kommun'; (b) utan kommun -> '—', aldrig 'Stockholm'; (c) fasad samma; (d) API-flodet Taby (server) -> bada PDF:erna 'Täby kommun'. Kor test_namnruta_kommun_538, test_planritning_namnruta_537, test_pil_etikett_531, test_sidnamn_532, tests/test_plan*.py, tests/test_fasad*.py (utan server), test_docs_storlek. 0 failed, inga nya skipped.
Bilder: kor om output/exempel_537/bild.py med kommun Taby, skriv till output/exempel_538/ (samma filnamn, bada planritningarna, PDF + PNG). Oppna varje PNG och beskriv namnrutans alla falt.
Nyckelord: Täby kommun.

## AEX — dokument
STATUS.md '## Session 538 (2026-11-14) — Namnruta: kommun utan default' overst, 'Senast uppdaterad: 2026-11-14 (session 538)', under 20000 byte; test_docs_storlek.
Nyckelord: STATUS.

## AEY — avslut
Commit + push main. spegla_docs.py. Servern stoppad. granska.py --session 538 --bas <HEAD fran AEW, 40 tecken> sist; rapporten aven till output/korningar/538/rapport.md. Skriv ordet granska.
Nyckelord: granska.
