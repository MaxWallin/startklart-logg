# Session 383 — Presentationsbilder till motet 2026-11-05 fran LOKAL server pa main (kod = produktion 259b753 + docs): steg 1-3 och sista sidan i eldstadsflodet (kundflodet, fem steg, inget A), planritningens och situationsplanens PDF ur zip. Ingen kod andras, inget mot produktion. Skal: Max ar inte hemma och kan inte starta om Macen (Chrome mot internet ur funktion efter sviten i 381; localhost fungerar).

Las om den har filen efter varje kontextsammanfattning. Rapportera under IB, IC, ID, exakt de och inga andra.

## Regler
- Las CLAUDE.md, STATUS.md, docs/ref/ko.md, output/korningar/378/rapport.md och output/korningar/376/rapport.md (hur lokala skarmbilder togs) forst. All korning via bash scripts/k.sh. Ra utdata under varje beteckning.
- Ingen kod andras, inga tester andras. Bara STATUS.md och docs/ under ID. Egna hjalpskript under output/pres_383/ (committas inte, ligger under output/).
- Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop, KUNDFLODE=1. Inget mot produktion (ingen startklart.ai, ingen ssh). Mot Neon bara SELECT. Inga mejl. Ingen testsvit.
- Playwright channel='chrome' mot http://127.0.0.1 (lokalt). Nas unpkg.com inte: mocka Leaflet som tidigare sessioner och skriv det i rapporten (kartan i steg 1 blir da gra; det ar kant, inte fel).
- Ingen pilotkod i bild. Bilder 1440x900 deviceScaleFactor 2 (dator) och 390x844 (iPhone).
- En bild ar bevis forst nar du oppnat den med Read och beskrivit den. Beskriv allt, aven det som ser fel ut (en bokstav A, fyra steg, overlapp, avklippt text, eldstad utanfor huset). PDF-bilder ENDAST ur zip fran lokala /api/generate/eldstad genom UI-flodet, aldrig direktskript.
- Fel: redovisa och foresla, ratta inte. Status OK bara nar det provats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE.
- Anvand aldrig ScheduleWakeup, Monitor eller run_in_background; avsluta aldrig turen medan nagot kor. Dod aldrig processer utanfor Playwrights egen Chromium. Commit och push av docs utan fraga. Avsluta utan fragor.

## IB — forkontroll
Baslinje enligt CLAUDE.md (python3 scripts/baslinje.py --head <HEAD>). git switch main, git pull --ff-only, HEAD = origin/main = 5d78f100453546a8eea9ec8df47acd2d7c49d714 (visa alla 40 tecken). Starta lokal server (KUNDFLODE=1), GET /health = 200. Skriv BASLINJE.
Nyckelord: BASLINJE.

## IC — bilder
Eldstadsflodet Taby 0160 LAHÄLL 12:9, Contura (forsta verifierade modellen i listan), befintlig rokkanal, sadeltak standardvarden. Filer i output/pres_383/:
1. pres_steg1_dator.png: stegmataren med fem steg (Fastighet, Uppgifter, Planritning, Fasad, Handlingar), vald fastighet.
2. pres_steg2_dator.png: steg 2 utan sektionen Fastighet.
3. pres_steg3_dator.png: eldstaden mitt i rummet, inzoomat, flamman pa eldstaden, markerat omrade UTAN bokstav A, tva pilar med etiketter, fragan 'Finns det en innervägg inom det markerade området?'.
4. pres_steg3_innervagg_dator.png: Ja + Framför -> pil '< 1 m' till innerväggen.
5. pres_steg4_fasad_dator.png: fasadsteget med ritningen.
6. pres_sista_sidan_dator.png: sista sidan med handlingarna (efter generering).
7. pres_steg3_iphone.png (390x844): samma som 3.
8. Ur zip fran samma flode (PyMuPDF, 200 dpi, forsta sidan): pres_planritning.png, pres_situationsplan.png (inga roda trianglar), pres_fasadritning.png.
Stoppa servern efterat. Oppna alla bilder med Read och beskriv dem.
Nyckelord: pres_383.

## ID — avslut
STATUS.md: '## Session 383 (2026-11-04) — Presentationsbilder lokalt' overst (kort), 'Senast uppdaterad: 2026-11-04 (session 383)', under 20000 byte, test_docs_storlek passerar. Commit 'docs: presentationsbilder lokalt (session 383)' + push main. python3 scripts/kontrollera_integritet.py, python3 scripts/spegla_docs.py, bash scripts/server.sh status (stoppad). Sist: python3 scripts/granska.py --session 383 --bas <HEAD fran IB, alla 40 tecken kopierade>. Skriv darefter rapporten.
Nyckelord: granska.
