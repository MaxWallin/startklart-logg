Lägg "sista hela sviten" (match på rad som börjar med antal ≥ 1000 passed) i stället för "sista pytest-slutraden" i `_rubrik_skippade`, så att delkörningar efter servern stoppats inte triggar `FLER AN 1 SKIPPAD`.
Flytta ut `output/e2e_102/pdfs/` ur `output/` till `tests/fixtures/dop_pdfs/` (eller lägg `e2e_102` i gallringens BEHALL-lista) så att framtida gallring inte raderar testfixtures på nytt.
Lägg till `label: '\u00d6vrigt (ingen egen rubrik f\u00f6r situationsplan)'` direkt i `0162.json`-fältet för situationsplan — då försvinner behovet av fallback-mappingen i `upload.py` och allt kommer ur en enda källa (datan).
--
HEAD lokalt: 2e6c3fc857d40c1b1473b7a08c9b79b01a602328
origin/main: 2e6c3fc857d40c1b1473b7a08c9b79b01a602328
VPS: e0afc27 (oförändrad enligt prompt, ej kontrollerad)
