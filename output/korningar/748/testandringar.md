- tests/test_kundguide_fasB_745.py:102
  fore: assert p['pilot'] is False
  efter: assert p['pilot'] is True
- tests/test_kundguide_fasB_743.py:154
  fore: assert tab
  efter: assert tab
- tests/test_kundguide_fasB_742.py:147
  fore: assert sista, 'granskningssteg saknas for %s' % kod
  efter: assert sista, 'granskningssteg saknas for 0380'
- tests/test_pilotklart_fasB_746.py:36
  fore: assert MATRIS[kod].get('kand_lucka'), (
  efter: assert MATRIS['0114'].get('kand_lucka'), (
- tests/test_pilotklart_fasB_746.py:113
  fore: assert r.resultat == 'KAND LUCKA', (
  efter: assert r.resultat == 'KAND LUCKA', (
- tests/test_kommunprofil_571.py:51
  fore: assert set(profiler.keys()) == {'0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188', '2321', '2380', '2580'}
  efter: assert set(profiler.keys()) == {
- tests/test_kommunprofil_571.py:80
  fore: assert list(PILOTKOMMUNER) == ['0115', '0117', '0160', '0162', '0188', '0123', '0163', '0186', '2321', '2380', '2580']
  efter: assert list(PILOTKOMMUNER) == [
- tests/test_rivning_pilot_223.py:23
  fore: assert sorted(PILOTKOMMUNER) == ['0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188', '2321', '2380', '2580']
  efter: assert sorted(PILOTKOMMUNER) == [
