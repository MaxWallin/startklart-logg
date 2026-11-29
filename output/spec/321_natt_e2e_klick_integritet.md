# Session 321 — Natt (gren natt/2026-10-29): e2e_prod-skriptets klick i 0115/0117 + kontrollera_integritet känd rest. Ingen deploy, ingen produktkod.

Backlog prio 2-3 natt (2026-10-25/26/29). Läs om den här filen efter varje kontextsammanfattning. Rapportera under AI, AJ, AK, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md och docs/ref/ko.md först. Arbeta ALLTID på grenen natt/2026-10-29: git switch main, git pull --ff-only, git switch -c natt/2026-10-29; push bara grenen, aldrig main. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Inget befintligt test ändras, tas bort eller skippas; nya tester i nya filer. HELA SVITEN KÖRS INTE. Ingen kod under startklart/ eller static/ ändras. Inga anrop mot produktionen (startklart.ai) och ingen ssh; e2e-skriptet provas BARA mot lokal server (bash scripts/k.sh bash scripts/server.sh start). Använd aldrig ScheduleWakeup eller Monitor. Döda aldrig processer utanför Playwrights egen Chromium. Ingen deploy, inga mejl, mot Neon bara SELECT. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push av grenen utan fråga. Avsluta utan frågor. Starta inget efter 05:00 svensk tid.

## AI — e2e-klick
Baslinje (grenläge). scripts/e2e_prod.py (och omslaget output/e2e_prod_317/kor.py om det behövs): klicket i planritningen landar utanför byggnaden för 0115 och 0117 (förhandsvisning saknas sedan 301). Klicka i den inre polygonens representativa punkt (shapely representative_point eller motsvarande i JS via sidans egna funktioner, t.ex. eldSnapTillInre), inte i canvasens mitt. Prova mot LOKAL server för alla fem kommuner (0115, 0117, 0160, 0162, 0188): 'forhandsvisning: ok' för alla fem. Resultat i output/e2e_321/. Skriv BASLINJE.
Nyckelord: BASLINJE.

## AJ — kontrollera_integritet
scripts/kontrollera_integritet.py rapporterar 1 känt FEL: 48 Contura med bara utvändigt stosmått (endast_ytterdiameter) — godkänt av Max 2026-10-26 (förifyllt 150 mm). Gör det till en känd rest (INFO/KAND, inte FEL) bara för exakt de produkterna/den regeln; andra fel ska fortfarande ge FEL. Nytt test i tests/test_integritet_kand_321.py. Kör scriptet (bara SELECT mot Neon) och visa utdata.
Nyckelord: kontrollera_integritet.

## AK — avslut
Berörda tester: tests/test_integritet_kand_321.py + test_docs_storlek. STATUS.md: '## Session 321 (2026-10-29) — Natt: e2e-klick 0115/0117, integritet känd rest' överst, 'Senast uppdaterad: 2026-10-29 (session 321)', under 20000 byte. Commit + push av grenen natt/2026-10-29. Skriv output/natt/2026-10-29.md: vad som kördes, resultat, redo att slå ihop ja/nej. spegla_docs.py. Servern stoppad. granska.py --session 321 --bas <main-HEAD> sist; rapporten även till output/korningar/321/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
