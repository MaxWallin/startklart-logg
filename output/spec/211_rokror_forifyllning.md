# Session 211 — Steg C: förifyll rökrörsdiametern i steg 2 när registret har värdet

Max beslut 2026-10-19: rökrörsdiametern förifylls med registrets specs.rokror_diameter_mm (källa installationsanvisning, 48 Contura efter session 210) och visas som 'Rökrörsdiameter 150 mm (tillverkarens uppgift)' + Justera. Finns bara stosens ytterdiameter: ingen förifyllning, dagens ledtext behålls (Max 2026-10-19, alternativ a). Finns ingenting: som i dag. Ingen deploy (kräver Max), inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under JD, JE, JF, JG, exakt de och inga andra.

## JD — baslinje
git switch main, git pull --ff-only, ren arbetskatalog, HEAD = origin/main; output/ko/210/KLAR ska finnas och SELECT ska visa 48 produkter med rokror_diameter_mm (annars STOPP). python3 scripts/baslinje.py --head <HEAD>. Visa med grep var modellsvaret byggs (routes/produkter.py) och var rökrörsknapparna 100/150/200/Annat och ledtexten för stos_ytterdiameter_mm finns (static/js/eldstad.js, static/index.html). Skriv BASLINJE.

## JE — förifyllning
- Modellsvaret får rokror_diameter_mm (och dess källa) när den finns.
- När en modell med rokror_diameter_mm väljs: knappen förväljs (100/150/200 vid exakt värde, annars 'Annat' med värdet), och fältet visas som rad 'Rökrörsdiameter 150 mm (tillverkarens uppgift)' med länken 'Justera' som visar knapparna (samma mönster som fasadstegets standardvärden med Justera). Användarens eget val vinner alltid. Byte till modell utan värde återställer dagens beteende.
- Modell med bara stos_ytterdiameter_mm: oförändrat (ledtexten som i dag, ingen förifyllning). Montörsflödet får samma beteende som kundflödet om fältet finns där.
- POST-data och handlingar: värdet som skickas är det som står i fältet (ingen ny logik i handlingarna).
- Unicode-escape för å/ä/ö i JS. Cache-busting uppdateras.
Nyckelord: tillverkarens uppgift.

## JF — tester och skärmbilder
- Ny testfil tests/test_rokror_forifyllning_211.py: API-svar med och utan värdet; Playwright: modell med värdet förväljer 150 och visar raden, Justera visar knapparna och eget val skickas; modell med bara ytterdiameter visar ledtexten och ingen förifyllning; modell utan källa oförändrad. Använd verkliga modeller via SELECT (lista vilka).
- Skärmbilder output/e2e_211/rokror_forifylld.png och rokror_ledtext.png; öppna med Read och beskriv.
Nyckelord: rokror_forifylld.png.

## JG — avslut
- Hela sviten: befintliga gröna + nya, 1 skipped, inga ändrade tester.
- Commit med STATUS.md i SAMMA commit ('## ⏳ Session 211 (2026-10-19) — ... (ej deployad)' överst, 'Senast uppdaterad: 2026-10-19 (session 211)'); test_docs_storlek passerar. Push main.
- spegla_docs.py. Servern stoppad. granska.py --session 211 --bas <HEAD från JD> --inga-arkiv sist; rapporten även till output/korningar/211/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
