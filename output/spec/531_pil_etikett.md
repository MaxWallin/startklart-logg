# Session 531 — Planritning: mattetiketterna hamnar vid fel pil. Fel hittat av Claude i output/exempel_530/Planritning_exempel_innervagg_Lahall_12_9.png (granskad 2026-11-14 11:30). Pa main. Ingen deploy.

Underlag: output/korningar/530/rapport.md och output/exempel_530/bild.py (indata). Las om den har filen efter varje kontextsammanfattning. Rapportera under AEG, AEH, AEI, exakt de och inga andra.

Felet: eldstad vid (1.25, 6.85), rg 180, innervagg 0,60 m norrut, yttervagg 0,7 m vasterut. I bilden star etiketten '0,7 m' bredvid den NORRA pilen (till innervaggen) och '0,60 m' langt ner i hogra hornet av det lila omradet, utan koppling till nagon pil. En handlaggare laser da innervaggen som 0,7 m. Etiketterna placeras troligen av _rita_pil_vagg (startklart/generators/planritning_inomhus.py) som flyttar dem bort fran eldstadens bbox utan att halla dem vid sin egen pil.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash. Bara startklart/generators/planritning_inomhus.py (och vid behov startklart/rules/placering_zoner.py for etikettposition) och ny tests/test_pil_etikett_531.py andras. Brandregler, texter och matt andras inte — bara var etiketterna placeras. Faller ett befintligt test: STOPP, redovisa.
- HELA SVITEN KORS INTE.

## AEG — rattning
git switch main, git pull --ff-only, HEAD = origin/main (40 tecken). Krav output/ko/529d/KLAR eller AVBRUTEN.
Regel: varje mattetikett placeras vid mitten av sin egen pil (pa sidan om pilen, vinkelratt, med liten marginal) och far inte ligga narmare nagon annan pil an sin egen. Krockar den med eldstaden, cirkeln eller en annan etikett: flytta langs sin egen pil eller till pilens andra sida — aldrig till en annan del av ritningen.
Ny tests/test_pil_etikett_531.py: for exempel_530-indata och for 528b-exemplen (rg 0 framfor 0,65 och 0,80) samt rg 90 och 270 med innervagg pa var sida: for varje pil ar avstandet etikettmitt -> egen pil mindre an avstandet till varje annan pil, och etikettmitten ligger inom 0,6 m (ritningsmatt) fran sin pils mittpunkt; inga etikett-bbox overlappar varandra eller eldstaden. Kor test_pil_etikett_531, test_innervagg_knappar_528b, test_innervagg_matt_528, tests/test_plan*.py, tests/test_placering*.py. 0 failed, inga nya skipped.
Bild: kor om output/exempel_530/bild.py men skriv till output/exempel_531/ (samma filnamn). Oppna PNG:en och beskriv varje pil och dess etikett.
Nyckelord: exempel_531.

## AEH — dokument
STATUS.md '## Session 531 (2026-11-14) — Planritning: etiketter vid ratt pil' overst, 'Senast uppdaterad: 2026-11-14 (session 531)', under 20000 byte; test_docs_storlek.
Nyckelord: STATUS.

## AEI — avslut
Commit + push main. spegla_docs.py. granska.py --session 531 --bas <HEAD fran AEG, 40 tecken> sist; rapporten aven till output/korningar/531/rapport.md. Skriv ordet granska.
Nyckelord: granska.
