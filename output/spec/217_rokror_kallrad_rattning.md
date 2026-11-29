# Session 217 — Rättning av provlistan rokror_215.csv: källraden för F 370-serien och variantkontroll (ingen skrivning)

Claudes granskning av 215 (2026-10-20): de 10 raderna F 370/371/373/377/378 Advance (och HT) har kalla_rad '11.0 Garantibetingelser ...' (en rad ur innehållsförteckningen), inte raden med rökrörsdimensionen. F 232, F 233 och F 163 C har fått FORSLAG ur dokument för F 230 resp. F 162/163 utan att rapporten visar att varianten står i dokumentets titel eller typlista. Bara läsning av redan cachade PDF:er under inbox/dop/nobb/ och inbox/dop/jotul/ (ingen ny webbhämtning), ingen skrivning till Neon (bara SELECT), ingen deploy, inga mejl, inga kommandon mot servern.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under KH, KI, KJ, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md, docs/ref/rokror_dop_tackning.md och scripts/hamta_rokror_nobb.py först. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Inget befintligt test ändras, tas bort eller skippas; nya tester i nya filer. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga på main. Avsluta utan frågor.

## KH — baslinje
git switch main, git pull --ff-only, HEAD = origin/main (visa). output/ko/215/KLAR ska finnas. Visa ur inbox/dop/rokror_215.csv alla FORSLAG-rader med modell, värde, kalla_rad. Skriv BASLINJE.

## KI — rättning
- Orsak: varför regexen träffade innehållsförteckningen för F 370-dokumentet (visa raden och regexen). Rätta i scripts/hamta_rokror_nobb.py så att kalla_rad alltid är raden där mm-värdet står, och att en rad utan mm-värde aldrig ger FORSLAG.
- För varje FORSLAG-rad: visa den sida och rad i den cachade PDF:en där varianten (exakt modellnamn eller typbeteckning) står i titel eller typlista. Finns varianten inte: status OSAKER med flaggan 'variant_ej_i_dokument'.
- Kör om skriptet mot cachen (ingen nätverkstrafik; visa att inga HTTP-anrop görs) till inbox/dop/rokror_217.csv (samma kolumner). Visa FORSLAG/OSAKER/SAKNAS och fem stickprov med källrad ordagrant, varav minst två ur F 370-serien.
- Nya tester tests/test_hamta_rokror_217.py: innehållsförteckningsrad ger inte FORSLAG; variant saknas ger OSAKER.
Nyckelord: rokror_217.csv.

## KJ — avslut
Hela sviten; ett test som faller körs en gång till för sig; går det: AVVIKELSE (instabilt). docs/ref/rokror_dop_tackning.md: avsnitt 'Rättning (session 217)'. Commit med STATUS.md i SAMMA commit ('## ⏳ Session 217 ...' överst, 'Senast uppdaterad: 2026-10-20 (session 217)'); STATUS.md under 20000 byte (flytta äldsta sessionen till docs/status_arkiv.md vid behov); test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 217 --bas <HEAD från KH> --inga-arkiv sist; rapporten även till output/korningar/217/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
