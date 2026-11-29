# Session 163 — Varning i steg 3 när eldstaden står nära ytterväggen. Ny funktion godkänd av Max i chatten 2026-10-16 10:55 (placering och text, sista meningen struken 11:00). Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna BV, BW, BX, BY, BZ, exakt de och inga andra.

## Regler
- Läs CLAUDE.md, STATUS.md och relevanta docs/ref först (planritning, eldstadsregistret, DoP). All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop.
- Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. kundguide_layout.py och data/byggr/*.json ändras inte. Registret i DB ändras inte (mot Neon bara SELECT).
- Inget befintligt test får ändras till ny förväntan, tas bort eller skippas. Montörsflödet (KUNDFLODE=0) oförändrat: varningen visas bara när KUNDFLODE=1. PDF:erna (planritningen m.fl.) ändras inte. Inga riktiga mejl, ingen deploy, inga kommandon mot servern.
- Varje fallet kommando med tid i rapporten. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. En skärmbild är bevis först när du öppnat den med Read och beskrivit den. Påstå inget om DoP-värden som inte står i registret.
- Commit och push utan fråga. Avsluta efter rapporten, utan frågor.

## Beslut av Max (gäller)
- Varningen visas bara i steg 3 (planritningen), som en gul ruta medan kunden placerar eldstaden. Den stoppar inte kunden. Inget ändras i PDF:erna.
- Exakt text (X = uppmätt avstånd i cm avrundat till närmaste 5, Y = tillverkarens minsta avstånd i cm): 'Eldstaden står X cm från ytterväggen. Är väggen av brännbart material kräver tillverkaren minst Y cm.'
- Innerväggar är okända; bara ytterväggen (byggnadens kontur i planritningen) räknas.

## BV — baslinje och kartläggning
Baslinje enligt CLAUDE.md. Visa (fil:rad) var steg 3 ritar byggnaden och eldstaden och var placeringen sparas. Visa vilka fält i eldstadsregistret som anger avstånd till brännbart material (sida, bak, fram eller motsvarande) och hur många produkter som har värde i varje fält (SELECT). Visa för Contura i8 värdena och källan (DoP-utgåva).

## BW — avståndsberäkning
Funktion (Python i startklart/rules/ eller JS i static/js/, välj den som redan har geometrin, motivera) som räknar kortaste avståndet från eldstadens kontur till ytterväggen i cm. Y väljs så: väggen bakom eldstaden → bak-värdet; väggen vid sidan → sid-värdet; går riktningen inte att avgöra → det större av sid- och bak-värdet. Saknas värde i registret: ingen varning. Enhetstester med minst fem fall (nära bak, nära sida, långt ifrån, värde saknas, hörn).

## BX — gul ruta i steg 3
Rutan visas och uppdateras direkt när eldstaden flyttas, försvinner när avståndet räcker. Exakt text enligt Max beslut, med X och Y insatta. Texten läggs där övriga texter i steg 3 ligger (inte hårdkodad i flera filer). Bara KUNDFLODE=1. Skärmbilder steg3_nara.png och steg3_langt.png för 0160 med Contura i8, öppna och beskriv.

## BY — tester i webbläsaren
Playwright-test: flytta eldstaden nära ytterväggen → rutan syns med rätt X och Y; flytta bort → rutan borta; KUNDFLODE=0 → ingen ruta. Commit 'feat(session163): varning nara yttervagg i steg 3'.

## BZ — svit och avslut
Hela sviten mot standardserver (tidigare 2181 passed 1 skipped). STATUS.md session 163 överst enligt dokumentreglerna, commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py, python3 scripts/spegla_docs.py, bash scripts/server.sh status (stoppad). Sist: python3 scripts/granska.py --session 163 --bas c093b3f. Skriv därefter rapporten.
