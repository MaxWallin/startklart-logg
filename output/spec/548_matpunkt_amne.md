# Session 548 — Matpunkt = verklig bredd (546b) + kundmejlets amne med fastighet. Max 2026-11-16 06:40 'Godkanns' (B-546b+547b och B-amne). Pa main. Ingen deploy (deploy = 549).

Underlag: output/spec/546_matpunkt.md, output/korningar/546/rapport.md (Forslag 1-2), WIP output/korningar/546/wip_agu.patch och wip_test_matpunkt_546.py. Rapportera under AHB, AHC, AHD, exakt de och inga andra. Las om den har filen efter varje kontextsammanfattning.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash. Inga mejl (MEJL_TRANSPORT=mock lokalt).
- Tillatna andringar: startklart/generators/fasadritning.py, routes/eldstad.py, routes/mejl.py (bara amnet), testfilerna pa raden 'Tillatna testandringar' i prompten. data/regler och docs/regler rors inte. Faller ett annat befintligt test: STOPP och redovisa.
- HELA SVITEN KORS INTE (det gor 549).

## AHB — matpunkt (546b)
Krav output/ko/547 har KLAR eller AVBRUTEN. git switch main, git pull --ff-only, HEAD = origin/main (40 tecken).
1. Applicera output/korningar/546/wip_agu.patch (git apply; gar den inte: gor samma andring for hand enligt 546-rapporten AGU) och lagg wip_test_matpunkt_546.py som tests/test_matpunkt_546.py.
2. Testandringar som 546-rapporten listar, bara dar vardet foljer av beslutet: test_fasad_nvi3000_408 (4 stallen, 1,2 -> 1,3, funktionsnamn _1_3), test_skorstenshojd_544 (0,73 -> 0,67, 5,65 -> 5,59), test_not_under_nock_496 (-0,54 -> -0,60, -0,24 -> -0,28, PDF-etiketter 'under nock 0,60 m (se not 1)' och '0,28'). Redovisa varje diff.
3. Ta bort dod kod: _SKORSTEN_FOTAVTRYCK_TAK_M och defaultfallet i _takbelaggning_hojd (skorsten_bredd_m blir obligatoriskt) om alla anropare anger bredd; annars lamna och redovisa.
4. Kontroll (lokal rita_fasadritning): skarmbildens fall ger skorsten_over_takbelaggning_m 1,0, uppfyllt True; samma med 0,95 m uppfyllt False.
Nyckelord: verklig bredd.

## AHC — amne med fastighet
1. routes/eldstad.py (ca rad 919): arende.json far faltet fastighet (samma beteckning som i namnrutan, t.ex. 'LAHÄLL 12:9'). Saknas fastighet: faltet utelamnas, amnet blir som i dag 'Handlingar för anmälan'.
2. Ny tests/test_amne_548.py mot RIKTIGT generate (lokal server KUNDFLODE=1, MEJL_TRANSPORT=mock, inte fixtur): Lahall 12:9-fallet -> mock-mejlets amne 'Handlingar för anmälan — LAHÄLL 12:9'; utan fastighet -> 'Handlingar för anmälan' utan streck. Citera amnet ordagrant ur mock-utdata.
Kor tests/test_skorsten*.py, tests/test_fasad*.py, tests/test_nvi*.py, tests/test_befintlig*.py, tests/test_not*.py, tests/test_rattning*.py, tests/test_genomforing*.py, tests/test_matpunkt_546.py, tests/test_mejl*.py, tests/test_amne_548.py med lokal server KUNDFLODE=1 och MEJL_TRANSPORT=mock. 0 failed, inga nya skipped. Lagg test_amne_548.py och test_matpunkt_546.py i scripts/svit_kundflode.txt om de kraver KUNDFLODE=1.
Commit + push main. STATUS.md '## Session 548 (2026-11-16) — Matpunkt verklig bredd + amne med fastighet' overst, under 20000 byte; test_docs_storlek.
Nyckelord: fastighet.

## AHD — avslut
spegla_docs.py. Servern stoppad. granska.py --session 548 --bas <HEAD fran AHB, 40 tecken> sist; rapporten aven till output/korningar/548/rapport.md. Sista raden i rapporten exakt 'SAMLAT: OK' om AHB, AHC och AHD ar Status: OK, annars 'SAMLAT: STOPP'. Skriv ordet granska.
Nyckelord: granska.
