# Session 553 — svit.sh fas B: lokala servern med MEJL_TRANSPORT=mock + orsak till 552-stoppet (test_mejl_kund_542 test_k, test_amne_548 x2). Pa main. Ingen deploy, ingen produktionskod.

Underlag: output/korningar/552/rapport.md (AHQ omkorning 3, Forslag), output/korningar/548/rapport.md (AHC, Forslag 2), backlog 'svit.sh fas B startar servern utan MEJL_TRANSPORT=mock'. Rapportera under AHV, AHW, exakt de och inga andra. Las om den har filen efter varje kontextsammanfattning.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash. Inga riktiga mejl.
- Tillatna andringar: scripts/svit.sh, scripts/server.sh. startklart/ (all produktionskod), tests/, data/regler och docs/regler rors inte.
- HELA SVITEN KORS INTE.

## AHV — orsak och rattning
Krav output/ko/552 har KLAR eller AVBRUTEN. git switch main, git pull --ff-only, HEAD = origin/main (40 tecken).
1. Visa ur scripts/svit.sh och scripts/server.sh exakt hur fas B startar servern och vilken MEJL_TRANSPORT den far (fil:rad). Visa ur svitloggen for 552 och lokala serverloggen om fas B-servern anvande transport 'rest' och om nagot mejl gick ut via rest under 552 (rakna rader, skriv aldrig ut token eller mottagaradresser utover domanen). Riktigt mejl utskickat = skriv 'RIKTIGT MEJL: ja' overst i rapporten.
2. Rattning: svit.sh fas B (och server.sh nar KUNDFLODE=1 anges) startar servern med MEJL_TRANSPORT=mock om inte MEJL_TRANSPORT redan ar satt uttryckligen.
3. Prov: bash scripts/server.sh start KUNDFLODE=1 (sa som fas B gor), kor tests/test_mejl_kund_542.py tests/test_amne_548.py tests/test_mejl_kund_541.py -rs. 0 failed: Status OK. Faller de anda: avgor om orsaken ar OUTPUT_DIR (startklart/config/__init__.py:26 vs startklart/mejl/utskick.py:83-85) — visa var eml skrivs och var testet letar (sokvagar), andra INTE produktionskoden, Status STOPP med exakt forslag.
Commit + push main. STATUS.md '## Session 553 (2026-11-16) — svit.sh fas B MEJL_TRANSPORT=mock' overst, under 20000 byte; test_docs_storlek.
Nyckelord: MEJL_TRANSPORT=mock.

## AHW — avslut
spegla_docs.py. Servern stoppad. granska.py --session 553 --bas <HEAD fran AHV, 40 tecken> sist; rapporten aven till output/korningar/553/rapport.md. Sista raden i rapporten exakt 'SAMLAT: OK' om AHV och AHW ar Status: OK, annars 'SAMLAT: STOPP'. Skriv ordet granska.
Nyckelord: granska.
