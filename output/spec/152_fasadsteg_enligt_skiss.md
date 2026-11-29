# Session 152 — Fasadsteget enligt skissen: bredare layout, läsbar förhandsvisning, reglage, större takformskort, överlapp rättat. Rättning av session 150 mot skissen som Max godkände 2026-10-14 18:55 (output/mockups/mockup_fasadsteg.png). Körs via kön. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna AR1–AR7, exakt de och inga andra.

## Bakgrund (granskning av 150 i chatten)
output/e2e_150/0160/steg4_1280.png jämfört med skissen: (1) steg 4 ligger i sidans smala spalt (ca 630 px), skissen använder full bredd med fältkortet till vänster och en stor förhandsvisning till höger; (2) förhandsvisningen är hela A4-sidan i frimärksstorlek, mått och texter går inte att läsa; skissen visar fasaderna stora; (3) reglage saknas (spec 150 AP4 krävde reglage + sifferfält; rapporten skrev ändå Status OK); skorstenens höjd saknar minus/plus; (4) takformskorten är små (bilden ca 56x36 px); (5) i tests/test_fasad_steg2.py byttes p.locator(...).click() mot p.evaluate(...) för att Platt tak-kortet överlappades av en annan del av sidan på 1280 px. Det är ett fel i sidan, inte i testet.

## Regler
- Läs CLAUDE.md, STATUS.md, docs/ref/frontend.md (steg 4 från session 150) och docs/ref/tester.md först. Öppna skissen och output/e2e_150/0160/steg4_1280.png med Read.
- Bara KUNDFLODE=1 och bara steg 4. Fälten och värdena till /api/generate/eldstad oförändrade. PDF:en (rita_fasadritning) oförändrad.
- Reglagens gränser är serverns (_validera_fasad_falt: vägg 2,0–8,0, lutning 0–60, nock högst 15,0 och över vägghöjden, skorsten 0,3–3,0). Inga egna siffror. Ingen text om BBR.
- tests/test_fasad_steg2.py test_platt_tak_doljer_lutning_och_nock återställs till sin ursprungliga rad före session 150 (p.locator(...).click()) och ska passera. Inga andra befintliga tester ändras, tas bort eller skippas.
- Python: ren ASCII, enkla citattecken, inga kommentarer i try/except. HTML UTF-8. JS enkla citattecken. Högst 60 rader per Write eller Edit. All körning via bash scripts/k.sh.
- Inga riktiga mejl, ingen deploy, ingenting mot produktion, mot Neon bara SELECT. Delvis gjort = AVVIKELSE. Status OK bara när det prövats och syns i bilden, exakt 'Status: OK'. Commit och push utan fråga, avsluta utan frågor.

## AR1 — baslinje
Baslinje enligt CLAUDE.md. git status, git log --oneline -3.

## AR2 — layout
Från 1024 px bredd: steg 4 bryter ut ur den smala spalten och använder upp till 1200 px, fältkortet ca 40 procent till vänster och förhandsvisningen ca 60 procent till höger, som i skissen. Stegmätaren och knapparna Tillbaka/Handlingar följer samma bredd i steg 4. Under 1024 px: en kolumn, förhandsvisningen under fälten, inget sidledes rullande på 390 px. Övriga steg oförändrade.

## AR3 — läsbar förhandsvisning
Förhandsvisningen visar bara de två fasadvyerna och planskissen (inte hela A4-sidan med ram och textruta), ritade av samma funktion med samma indata. Lös det i servern (t.ex. beskärning efter ritningens omslutande ruta ur meta, eller en vy-parameter till ritmotorn som inte ändrar PDF:en). Bilden minst 1000 px bred. På 1280 px ska måttexterna (t.ex. 'Nock 4,82 m') kunna läsas i skärmbilden; visa ett utsnitt i full upplösning i rapporten. PDF:en i zip ska vara byte-identisk med den före sessionen för samma indata (jämför sha256 för 0160 med baslinjen) eller, om ritmotorn stämplar datum, identisk efter pdftotext.

## AR4 — reglage
Vägghöjd, taklutning och nockhöjd får reglage (input type='range') kopplade åt båda hållen till sifferfälten, med min/max ur serverns gränser och steg 0,1 m respektive 1 grad; min- och maxvärdet visas under reglaget som i skissen. Skorstenens höjd över nock får knapparna minus och plus (steg 0,1) runt sifferfältet. Komma som decimaltecken fungerar i sifferfälten. Ändring via reglage ger ny förhandsvisning med samma debounce.

## AR5 — takformskort och överlapp
Takformskorten i steg 4 får bilden minst 100 px bred, fyra i rad från 1024 px, två och två under. Rätta orsaken till att Platt tak-kortet överlappades på 1280 px (visa före/efter med elementFromPoint i kortets mitt). Återställ testet enligt Regler och kör det.

## AR6 — riktig körning
Server med KUNDFLODE=1. Kör scripts/e2e_150.py (utöka vid behov; inget nytt skript) för 0160 och 0188 till output/e2e_152/<kod>/: steg4_1280.png, steg4_1440.png, steg4_390.png, steg4_efter_reglage.png (vägghöjden dragen till 3,2 med reglaget, page.mouse eller fill på range-fältet), forhandsvisning_utsnitt.png (full upplösning, del med måttext), zip.txt och fasadritningen. Öppna bilderna med Read och jämför punkt för punkt mot skissen (layout, reglage, minus/plus, kort, förhandsvisningens storlek). Montörsflödet: stegmatare_montor.png (fyra steg). Stoppa servern.

## AR7 — svit, dokument, avslut
Servern i standardmiljö. pytest-slutrad (inget fel, högst 1 skipped, tiden syns), grep -c efter 'ANVAND INTE PRODUKTIONS-DB UNDER TESTER' i logs/k.log, python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py. Stoppa servern. Dokument enligt Dokumentregler: STATUS.md (session 152 överst), docs/ref/frontend.md, docs/ref/tester.md, CLAUDE.md om något i API:t ändrats. Commit 1 'fix(session152): fasadsteget enligt skissen', commit 2 'docs: uppdatera CLAUDE.md och STATUS.md', push. python3 scripts/spegla_docs.py, bash scripts/server.sh status (stoppad). Sist: python3 scripts/granska.py --session 152 --bas <HEAD före sessionen>. Skriv därefter rapporten, med ett avsnitt Förslag.
