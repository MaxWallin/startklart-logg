# Session 540 — Planritning hornfall: tva mattetiketter overlappar (0,067 m2) sedan 531; test_pdf_layout_370 luckrades i 539. Max 2026-11-14 19:00 '2' (ratta forst, sedan deploy 536b i kvall). Pa main. Ingen deploy.

Underlag: output/korningar/539/rapport.md (tabellen, rader for test_pdf_layout_370), output/korningar/531/rapport.md. Rapportera under AFM, AFN, AFO, exakt de och inga andra. Las om den har filen efter varje kontextsammanfattning.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash. Tillatna andringar: startklart/generators/planritning_inomhus.py (_rita_pil_vagg / etikettval) och tests/test_pdf_layout_370.py (bara att aterstalla skarpan for etikett-mot-etikett, se nedan). Inget annat. Faller ett annat befintligt test: STOPP.
- HELA SVITEN KORS INTE (det gor deployen).

## AFM — rattning
Krav output/ko/539/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (40 tecken).
1. Etikett-mot-etikett-overlapp ar alltid fel: valj kandidat sa att ingen etikett-bbox overlappar en annan (strikt krav fore 'narmast egen pil'). Finns ingen kandidat nara egen pil utan overlapp: flytta langre ut langs/vinkelratt mot egen pil (upp till 1,0 m fran pilens mitt) innan nagon overlapp tillats; tillats den anda: logga varning, redovisa fallet.
2. tests/test_pdf_layout_370.py: aterstall kravet att mattetiketter inte overlappar varandra (overlap == 0, inte <= 0.1). Overlapp etikett mot brandavstandscirkelns linje far fortsatt finnas (531, cirkeln ar inte hard). Redovisa diffen.
3. 531-kraven galler fortfarande: etikett narmare egen pil an andra pilar (test_pil_etikett_531).
Kor tests/test_pdf_layout_370.py, test_pil_etikett_531, test_sidnamn_532, test_planritning_namnruta_537, test_namnruta_kommun_538, tests/test_pil*.py, tests/test_rad*.py, tests/test_*innervagg*.py, tests/test_plan*.py, tests/test_placering*.py med lokal server. 0 failed, inga nya skipped.
Bild: rendera horn_v-fallet ur test_pdf_layout_370 till output/e2e_540/horn_v.png och kor om output/exempel_538/bild.py till output/exempel_540/. Oppna bilderna och beskriv etiketterna.
Commit + push main.
Nyckelord: overlap == 0.

## AFN — dokument
STATUS.md '## Session 540 (2026-11-14) — Hornfall: etiketter overlappar inte' overst, 'Senast uppdaterad: 2026-11-14 (session 540)', under 20000 byte; test_docs_storlek.
Nyckelord: STATUS.

## AFO — avslut
spegla_docs.py. Servern stoppad. granska.py --session 540 --bas <HEAD fran AFM, 40 tecken> sist; rapporten aven till output/korningar/540/rapport.md. Skriv ordet granska.
Nyckelord: granska.
