# Session 534 — Tre tester som hardkodar gamla betydelsen av vanster/hoger (Max B-sidnamn 1, 2026-11-14 12:05). 532 andrade koden men hooken sparrade testandringarna (prompten namngav inte filerna), sa main har 3 fallande tester. Pa main. Ingen deploy.

Underlag: output/korningar/532/rapport.md (avsnittet om berorda tester). Rapportera under AEP, AEQ, exakt de och inga andra.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash. Bara de tre namngivna testfilerna andras; ingen produktionskod. Varje andring redovisas med fil, rad, fore/efter och skal (ny betydelse: vanster/hoger sett framifran, se 532-rapporten).
- HELA SVITEN KORS INTE.

## AEP — tester
Krav output/ko/533/KLAR eller AVBRUTEN. git switch main, git pull --ff-only, HEAD = origin/main (40 tecken).
1. tests/test_placering_zoner_319.py rad ca 30-31 (test_stralavstand_rak_byggnad_bak_mot_narmaste_vagg): byt d_v <-> d_h i forvantningen vid rg 270.
2. tests/test_placering_zoner_319.py rad ca 65-66 (test_omradesklippning_ingen_omrade_mot_kand_vagg): byt avst[1] <-> avst[2].
3. tests/test_innervagg_matt_528.py rad ca 97-98 (test_pdf_innervagg_minst_1m_som_i_dag): anpassa till nya textraden (532: 'Innervägg < 1 m <väderstreck> om eldstaden (<sida> sett framifrån).' nar avstand saknas). Kontrollera att antalet '< 1 m' i PDF:en motsvarar pilen + textraden; testets syfte (dagens beteende vid >= 1 m) behalls.
Andra inget annat i testerna. Kor tests/test_placering_zoner_319.py, tests/test_innervagg_matt_528.py, tests/test_sidnamn_532.py, tests/test_pil_etikett_531.py, tests/test_innervagg_knappar_528b.py, tests/test_plan*.py, tests/test_placering*.py. 0 failed, inga nya skipped.
Commit + push main.
Nyckelord: 0 failed.

## AEQ — avslut
STATUS.md: en rad under Session 532 om att testerna ar anpassade (session 534). spegla_docs.py. granska.py --session 534 --bas <HEAD fran AEP, 40 tecken> sist; rapporten aven till output/korningar/534/rapport.md. Skriv ordet granska.
Nyckelord: granska.
