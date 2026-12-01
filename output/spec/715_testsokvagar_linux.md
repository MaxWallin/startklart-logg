# Session 715 - Tester som hardkodar /Users/max: gor dem portabla (Linux-servern startklart-ko). Ingen produktkod, ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BIT, BIU, exakt de och inga andra.

## Bakgrund
714 (svit pa ko-servern): 4585 passed / 3 failed. Tva fel: FileNotFoundError '/Users/max/startklart' (hardkodad sokvag i testkod). 713 hittade /Users/max i: tests/test_fasadvarning_varfor_589.py, tests/test_mejl_d3.py, tests/test_beteckning_format.py, tests/test_entreprenor_bara_namn_591.py. Ovriga tva (test_os_kvalitet_444, test_nvi_kandidat_507 + en Playwright-timeout) rors INTE i denna session.

## Tillatna testandringar
tests/test_fasadvarning_varfor_589.py, tests/test_mejl_d3.py, tests/test_beteckning_format.py, tests/test_entreprenor_bara_namn_591.py
Endast sokvagsrader: '/Users/max/StartKlart' eller '/Users/max/startklart' ersatts med repo-roten beraknad som Path(__file__).resolve().parent.parent (eller motsvarande str). Inga forvantningar (assert) andras. Ingen annan rad andras.

## BIT - andring
1. bash scripts/k.sh grep -n '/Users/max' pa de fyra filerna: redovisa varje rad.
2. Andra bara de raderna enligt ovan. Okand struktur (t.ex. sokvagen ar en del av en forvantad strang i en assert): andra INTE den raden, redovisa som AVVIKELSE.
3. git diff: redovisa hela diffen i rapporten.
Nyckelord: Users.

## BIU - tester och commit
1. Kor de fyra filerna: bash scripts/k.sh python3 -m pytest -q <de fyra filerna>. Inte grona: git checkout -- <filerna>, STOPP.
2. bash scripts/k.sh grep -rn '/Users/max' tests/ --include=*.py: redovisa kvarvarande (ska vara 0 i de fyra filerna).
3. Commit 'Ko 715: tester utan hardkodad /Users/max-sokvag (ko-servern)' och git push origin main (timeout 600000 ms).
Nyckelord: SAMLAT.
