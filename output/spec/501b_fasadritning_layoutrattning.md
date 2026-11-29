# Session 501b — Layoutrattning av 501 (fasadritning tva blad) innan deploy. Pa main. Ingen deploy (deploy 503 efter granskning; Max 'Deploya allt grönt').

Claudes granskning av bilderna i output/korningar/501/ (lasta en och en):
1. BLAD 2 — planskissen ligger inne i gavelns mattzon: 'Skorstenens topp'-mattet och dess etikett gar rakt genom planskissens kontur (1_lahall_sadeltak_blad2.png, 5_utanpaliggande_gavel_blad2.png); 'Skorsten över takbeläggning'-etiketten krockar med nordpilen; 'Eldstad / skorsten'-ledaren och B-pilen ligger i mattlinjerna (5_...). Planskissen ska ha en egen zon.
2. BLAD 2 — taklutningsbagen '27°' ritas mitt under nocken pa takfotslinjen. Den ska ha sin spets i takfoten (dar takfallet moter vaggens overkant), bagen mellan vagrat linje och takfallet, gradtexten intill bagen.
3. BLAD 1 — hogra mattkedjan saknar hjalplinjer: 'Skorsten över nock'-mattet svavar fritt (1_..._blad1.png, 6_..._blad1.png). Hjalplinjer (0,18 mm) fran nocken och fran skorstenens topp ut till mattlinjerna, som pa vanstersidan.
4. BLAD 1 — nivaangivelserna (+nock / +takfot / ±0,00) saknas trots att 501-specen kraver dem.
5. BLAD 1 och 2 — ANMÄRKNINGAR saknar underrubriker. Som artefakten: 'Skorsten' (kravrad + cc-rad), 'Not 1' (nar den finns), 'Allmänt' (de tva allmanna raderna).
6. BLAD 1 i 1:100 (6_stor_20x9_blad1.png): ritningen ligger langt ner med tom ovre halva — centrera vyn (med rubrik) vertikalt i ritytan ovanfor skalstocken.
7. Testet 'inga textspans korsade av linjer' i tests/test_fasadritning_tva_blad_501.py slapp igenom punkt 1 — det ska fanga det.

Las om den har filen efter varje kontextsammanfattning. Rapportera under ZR, ZS, ZT, exakt de och inga andra.

## Regler
- Som output/spec/501_fasadritning_tva_blad.md ## Regler (las den och dess Layout-avsnitt). Inga nya texter utover underrubrikerna 'Skorsten', 'Not 1', 'Allmänt' och nivatexterna; inga talvarden andras. Berakningsfunktionerna orarda.
- Tillatna testandringar: tests/test_fasadritning_tva_blad_501.py (skarpas, inget assert mildras) och samma nio filer som i 501 men bara om punkt 1-6 flyttar nagot som de mater (redovisa varje rad).

## ZR — rattning
git switch main, git pull --ff-only, HEAD = origin/main (b942eeb eller senare, 40 tecken). startklart/generators/fasadritning.py: (a) zonindelning per blad i mm pa A3 inom ramen: blad 2 = gavel + alla dess matt i vanster zon; planskiss (med nordpil, A/B-pilar, ledare, rubrik, skalstock) i hoger zon OVANFOR anmarkningarna; anmarkningar ovanfor namnrutan; skalstock nere till vanster. Ingen zon overlappar en annan. Blad 1 = fasaden + mattkedjor + nivaangivelser i vanster zon, anmarkningskolumn + nyckelplan i hoger zon. Skala-regeln fran 501 anpassas sa att vyn MED sina matt ryms i sin zon (annars 1:100). (b) punkt 2-6 ovan. Rendera samma sex fall som 501 (blad 1, blad 2, forhandsvisning) till output/korningar/501b/ och oppna och beskriv varje bild — sarskilt: ingen linje genom text, inga ritade grupper over varandra.
Nyckelord: zon.

## ZS — tester
Skarp tests/test_fasadritning_tva_blad_501.py: (1) for varje blad i de sex fallen: inget textspan-bbox (krympt 0,5 pt) skars av nagot linjesegment ur page.get_drawings() — ALLA ritade segment, inte bara vissa grupper; (2) planskissens bbox (konturen + pilar + nordpil) overlappar inte nagon mattlinje, gavelns kontur eller namnruta; (3) taklutningsbagens centrum ligger i takfoten (± 1 mm); (4) 'Skorsten över nock'/'Skorstenen under nock'-mattets andar har hjalplinjer till nock resp. skorstenstopp; (5) nivatexterna finns pa blad 1; (6) underrubrikerna finns. Kor nya + de nio filerna + test_regelgaranti_434 + test_skorsten_sida_484 + test_not_under_nock_496 + test_frontend_kontrakt + test_docs_storlek (+ kundflodesfiler med KUNDFLODE=1). 0 failed, inga nya skipped.
Nyckelord: get_drawings.

## ZT — avslut
STATUS.md '## Session 501b (2026-11-11) — Fasadritningens zoner och mattlinjer' overst, 'Senast uppdaterad: 2026-11-11 (session 501b)', under 20000 byte; test_docs_storlek. Commit + push main. spegla_docs.py. Servern stoppad. granska.py --session 501b --bas <HEAD fran ZR, 40 tecken> sist; rapporten aven till output/korningar/501b/rapport.md. Skriv ordet granska.
Nyckelord: granska.
