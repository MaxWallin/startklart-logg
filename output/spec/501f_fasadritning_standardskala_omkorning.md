# Session 501f — (omkorning av 501e) Fasadritningen: planskissen i standardskala, B-pil fri fran eldstadsmarkeringen, åäö i namnrutan (efter 501d). Pa main. Ingen deploy (deploy 503 efter granskning; Max 'Deploya allt grönt').

FORTSATTNING: 501e avbrots av API-fel (Stream idle timeout) efter att tests/test_fasadritning_tva_blad_501.py gick gront (25 passed), fore rendering och commit. Borja med git status och git diff: ar andringarna fran 501e kvar i arbetskatalogen, granska dem mot punkt 1-4 och slutfor; annars gor om. Ingen git stash/reset/checkout som kastar andringar.

Claudes granskning av bladbilderna i output/korningar/501d/: ramen, nivatexterna och +5,25 ar ratt nu. Kvar:
1. BLAD 2 — planskissens skala ar inte en standardskala: 'Planskiss 1:252' (3_valmat_15x10_blad2.png) och 'Planskiss 1:254' (6_stor_20x9_blad2.png). Skalan ska vara exakt en av 1:200, 1:250, 1:300, 1:400 (valj storsta som ryms; ritad storlek ska stamma exakt med texten). Ingen annan skala far forekomma.
2. BLAD 2 — i 5_utanpaliggande_gavel_blad2.png gar B-pilens linje fortfarande in i eldstadsmarkeringen (fyrkanten vid fasaden). Pilen ska ha minst 3 mm luft till markeringen; flytta pilen langs fasaden.
3. NAMNRUTA — 1_lahall_sadeltak_blad2.png visar Fastighet 'Lahall 12:9' (i 501c 'Lahäll 12:9'). Ta reda pa om det ar renderingsskriptets indata eller koden. Ar det koden: ratta. Ar det indata: rendera med 'Lahäll 12:9'. Bada fallen: test att en fastighet med å, ä, ö skrivs oforandrad i namnrutan pa bada bladen (text ur PDF:en).
4. RAPPORT — 501c rapporterade 156 passed + 6 skipped for samma filuppsattning, 501d 138 passed + 6 skipped trots +4 nya test. Kor exakt samma filer som 501c (lista dem) och redovisa antal per fil; forklara skillnaden.

Las om den har filen efter varje kontextsammanfattning. Rapportera under ZY, ZZ, exakt de och inga andra.

## Regler
- Som output/spec/501b_fasadritning_layoutrattning.md ## Regler (las den). Inga texter eller talvarden andras utom planskissens skaltext enligt punkt 1.
- Tillatna testandringar: tests/test_fasadritning_tva_blad_501.py (skarps, inget mildras); ovriga nio filer fran 501 bara om punkt 1-3 flyttar nagot de mater (redovisa varje rad).

## ZY — rattning och test
git switch main, git pull --ff-only, HEAD = origin/main (87db292 eller senare, 40 tecken; git pull --ff-only bara om arbetskatalogen tillater det, annars STOPP och redovisa). Ratta punkt 1-3 i startklart/generators/fasadritning.py (eller renderingsindata enligt punkt 3). Nya testfall i tests/test_fasadritning_tva_blad_501.py for de sex fallen: (a) planskissens skaltext ar en av 'Planskiss 1:200', '1:250', '1:300', '1:400' och konturens uppmatta langd i PDF:en motsvarar den skalan inom 1 %; (b) A- och B-pilarnas linjer har minst 3 mm till eldstadsmarkeringen; (c) åäö enligt punkt 3. Rendera de sex fallen (blad 1, blad 2, forhandsvisning) till output/korningar/501f/, oppna och beskriv varje bild. Kor testfilen + de nio filerna + test_regelgaranti_434 + test_skorsten_sida_484 + test_not_under_nock_496 + test_frontend_kontrakt + test_docs_storlek (+ kundflodesfiler med KUNDFLODE=1); antal per fil enligt punkt 4. 0 failed, inga nya skipped.
Nyckelord: standardskala.

## ZZ — avslut
STATUS.md '## Session 501f (2026-11-12) — Planskiss i standardskala' overst, 'Senast uppdaterad: 2026-11-12 (session 501f)', under 20000 byte; test_docs_storlek. Commit + push main. spegla_docs.py. Servern stoppad. granska.py --session 501f --bas <HEAD fran ZY, 40 tecken> sist; rapporten aven till output/korningar/501f/rapport.md. Skriv ordet granska.
Nyckelord: granska.
