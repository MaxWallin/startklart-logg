# Session 322 — Stavning i planritningens avståndsrad: 'innervägg' och 'vägg'. Natt på grenen natt/2026-10-29 (efter 321). Ingen deploy.

Max 2026-10-29 kväll: tests/test_placering_zoner_319.py rad 84-85 får ändras (Godkänns). 320 stannade på punkt 1 (output/korningar/320/rapport.md).

Läs om den här filen efter varje kontextsammanfattning. Rapportera under AL, AM, exakt de och inga andra.

## Tillåtna teständringar (Max Godkänns 2026-10-29)
Bara tests/test_placering_zoner_319.py rad 84-85: 'innervagg ca 30 cm' -> 'innervägg ca 30 cm' och 'ingen vagg inom 1 m' -> 'ingen vägg inom 1 m' (skrivet med unicode-escapes eller som de redan skrivs i filen). Inget annat i någon testfil.

## Regler
Läs CLAUDE.md och STATUS.md först. Kräv output/ko/321/KLAR. git fetch; git switch natt/2026-10-29 (finns den inte på origin: git switch main, git pull --ff-only, git switch -c natt/2026-10-29); push bara grenen, aldrig main. All körning via bash scripts/k.sh. Ren ASCII i Python/JS med unicode-escapes, enkla citattecken, inga kommentarer i try/except. HELA SVITEN KÖRS INTE. Använd aldrig ScheduleWakeup eller Monitor. Döda aldrig processer utanför Playwrights egen Chromium. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Status OK bara när det prövats, exakt 'Status: OK'. Commit och push av grenen utan fråga. Avsluta utan frågor. Starta inget efter 05:00 svensk tid.

## AL — rättning
Baslinje (grenläge). I startklart/rules/placering_zoner.py och/eller startklart/generators/planritning_inomhus.py (där textraden byggs): alla 'vagg' i användartext -> 'vägg' (innervägg, yttervägg, ingen vägg inom 1 m). Ändra de två testraderna enligt ovan. Nytt test i tests/test_stavning_322.py: textraden för tre fall innehåller inget ord 'vagg' utan ä och PDF-texten (PyMuPDF) innehåller 'innervägg'. Berörda tester: test_stavning_322.py, test_placering_zoner_319.py, test_placering_zoner_ui_319.py, test_rattning_320.py, test_planritning_rum_316.py + test_docs_storlek. Mål 0 fel. Skriv BASLINJE.
Nyckelord: BASLINJE.

## AM — avslut
STATUS.md: '## Session 322 (2026-10-29) — Stavning innervägg' överst, 'Senast uppdaterad: 2026-10-29 (session 322)', under 20000 byte. Commit + push av grenen. Lägg till ett stycke om 322 i output/natt/2026-10-29.md (redo att slå ihop ja/nej). spegla_docs.py. Servern stoppad. granska.py --session 322 --bas <HEAD vid start> sist; rapporten även till output/korningar/322/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
