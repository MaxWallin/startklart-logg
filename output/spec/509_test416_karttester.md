# Session 509 — Fore ny deploy (508b): test_rattning_416 till fasadritningens nya format (Max 2026-11-12 'Godkänns') och omkorning av de fallna karttesterna pa nystartad Mac. Pa main. Ingen deploy.

Bakgrund: deploy 508 STOPP i AAP (output/korningar/508/rapport.md): 6 failed i sviten, 5 foll igen vid omkorning. Inget mot servern. Macen ar omstartad efter sviten (sviten tar ner webblasarnas internet).

Las om den har filen efter varje kontextsammanfattning. Rapportera under AAU, AAV, AAW, exakt de och inga andra.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash (absoluta sokvagar eller bash scripts/k.sh bash -c 'cd X && ...'). Ingen git stash/reset/checkout som kastar andringar; aldre commits provas i git worktree (output/wt509), tas bort efterat.
- Tillatna testandringar: BARA tests/test_rattning_416.py, BARA de tva testen test_route_fasadritning_titelruta_har_taby_kommun_exakt_en_gang och test_route_fasadritning_visar_vagghojd_2_7_m (Max 2026-11-12 'Godkänns'): namnrutan finns pa bada bladen -> 'Täby kommun' exakt en gang PER SIDA i 3_Fasadritning.pdf (2 sidor); vagghojden -> 'Takfot 2,70 m' pa blad 1. Testnamnen far behallas eller byta 'exakt_en_gang' till 'en_gang_per_blad' (redovisa). Inget annat mildras.
- Ingen kod andras utom om AAV visar en riktig regression (da: ratta koden, inte testet, och redovisa).
- HELA SVITEN KORS INTE.

## AAU — test_rattning_416
git switch main, git pull --ff-only, HEAD = origin/main (515aed6 eller senare, 40 tecken). Andra de tva testen enligt Regler. Kor tests/test_rattning_416.py + test_fasadritning_tva_blad_501.py + test_docs_storlek. 0 failed.
Nyckelord: per blad.

## AAV — karttester pa nystartad Mac
Kontrollera forst att internet fungerar i testwebblasaren (en Playwright-sida, bara GET, mot en origin ur config/playwright_origins_bas.txt — inte startklart.ai, inget mot produktionen). Kor sedan, var och en 3 ganger, i samma lage som i sviten: tests/test_byggval_272.py::test_kartan_har_polygoner_pa_iphone_390, tests/test_karta_byggnader_255.py::test_karta_byggnader_antal_och_farger, tests/test_etiketter_overlapp_362.py::test_dator_mitt_visar_innervagg_ingen_overlap (standardserver), tests/test_skorstenar_ofiltrerade_500.py (hela filen, server med KUNDFLODE=1). Redovisa tabell test x utfall.
Faller nagot igen: kor samma test 3 ganger i worktree pa 25be524 (fore Leaflet-bytet 506) och pa 515aed6 och jamfor. Faller det bara efter 506: orsaken ar Leaflet-bytet — visa hur (testets page.route mot unpkg, vantan pa L, sokvag) och ratta i static/ eller testets mock bara om mocken pekar pa unpkg (testandring utover 416 = STOPP och redovisa, fraga Max). Faller det ocksa pa 25be524: redovisa felmeddelande och skarmbild, ingen rattning.
Nyckelord: karttester.

## AAW — avslut
STATUS.md '## Session 509 (2026-11-12) — Test 416 och karttester' overst, 'Senast uppdaterad: 2026-11-12 (session 509)', under 20000 byte; test_docs_storlek. Commit + push main. spegla_docs.py. Servern stoppad. Worktree borttagen. granska.py --session 509 --bas <HEAD fran AAU, 40 tecken> sist; rapporten aven till output/korningar/509/rapport.md. Skriv ordet granska.
Nyckelord: granska.
