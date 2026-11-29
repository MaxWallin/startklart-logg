# Session 647 — Steg 1: rutan Vald byggnad visar bara byggnadstyp + byggnadsarea, och kortare BYA-text (Max godkant: a-bya-1 2026-11-25 17:48, amwwedral 2026-11-26 19:05 'ja, bara det, spara till nasta deploy'). Pa main, ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BBK, BBL, BBM, exakt de och inga andra.

## BBK — andring
1. BYA-hjalptexten (element eld-sel-bya-hint i eldstadsflodet OCH sbc-bya-hint i solcellsflodet, static/index.html och ev. static/js/*.js som satter texten) blir ordagrant: 'Byggnadsarea (BYA) är husets yta på marken. Den kan skilja sig något från boarean.' Ingen omnamning av Lantmateriet, byggnadsregister eller kartpolygon.
2. Rutan 'Vald byggnad' i steg 1 efter sok (omradet kring eld-steg1-efter-sok, se static/index.html och static/js/eldstad.js) visar EN rad: '<byggnadstyp> · <BYA> m² byggnadsarea' (t.ex. 'Villa/småhus · 142 m² byggnadsarea'), byggnadstyp och area som i dag ur kartdata. Tas bort ur rutan: forklaringen om boarea, raden 'Närmaste bostadshus på annan fastighet: ca X m' och texten 'Hämtat automatiskt från Lantmäteriet'. Avstandet till narmaste bostadshus beraknas och skickas till servern som i dag (handlingarna oforandrade) - det visas bara inte.
3. Ingen annan text, inget flode, inga regler andras. Om cacheversionen i static/index.html anvands for andrade JS-filer: hoj den enligt befintligt monster (se tests/test_cacheversion_519.py).
Nyckelord: byggnadsarea.

## BBL — tester
1. Ny tests/test_vald_byggnad_647.py: index.html/JS innehaller den nya BYA-texten ordagrant pa bada stallena och inte 'byggnadsregister', 'kartpolygonen' eller 'Hämtat automatiskt från Lantmäteriet'.
2. Kor riktat: den nya filen + alla tests/*.py som innehaller 'bya-hint', 'Närmaste bostadshus', 'Hämtat automatiskt' eller 'Vald byggnad' (grep -l) + tests/test_cacheversion_519.py. Fallerar ett BEFINTLIGT test for att det kraver den gamla texten eller raden: andra INTE testet, STOPP for commit, redovisa testnamn och rad.
3. Hela sviten EXAKT EN GANG (bash scripts/svit.sh 647). Krav: failed == 0 eller bara kanda instabila (362, 475, 463, 355) grona vid seriell omkorning.
4. Skarmbild av steg 1 efter vald byggnad (lokal server, MEJL_TRANSPORT=mock, Playwright, mobilbredd 390 px) till output/korningar/647/steg1.png; las med Read och beskriv.
Nyckelord: passed.

## BBM — avslut
Commit pa main med 647 i meddelandet, push. git status ren. Rapport output/korningar/647/rapport.md med git show --stat --format= for commiten.
Nyckelord: SAMLAT.
