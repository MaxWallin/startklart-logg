# Session 232 — Rökrörsdiameter för de 40 Jøtul utan källa ur documents.jotulgroup.com (ingen skrivning). Godkänd av Max i chatten 2026-10-20.

Max 2026-10-20 21:10 (att göra efter 22:00): Jøtuls manualer finns på documents.jotulgroup.com, t.ex. https://documents.jotulgroup.com/documents/B30059881/documents/3151900968/MANUAL_F_100_ECO.2_P00_UK_FR_ES_IT_NL_DE_EN16510.pdf (spårningsparametrar efter '?' tas bort). Hämta manualer för de Jøtul-rader som har status SAKNAS i inbox/dop/rokror_218.csv (40 st: F 100 ECO, F 105, F 130, F 164-F 167, F 170 Zensoric, F 200 V2, F 405, F 500 ECO, F 520, F 620, I 320 FRL) och läs ut rökrörsdimensionen. Bara läsning: ingen skrivning till Neon (bara SELECT), ingen deploy, inga mejl, inga kommandon mot servern. Inläsning i registret är ett separat beslut av Max.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under MS, MT, MU, MV, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md, docs/ref/rokror_dop_tackning.md och scripts/hamta_rokror_nobb.py (med 217:s regler) först. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Hosts: documents.jotulgroup.com och jotul.com (+ intl.jotul.com), inga andra; robots kontrolleras, minst 2 s mellan anrop, högst 80 anrop totalt, PDF-magic kontrolleras, cache under inbox/dop/jotul/. Webbsökning får användas för att hitta dokumentlänkar; ingen inloggning, inga formulär, inga villkor godkänns. Blockeras hämtningen (captcha, 403): STOPP i MT, redovisa, kringgå inte. Inget befintligt test ändras, tas bort eller skippas; nya tester i nya filer. Testsviten (ca 35 min) körs i EN process av verktyget Monitor: 'bash scripts/k.sh python3 -m pytest tests/ -q 2>&1 | tee output/korningar/232/pytest.log' (timeout 3600000); använd ALDRIG ScheduleWakeup och dela inte upp sviten. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga på main. Avsluta utan frågor.

## MS — baslinje
Kräv output/ko/231/KLAR (annars STOPP, bara MV). git switch main, git pull --ff-only, HEAD = origin/main (visa). Opushade commits som inte är sessionens egna: STOPP. Visa antal SAKNAS per serie i inbox/dop/rokror_218.csv och SELECT att de 40 fortfarande saknar rokror_diameter_mm. Skriv BASLINJE.

## MT — hämtning
Hämta Max länk (utan spårningsparametrar) och visa att det är en PDF. Hitta motsvarande manualer för övriga serier (samma dokumentarkiv, webbsökning efter 'site:documents.jotulgroup.com <modell>' eller länkar från jotul.com produktsidor). Manifest inbox/dop/jotul/jotulgroup_dokument.csv (serie, url, hittad_via, sha256). Logga varje anrop (tid, URL, status) i output/korningar/232/anrop.txt.
Nyckelord: jotulgroup.

## MU — provlista
Kör scripts/hamta_rokror_nobb.py (utöka för de nya dokumenten om det behövs; ingen skrivflagga) med 217:s regler (källrad med mm-värde ordagrant, variant i dokumentets titel eller typlista, annars OSAKER med flaggan variant_ej_i_dokument; ytterdiameter på stosen räknas inte) → inbox/dop/rokror_232.csv (samma kolumner som rokror_217.csv, bara de 40 raderna). Visa FORSLAG/OSAKER/SAKNAS per serie och fem stickprov med källrad ordagrant. docs/ref/rokror_dop_tackning.md: avsnitt 'Jøtul via documents.jotulgroup.com (session 232)'. Nya tester tests/test_rokror_jotulgroup_232.py (mockad HTTP).
Nyckelord: rokror_232.csv.

## MV — avslut
Hela sviten enligt Regler; ett test som faller körs en gång till för sig; går det: AVVIKELSE (instabilt). Commit med STATUS.md i SAMMA commit ('## ⏳ Session 232 ...' överst, 'Senast uppdaterad: 2026-10-20 (session 232)'); STATUS.md under 20000 byte (flytta äldsta sessionen till arkivet); test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 232 --bas <HEAD från MS> --inga-arkiv sist; rapporten även till output/korningar/232/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
