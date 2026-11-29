- tests/test_rivning_avgift_228.py:31
  fore: assert t.count(_FORVANTAD) == 3
  efter: assert py.count(_FORVANTAD) == 3
- tests/test_rivning_bedomning_227.py:99
  fore: assert 'function renderBedomning' in js
  efter: assert "return 'fri'" in py
- tests/test_rivning_avgift_228.py:31
  fore: assert py.count(_FORVANTAD) == 3
  efter: assert py.count(_FORVANTAD) == 2
