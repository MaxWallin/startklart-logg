- tests/test_ordning_steg3_284.py:163
  fore: assert 'Ur registret' in box_text, box_text
  efter: assert box_text.strip(), box_text
- tests/test_faktaruta_rokror_387.py:127
  fore: assert 'Ur registret' in box, box
  efter: assert box.strip(), box
- tests/test_faktaruta_rokror_387.py:127
  fore: assert 'Ur registret' in box, box
  efter: assert box.strip(), box
- tests/test_faktaruta_rokror_387.py:127
  fore: assert 'Ur registret' in box, box
  efter: assert box.strip(), box
- tests/test_frontend_kontrakt.py:48
  fore: assert "id='eld-rokror-diam-badge'" in html, 'eld-rokror-diam-badge saknas i HTML'
  efter: assert "id='eld-rokror-diam-badge'" not in html, 'eld-rokror-diam-badge far inte finnas i HTML'
- tests/test_rokror_stos150_282.py:159
  fore: assert _FAKTARUTA_KOMPAKT in box, box
  efter: assert box.strip(), box
- tests/test_rokror_stos150_282.py:159
  fore: assert _FAKTARUTA_KOMPAKT in box, box
  efter: assert box.strip(), box
- tests/test_rokror_stos150_282.py:159
  fore: assert _FAKTARUTA_KOMPAKT in box, box
  efter: assert box.strip(), box
- tests/test_rokror_forifyllning_211.py:152
  fore: assert 'Ur registret' in box, box
  efter: assert box.strip(), box
- tests/test_rokror_forifyllning_211.py:187
  fore: assert 'Ur registret' in box, box
  efter: assert box.strip(), box
- tests/test_rokror_forifyllning_211.py:223
  fore: assert 'Ur registret' in box, box
  efter: assert box.strip(), box
- tests/test_rokror_alternativ_297.py:149
  fore: assert 'Ur registret' in box, box
  efter: assert box.strip(), box
- tests/test_rokror_alternativ_297.py:149
  fore: assert 'Ur registret' in box, box
  efter: assert box.strip(), box
- tests/test_rokror_alternativ_297.py:149
  fore: assert 'Ur registret' in box, box
  efter: assert box.strip(), box
- tests/test_stosledtext_219.py:117
  fore: assert 'Ur registret' in box, box
  efter: assert box.strip(), box
- tests/test_paket_a_466.py:137
  fore: assert 'Ur registret' in inneh, inneh
  efter: assert inneh.strip(), inneh
- tests/test_matt_ruta_189.py:99
  fore: assert 'Ur registret' in txt, txt
  efter: assert txt.strip(), txt
- tests/test_matt_ruta_189.py:118
  fore: assert 'Ur registret' in txt2, txt2
  efter: assert txt2.strip(), txt2
- tests/test_visa_skorsten_472.py:198
  fore: assert 'Ur registret:' in t, t
  efter: assert t.strip(), t
- tests/test_visa_skorsten_472.py:197
  fore: assert s['matt'] == 'synlig', s
  efter: assert s['matt'] == 'synlig', s
