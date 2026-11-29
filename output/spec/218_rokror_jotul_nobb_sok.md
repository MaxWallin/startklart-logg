# Session 218 — Rökrörsdiameter för de 40 Jøtul utan källa: sök på nobb.no med Playwright (ingen skrivning). Godkänd av Max i chatten 2026-10-20.

Max beslut 2026-10-20 (prio): sök på nobb.no efter monterings-/installationsanvisningar för de Jøtul-rader som har status SAKNAS i inbox/dop/rokror_217.csv (40 st efter 215: F 100 ECO, F 105, F 130, F 164-F 167, F 170 Zensoric, F 200 V2, F 405, F 500 ECO, F 520, F 620, I 320 FRL). Webbplatsens villkors-/verifieringssteg får godkännas automatiskt i Playwright (Max Godkänns 2026-10-20). Ingen inloggning, inga personuppgifter skickas, inga formulär utöver villkorssteget och sökfältet. Bara läsning: ingen skrivning till Neon (bara SELECT), ingen deploy, inga mejl, inga kommandon mot servern. Inläsning i registret är ett separat beslut av Max.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under KK, KL, KM, KN, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md, docs/ref/rokror_dop_tackning.md och scripts/hamta_rokror_nobb.py (efter 217) först. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Hosts: nobb.no och cdn.byggtjeneste.no, inga andra. Robots kontrolleras, minst 2 s mellan sidladdningar och nedladdningar, högst 60 sidladdningar totalt. PDF-magic kontrolleras, cache under inbox/dop/nobb/. Inget befintligt test ändras, tas bort eller skippas; nya tester i nya filer. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga på main. Avsluta utan frågor.

## KK — baslinje
git switch main, git pull --ff-only, HEAD = origin/main (visa). output/ko/217/KLAR ska finnas, annars STOPP (bara KN). Visa antal SAKNAS i inbox/dop/rokror_217.csv per serie. Skriv BASLINJE.

## KL — sökning
Nytt scripts/sok_nobb_playwright.py (headless Chromium, PLAYWRIGHT som i övriga e2e-skript): öppna nobb.no, godkänn villkors-/verifieringssteget, sök per serie ('Jøtul F 105' osv.), öppna produktsidan och samla länkar till dokument av typen monterings-/installationsanvisning (FDV). Skriv nya rader i inbox/dop/jotul/nobb_dokument.csv (hittad_via='nobb.no-sok (session 218)'). Logga varje sidladdning (tid, URL) i output/korningar/218/sidor.txt. Skärmbild av villkorssteget och en sökträff: output/korningar/218/villkor.png, sok_traff.png (öppna med Read och beskriv). Blockeras sökningen (captcha, inloggning, 403): STOPP i KL, redovisa, försök inte kringgå.
Nyckelord: nobb.no.

## KM — provlista
Kör scripts/hamta_rokror_nobb.py (med 217:s regler: källrad med mm-värde, variant i dokumentets titel eller typlista, annars OSAKER) för de nya dokumenten → inbox/dop/rokror_218.csv (samma kolumner som rokror_217.csv, bara de 40 raderna). Visa FORSLAG/OSAKER/SAKNAS per serie och fem stickprov med källrad ordagrant. docs/ref/rokror_dop_tackning.md: avsnitt 'Jøtul via nobb.no-sök (session 218)'. Nya tester tests/test_sok_nobb_218.py (mockad sida, ingen nätverkstrafik).
Nyckelord: rokror_218.csv.

## KN — avslut
Hela sviten; ett test som faller körs en gång till för sig; går det: AVVIKELSE (instabilt). Commit med STATUS.md i SAMMA commit ('## ⏳ Session 218 ...' överst, 'Senast uppdaterad: 2026-10-20 (session 218)'); STATUS.md under 20000 byte (flytta äldsta sessionen till docs/status_arkiv.md vid behov); test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 218 --bas <HEAD från KK> --inga-arkiv sist; rapporten även till output/korningar/218/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
