- tests/test_kundguide_fasB_742.py:178
  fore: assert sista, 'granskningssteg saknas for 0184'
  efter: assert sista, 'granskningssteg saknas for 0184'
- tests/test_kundguide_fasB_742.py:221
  fore: assert es.get('byggstart') is None
  efter: assert b.get('placering') == 'ovrig_information', (
- tests/test_kundguide_fasB_743.py:235
  fore: assert isinstance(sista, dict)
  efter: assert isinstance(sista, dict)
- tests/test_kundguide_fasB_744.py:276
  fore: assert 'bekr\u00e4ftelse via e-post' not in text.lower(), (
  efter: assert 'bekr\u00e4ftelse via e-post' not in text.lower(), (
