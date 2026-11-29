# Session 505b — Fasadritningen blad 1: utanpaliggande skorsten vid gaveln ritas utanfor gaveln, inte centrerad pa gavellinjen. Pa main. Ingen deploy (samlad deploy, Max 2026-11-12 'Samla ihop grejer till en deploy').

Claudes granskning av 505 (output/korningar/505/5_utanpaliggande_gavel_blad1.png, samma i 501f): skorstenen ritas med x = langd +- 0,25 m, alltsa centrerad pa gavellinjen — halva skorstenen ligger inne i huset och husets takfots-/nocklinjer gar in i skorstenen. En utanpaliggande skorsten star utanfor gaveln (planskissen pa blad 2 visar markeringen utanfor vaggen). Blad 2 (gavelvyn) ar ratt och far inte andras.

Las om den har filen efter varje kontextsammanfattning. Rapportera under AAJ, AAK, exakt de och inga andra.

## Regler
- Som output/spec/501b_fasadritning_layoutrattning.md ## Regler (las den). Inga texter, talvarden eller skalor andras. Skorstenens bredd oforandrad (0,5 m i vyn). Ovriga fem fall och blad 2 oforandrade (jamfor bilderna mot output/korningar/505/).
- Tillatna testandringar: tests/test_fasadritning_tva_blad_501.py (nya testfall, inget mildras); test_505_nivatriangel_minst_3mm_fran_skorsten far bara andras om det ar hardkodat pa sx_vy +- 0,25 — da ska det lasa skorstenens faktiska x-intervall (redovisa raden).

## AAJ — rattning och test
git switch main, git pull --ff-only, HEAD = origin/main (efter 506, 40 tecken). Arbeta inte i scripts/ko/ eller static/vendor/.
1. I startklart/generators/fasadritning.py (_rita_vy_langsida och dar meta skorsten_x_m_i_langsida_vy satts): for utanpaliggande skorsten vid gavel A eller B ritas skorstenen med inre kant mot gavelns utsida (gavel B: x fran langd till langd + 0,5; gavel A: fran -0,5 till 0). Skorsten genom tak oforandrad. Matten 'Skorstenens topp' och 'Skorsten over nock' samt nivamarkeringarna flyttas med sa att de fortsatt ar fria (505-regeln, 3 mm). Grep efter alla anvandare av skorsten_x_m_i_langsida_vy och skorsten_bbox och redovisa att de foljer med.
2. Nya testfall: (a) fall 5: skorstenens kontur overlappar inte husets kontur (shapely, tolerans 0, ur PDF:en) och ligger pa gavelns utsida; (b) samma for utanpaliggande vid gavel A (nytt testfall, rendera en variant); (c) nivatriangel-testet fran 505 gar gront.
Rendera de sex fallen + gavel A-varianten (blad 1, blad 2, forhandsvisning) till output/korningar/505b/, oppna och beskriv varje bild. Kor samma filuppsattning som 505 (per fil, antal). 0 failed, inga nya skipped, passed inte under 505 per fil.
Nyckelord: utanpaliggande.

## AAK — avslut
STATUS.md '## Session 505b (2026-11-12) — Utanpaliggande skorsten utanfor gaveln' overst, 'Senast uppdaterad: 2026-11-12 (session 505b)', under 20000 byte; test_docs_storlek. Commit + push main. spegla_docs.py. Servern stoppad. granska.py --session 505b --bas <HEAD fran AAJ, 40 tecken> sist; rapporten aven till output/korningar/505b/rapport.md. Skriv ordet granska.
Nyckelord: granska.
