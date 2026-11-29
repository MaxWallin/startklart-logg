# Session 320 — Rättning efter 319: stavning i planritningens avståndsrad, tecken nere till vänster, synligare områden A/B/C på mobil. Dagtid på main. Ingen deploy.

Claude granskade 319 (output/e2e_319/0117_mitt_rum/). Tre fel inom godkänd riktning (Max 2026-10-29):
1. Planritningens textrad skriver 'innervagg' och 'ingen vagg inom 1 m' utan å/ä. Ska vara 'innervägg', 'ingen vägg inom 1 m' (alla varianter: ytterväggar, material). Källkoden i ren ASCII med unicode-escapes. Även andra nya texter från 319 (JS och Python) granskas för saknade å/ä/ö.
2. Planritningens PNG/PDF har ett lösryckt tecken (ruta med bock) nere till vänster vid y = -2,5 (0117_mitt_rum/planritning_inomhus.png). Hitta orsaken (troligen en text med tecken som typsnittet saknar) och ta bort/rätta.
3. Områdena A/B/C syns knappt i steg 3 på iPhone (390 px): byggnaden ritas liten. Gör områdena tydliga utan zoom (Max: ingen zoom): fylld färg med högre täckning, bokstaven minst 14 px på skärmen oavsett skala, och en tunn kontur. Eldstadens symbol minst 18 px. Inget annat i layouten ändras.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under AF, AG, AH, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md och output/korningar/319/rapport.md först. All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i Python/JS med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Inget befintligt test ändras, tas bort eller skippas, inte heller 319:s tester; nya tester i nya filer. HELA SVITEN KÖRS INTE. Använd aldrig ScheduleWakeup eller Monitor; avsluta ALDRIG turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Montörsflödet (KUNDFLODE=0), rivningen, kundguide_layout.py och data/byggr orörda. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga på main. Avsluta utan frågor.

## AF — baslinje och rättning
git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Rätta punkt 1-3. Nya tester i tests/test_rattning_320.py: textraden innehåller 'innervägg' och 'ingen vägg inom 1 m' och ingen förekomst av 'vagg ' utan ä; PDF-texten (PyMuPDF) saknar tecknet från punkt 2; på 390 px är områdesbokstavens renderade höjd >= 14 px och eldstadens >= 18 px (Playwright boundingBox). Skriv BASLINJE.
Nyckelord: BASLINJE.

## AG — bevis
Lokal server. Kör om scripts/e2e_319.py (eller kopia scripts/e2e_320.py) till output/e2e_320/ för 0117 mitt_rum och 0160 horn_tva. Berörda tester: test_rattning_320.py, test_placering_zoner_319.py, test_placering_zoner_ui_319.py, test_planritning_rum_316.py, test_planritning_rum_ui_316.py, test_steg3_nara_yttervagg.py, test_skala_pdf.py + test_docs_storlek. Mål 0 fel.
Nyckelord: e2e_320.

## AH — avslut
Commit med STATUS.md i SAMMA commit ('## Session 320 (2026-10-29) — Rättning efter 319' överst, 'Senast uppdaterad: 2026-10-29 (session 320)'); STATUS.md under 20000 byte; test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 320 --bas <HEAD från AF> sist; rapporten även till output/korningar/320/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
