# Session 215 — Rökrörsdiameter för övriga 64 Jøtul: hämtning och provlista (ingen skrivning). Godkänd av Max i chatten 2026-10-20.

Max beslut 2026-10-20: läsande session för de 64 Jøtul-rader som fick SAKNAS i 212. Bara läsning: ingen skrivning till Neon (bara SELECT), ingen deploy, inga mejl, inga kommandon mot servern. Inläsning i registret är ett separat beslut av Max.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under JV, JW, JX, JY, exakt de och inga andra.

## Regler
- Läs CLAUDE.md, STATUS.md, docs/ref/rokror_dop_tackning.md och scripts/hamta_rokror_nobb.py först. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit.
- Hämtning bara från cdn.byggtjeneste.no, nobb.no (bara sidor som går att läsa utan att godkänna villkor; inga cookies sätts, inget villkor godkänns automatiskt) och jotul.com/intl.jotul.com (installations- och monteringsanvisningar). Robots kontrolleras per host, 2 s mellan anrop, PDF-magic kontrolleras, cache under inbox/dop/nobb/ och inbox/dop/jotul/.
- Webbsökning får användas för att hitta NOBB-GUID och anvisningar; varje källa skrivs i manifestet.
- Inget befintligt test ändras, tas bort eller skippas; nya tester i nya filer. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga på main (bara skript, test, docs, inbox är gitignored). Avsluta utan frågor.

## JV — baslinje
git switch main, git pull --ff-only, HEAD = origin/main. output/ko/212/KLAR ska finnas. Ospårade filer: redovisa och fortsätt. SELECT: Jøtul-eldstäder (verifierade) utan rokror_diameter_mm, gruppera per serie (F 100, F 105, F 162, F 163, F 200, F 305, F 361, F 371, F 400, F 500, F 520, F 600 osv.). Skriv BASLINJE.

## JW — manifest och hämtning
- Utöka inbox/dop/jotul/nobb_dokument.csv med ett dokument per serie där en anvisning hittas (kolumner som i 212 plus kalla_url och hittad_via). Kör scripts/hamta_rokror_nobb.py (utöka skriptet om jotul.com-PDF:er kräver det; bara torrkörning, ingen skrivflagga finns).
- Varje värde kräver källrad ordagrant ur dokumentet (t.ex. 'Røykrørsdimensjon: Ø 150 mm', 'Flue outlet ... 150 mm'). Ytterdiameter på stosen räknas INTE som rökrörsdiameter (Max 2026-10-19).
Nyckelord: manifest.

## JX — provlista
inbox/dop/rokror_215.csv (samma kolumner som rokror_212.csv): FORSLAG bara när varianten står i dokumentets titel eller typlista, OSAKER när bara serien matchar, SAKNAS annars. Flagga utanfor_80_250 och serie_konflikt. Fem stickprov med källrad. docs/ref/rokror_dop_tackning.md: avsnitt 'Jøtul resten (session 215)' med tabell FORSLAG/OSAKER/SAKNAS per serie. Nya tester i tests/test_hamta_rokror_215.py (mockad HTTP).
Nyckelord: rokror_215.csv.

## JY — avslut
Hela sviten; ett test som faller körs en gång till för sig; går det: AVVIKELSE (instabilt), annars redovisa. Commit med STATUS.md i SAMMA commit ('## ⏳ Session 215 ...' överst, 'Senast uppdaterad: 2026-10-20 (session 215)'); test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 215 --bas <HEAD från JV> --inga-arkiv sist; rapporten även till output/korningar/215/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
