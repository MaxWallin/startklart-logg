- tests/test_fasadvarning_varfor_589.py:85
  fore: assert 'NVI 3000' in m['motivering'], m['motivering']
  efter: assert 'tillverkarnas anvisningar' in m['motivering'], m['motivering']
- tests/test_fasadvarning_varfor_589.py:152
  fore: assert 'tan 38' in txt, txt
  efter: assert 'tan 38' in txt, txt
- tests/test_skorstenshojd_544.py:67
  fore: assert 'Uppfyller inte kravet i NVI 3000' not in text
  efter: assert 'Uppfyller inte kravet (BFS 2024:7' not in text
- tests/test_befintlig_skorsten_424.py:86
  fore: assert 'Uppfyller inte kravet i NVI 3000.' in text
  efter: assert 'Uppfyller inte kravet (BFS 2024:7 4 kap. 16 \u00a7).' in text
- tests/test_befintlig_skorsten_424.py:150
  fore: assert 'Skorstenens h\u00f6jd \u00f6ver tak kontrollerad p\u00e5 plats mot NVI 3000' in text
  efter: assert ('Skorstenens h\u00f6jd \u00f6ver tak kontrollerad p\u00e5 plats '
- tests/test_befintlig_skorsten_424.py:174
  fore: assert 'kontrollerad p\u00e5 plats mot NVI 3000' not in text2
  efter: assert ('kontrollerad p\u00e5 plats mot BFS 2024:7 4 kap. 16 \u00a7 och '
- tests/test_befintlig_skorsten_424.py:192
  fore: assert 'branschstandard' in text
  efter: assert 'BFS 2024:7' in text
- tests/test_befintlig_skorsten_424.py:229
  fore: assert 'Skorstenen uppfyller inte branschstandard' in norm
  efter: assert 'Skorstenen uppfyller inte kravet (BFS 2024:7' in norm
- tests/test_befintlig_skorsten_424.py:372
  fore: assert 'uppfyller inte branschstandard' in varning, varning
  efter: assert 'uppfyller inte kravet (BFS 2024:7' in varning, varning
- tests/test_visa_skorsten_472.py:248
  fore: assert 'Krav enligt branschstandard: minst ' in js
  efter: assert 'Krav (BFS 2024:7 4 kap. 16 \\u00a7): minst ' in js
- tests/test_fasad_nvi3000_408.py:66
  fore: assert 'Krav enligt NVI 3000' in text
  efter: assert 'Krav i detta fall: minst ' in text
- tests/test_fasad_nvi3000_408.py:75
  fore: assert '0,4 m' in text
  efter: assert 'H\u00f6jden \u00f6ver nock' in text
- tests/test_fasad_nvi3000_408.py:158
  fore: assert 'nvi_fall' in s
  efter: assert 'nvi_fall' in s
- tests/test_fasad_nvi3000_408.py:176
  fore: assert '\u00f6ver' in t
  efter: assert '\u00f6ver' in s
- tests/test_rattning_425.py:73
  fore: assert 'kontrollerad p\u00e5 plats mot NVI 3000' in sammanslaget_full, \
  efter: assert ('kontrollerad p\u00e5 plats mot BFS 2024:7 4 kap. 16 \u00a7 och '
- tests/test_rattning_425.py:248
  fore: assert 'Krav enligt branschstandard' in krav, krav
  efter: assert 'Krav (BFS 2024:7' in krav, krav
- tests/test_rattning_425.py:281
  fore: assert 'uppfyller inte branschstandard' in varning, varning
  efter: assert 'uppfyller inte kravet (BFS 2024:7' in varning, varning
- tests/test_entreprenor_bara_namn_591.py:55
  fore: assert '?v=20261122e' in HTML
  efter: assert '?v=20261123a' in HTML
- tests/test_befintlig_skorsten_424.py:229
  fore: assert 'Skorstenen uppfyller inte kravet (BFS 2024:7' in norm
  efter: assert 'Skorstenen uppfyller inte kravet' in norm
