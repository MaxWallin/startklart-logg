# Session 546 — Skorstenshojd: matpunkt = skorstenens verkliga bredd overallt (Max B-matpunkt 'a' 2026-11-15 18:20). Pa main. Ingen deploy (deploy = 547).

Underlag: output/korningar/544/rapport.md (Forslag, Alternativ A). Rapportera under AGU, AGV, exakt de och inga andra. Las om den har filen efter varje kontextsammanfattning.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash. Inga mejl.
- Tillatna andringar: startklart/generators/fasadritning.py, tests/test_fasad_nvi3000_408.py (bara forvantat varde i test_rita_nvi_lahall_mitt, 1,2 -> det nya beraknade; redovisa diffen), tests/test_skorstenshojd_544.py, ny tests/test_matpunkt_546.py. data/regler och docs/regler rors inte. Faller ett annat befintligt test: STOPP och redovisa.
- HELA SVITEN KORS INTE (det gor 547).

## AGU — rattning
Krav output/ko/545/KLAR eller AVBRUTEN. git switch main, git pull --ff-only, HEAD = origin/main (40 tecken).
1. _berakna_nvi_info (ca rad 141) och meta _tb (ca rad 1741) anropar _takbelaggning_hojd med skorsten_bredd_m = _skorsten_bredd_resolved_m(d) (anvandare > Neon > standard 0,25), samma som _rita_vy_langsida/_gavel. Fotavtrycket 0,50 anvands inte langre for hojd over taktackning (kvar bara dar det ar placeringens fotavtryck, redovisa).
2. Befintlig skorsten med uppmatt hojd: toppen = taktackning vid verklig bredd + uppmatt varde, sa ritning, ANMARKNINGAR och varning visar det uppmatta vardet (1,0 m i skarmbildens fall) och samma beslut.
3. tests/test_matpunkt_546.py: skarmbildens fall (sadeltak 27 grader, vagg 2,70, befintlig 1,0 m, bredd 0,25, cc ca 0,77): ritningens 'Skorsten over taktackning', ANMARKNINGAR och meta skorsten_over_takbelaggning_m ar alla 1,0; uppfyllt beraknas mot samma takhojd; NVI 3000 (0,224 ur Neon) ger annan takhojd an 0,25. Uppdatera test_fasad_nvi3000_408 och test_skorstenshojd_544 bara dar forvantat varde foljer av beslutet.
Kor tests/test_skorsten*.py, tests/test_fasad*.py, tests/test_nvi*.py, tests/test_befintlig*.py, tests/test_not*.py, tests/test_rattning*.py, tests/test_genomforing*.py, tests/test_matpunkt_546.py med lokal server KUNDFLODE=1. 0 failed, inga nya skipped.
Commit + push main. STATUS.md '## Session 546 (2026-11-15) — Matpunkt skorstenshojd = verklig bredd' overst, under 20000 byte; test_docs_storlek.
Nyckelord: verklig bredd.

## AGV — avslut
spegla_docs.py. Servern stoppad. granska.py --session 546 --bas <HEAD fran AGU, 40 tecken> sist; rapporten aven till output/korningar/546/rapport.md. Sista raden i rapporten exakt 'SAMLAT: OK' om AGU och AGV ar Status: OK, annars 'SAMLAT: STOPP'. Skriv ordet granska.
Nyckelord: granska.
