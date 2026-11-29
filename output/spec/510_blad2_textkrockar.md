# Session 510 — Fasadritningen blad 2 (gavel + planskiss): tva textkrockar som syns i produktion efter deploy 508b. Pa main. Ingen deploy (Max beslutar deploy separat).

Claudes granskning av output/e2e_prod_508b/3_Fasadritning_sida2.png (riktigt fall Lahall 12:9, Taby, invandig skorsten, 8,7 m gavel, 27 grader):
1. Rubriken 'FASAD MOT SÖDER (B)' ligger ovanpa mattexten 'Avstånd cc skorsten–nock 3,66 m' (cc-mattkedjan ovanfor nocken ar placerad i rubrikens hojd).
2. ANMÄRKNINGAR-blocket (Skorsten, Not 1, Allmänt) ar for langt: sista raderna under 'Allmänt' ('...vägghöjd och taklutning angivna av sökanden.') hamnar under/bakom namnrutan och klipps.
Bilderna i output/korningar/505b/ (testfallen) har inte krocken — testfallen saknar langa Not 1-texter och cc-mattet ovanfor nocken pa blad 2. Blad 1 (sida1.png) ar ratt.

Las om den har filen efter varje kontextsammanfattning. Rapportera under ABE, ABF, exakt de och inga andra.

## Regler
- Som output/spec/501b_fasadritning_layoutrattning.md ## Regler (las den). Inga texter, talvarden eller skalor andras — bara placering. ALDRIG 'cd' i Bash.
- Tillatna testandringar: tests/test_fasadritning_tva_blad_501.py (nya testfall, inget mildras).

## ABE — rattning och test
git switch main, git pull --ff-only, HEAD = origin/main (0faf51d eller senare, 40 tecken). Ateskapa fallet: samma indata som output/e2e_prod_508b/kor.py (lokalt, utan produktion: anropa generatorn direkt eller lokal server) och rendera blad 2. I startklart/generators/fasadritning.py:
1. Rubrik + underrubrik pa blad 2 far aldrig overlappa mattkedjor eller mattexter: flytta rubriken eller cc-mattkedjan (minst 3 mm luft). Samma regel generellt for bada bladen.
2. ANMÄRKNINGAR-blocket ska alltid sluta minst 3 mm ovanfor namnrutan: om det inte ryms, flytta blocket uppat/till annan fri zon eller minska radavstand — aldrig klippa, aldrig mindre typsnitt an i dag.
Nya testfall: (a) Lahall-fallet (och de sex 501-fallen) — ingen textrad pa nagot blad overlappar en annan textrad eller mattlinje (shapely, tolerans 0, ur PDF:en); (b) ANMÄRKNINGAR:s lagsta textrad ligger minst 3 mm ovanfor namnrutans overkant pa bada bladen; (c) ett fall med lang Not 1 (fall 2 under nock) + Skorsten + Allmänt.
Rendera Lahall-fallet + de sex 501-fallen + gavel A (blad 1, blad 2, forhandsvisning) till output/korningar/510/, oppna och beskriv varje bild. Kor samma filuppsattning som 505 per fil + test_rattning_416 + test_skorsten_sida_484 + test_not_under_nock_496 (+ kundflodesfiler med KUNDFLODE=1). 0 failed, inga nya skipped.
Nyckelord: textkrock.

## ABF — avslut
STATUS.md '## Session 510 (2026-11-12) — Blad 2 utan textkrockar' overst, 'Senast uppdaterad: 2026-11-12 (session 510)', under 20000 byte; test_docs_storlek. Commit + push main. spegla_docs.py. Servern stoppad. granska.py --session 510 --bas <HEAD fran ABE, 40 tecken> sist; rapporten aven till output/korningar/510/rapport.md. Skriv ordet granska.
Nyckelord: granska.
