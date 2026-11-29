# Session 150 — Interaktivt fasadsteg: nytt steg 4 'Fasad' efter Planritning i kundflödet, med förhandsvisning ritad av servern med samma ritmotor som PDF:en. Skiss godkänd av Max 2026-10-14 18:55 (output/mockups/mockup_fasadsteg.png). Körs via kön. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna AP1–AP8, exakt de och inga andra.

## Regler
- Läs CLAUDE.md, STATUS.md, docs/ref/frontend.md (avsnitten om KUNDFLODE och Fasadritning i steg 2), docs/ref/fasadritning_utredning.md (Ritmotor), docs/ref/kommuner_byggr.md och docs/ref/tester.md först. Hitta filer med grep. Öppna skissen /Users/max/StartKlart/output/mockups/mockup_fasadsteg.png med Read och följ den.
- Python: ren ASCII i källkoden, unicode-escapes för å, ä, ö, enkla citattecken, inga kommentarer i try/except. HTML i UTF-8. JS: enkla citattecken. Högst 60 rader per Write eller Edit.
- All körning via bash scripts/k.sh, även git. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Rå utdata under varje beteckning, ordagrant ur logs/k.log.
- Gäller bara KUNDFLODE=1. Montörsflödet (KUNDFLODE=0) oförändrat: fyra steg, inga fasadfält i steg 2 utöver dagens uppladdning. kundguide_layout.py och data/byggr/*.json ändras inte.
- Fälten och värdena som skickas till /api/generate/eldstad ändras INTE (takform, vagghojd_m, taklutning_grader, nockhojd_m, skorsten_over_nock_m). Rita_fasadritning ändras inte i sak; förhandsvisningen ska anropa samma funktion med samma indata som PDF:en.
- Gränserna för reglagen hämtas ur serverns validering (_validera_fasad_falt eller motsvarande), inte nya siffror. Visa dem i rapporten med fil:rad.
- Inga externa anrop (Lantmäteriet m.fl.) per reglagerörelse: byggnadens polygon och eldstadens placering som redan finns efter steg 3 återanvänds (skickas med eller cachas per körning). Visa i rapporten hur.
- Befintliga tester får bara ändras där de väljer fasadfälten på sidan (selektorer/klick, eller att fälten nu ligger i steg 4). Förväntade värden hos servern eller i handlingarna får inte ändras. Varje ändrat test listas med före/efter-rad och skäl. Inget test tas bort eller skippas.
- Ingen text om BBR eller andra regler i gränssnittet (skissens 'Minst 1,0 m enligt BBR' tas inte med; Max beslutar om en sådan text).
- Inga riktiga mejl, ingen deploy, ingenting mot produktion, mot Neon bara SELECT. Installera ingenting. Delvis gjort = AVVIKELSE. Status OK bara när det prövats, exakt 'Status: OK'. Commit och push utan fråga, avsluta utan frågor.

## AP1 — baslinje
Baslinje enligt CLAUDE.md (python3 scripts/baslinje.py --head <HEAD>; BASLINJE OK, annars STOPP). git status, git log --oneline -3.

## AP2 — kartläggning
Visa med grep: #eld-fasad-sec och dess fält i static/index.html, eldUpdateRokkanal och submit-vägen i static/js/eldstad.js, stegmätaren (4 steg), hur steg 3 håller byggnadens polygon och placement_x/placement_y, och var /api/generate/eldstad anropar rita_fasadritning (fil:rad). Ingen ändring i AP2.

## AP3 — förhandsvisning i servern
Ny route POST /api/eldstad/fasad_forhandsvisning som tar samma fasadfält plus det som behövs för polygon och skorstenspunkt (samma härledning som i /api/generate/eldstad, gemensam hjälpfunktion, ingen kopia). Svarar med bilden (PNG eller SVG, välj det som rita_fasadritning redan kan ge billigast) och meta (nockhöjd, skorstenens topphöjd, skorstenens avstånd till fasad A om det finns i meta). Ogiltiga värden ger 400 med samma svenska text som generate. Svarstid lokalt mäts (median av 10 anrop) och redovisas; mål under 0,5 s.

## AP4 — steg 4 'Fasad' i kundflödet
När KUNDFLODE=1 och fasadritning krävs eller är valfri: stegmätaren får fem steg Fastighet, Uppgifter, Planritning, Fasad, Handlingar. #eld-fasad-sec flyttas från steg 2 till det nya steget (samma id:n, så submit-vägen fungerar). Layout enligt skissen: vänster kort 'Fasadritning' med takformskorten, vägghöjd som reglage + sifferfält, val 'Jag vet taklutningen'/'Jag vet nockhöjden' med reglage, skorstenens höjd över nock med minus/plus (förifyllt 1,0), en grön ruta 'Skorstenen står där du placerade eldstaden' med rum och våning ur steg 3, och länken 'Jag har en egen fasadritning' (visar uppladdningen, då skickas inte fälten och förhandsvisningen döljs). Höger kort 'Förhandsvisning' med ledtexten 'Samma ritning som hamnar i din PDF.' och statusen 'Uppdaterad'. Ändring av ett värde ritar om efter 300 ms debounce; bara det senaste svaret visas. Fel från servern visas vid fältet. Krävs ingen fasadritning: inget steg 4, fyra steg som i dag. Mobil 390 px: förhandsvisningen under fälten, inget sidledes rullande. Takformskort är förvalt Sadeltak först när kunden öppnar steget (inget förval i steg 2 behövs längre).

## AP5 — samma ritning
Test: för samma indata ger förhandsvisningen och fasadritningen i zip samma meta (nockhöjd, skorstenens topp, fasadlängder). Test: KUNDFLODE=0 visar fyra steg och inget #eld-fasad-sec i steg 2 eller 4. Test: route ger 400 vid vägghöjd utanför gränsen. Playwright: reglaget ändrar värdet och en ny förhandsvisning hämtas (fånga anropet med page.route).

## AP6 — riktig körning i webbläsaren
Starta servern med KUNDFLODE=1. Skript scripts/e2e_150.py (förlaga e2e_135.py/e2e_145.py, --bas http://localhost:8000, inga mejl) för 0160 LAHÄLL 12:9 (sadeltak, vägg 2,6, lutning 27, 1,0) och 0188 MARUM 8:32 (pulpettak, vägg 3,0, nockhöjd 4,2). Spara i output/e2e_150/<kod>/: steg4_1280.png och steg4_390.png (sidhuvudet icke-fast), steg4_efter_reglage.png efter att vägghöjden ändrats till 3,2, forhandsvisning_tider.txt, resultatsida.png, zip.txt och fasadritningen ur zip. Öppna bilderna med Read och beskriv dem mot skissen. Visa zip.txt. Upprepa steg 1–3 med KUNDFLODE=0 för 0160 och spara stegmatare_montor.png (fyra steg). Stoppa servern.

## AP7 — svit och dokument
Servern i standardmiljö. pytest-slutrad (inget fel, högst 1 skipped, tiden syns), grep -c efter 'ANVAND INTE PRODUKTIONS-DB UNDER TESTER' i logs/k.log, python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py. Stoppa servern. Dokument enligt Dokumentregler: CLAUDE.md (ny route), STATUS.md (session 150 överst), docs/ref/frontend.md (steg 4), docs/ref/tester.md.

## AP8 — commits och avslut
Commit 1 'feat(session150): interaktivt fasadsteg', commit 2 'docs: uppdatera CLAUDE.md och STATUS.md', push. git status --short. python3 scripts/spegla_docs.py. bash scripts/server.sh status (stoppad). git rev-parse HEAD origin/main. Sist av alla kommandon: python3 scripts/granska.py --session 150 --bas <HEAD före sessionen>. Skriv därefter rapporten, med ett avsnitt Förslag. Ingen deploy.
