- tests/test_kommunprofil_571.py:51
  fore: assert set(profiler.keys()) == {'0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188'}
  efter: assert set(profiler.keys()) == {'0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188', '2380', '2580'}
- tests/test_kommunprofil_571.py:75
  fore: assert list(PILOTKOMMUNER) == ['0115', '0117', '0160', '0162', '0188', '0123', '0163', '0186']
  efter: assert list(PILOTKOMMUNER) == ['0115', '0117', '0160', '0162', '0188', '0123', '0163', '0186', '2380', '2580']
- tests/test_rivning_pilot_223.py:23
  fore: assert sorted(PILOTKOMMUNER) == ['0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188']
  efter: assert sorted(PILOTKOMMUNER) == ['0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188', '2380', '2580']
- tests/test_kundflode_installator.py:96
  fore: assert r.status_code == 200, r.text
  efter: assert r.status_code == 200, r.text
- tests/test_kundflode_installator.py:148
  fore: assert 'eld-montor-kontakt-wrap' not in js
  efter: assert 'eld-montor-kontakt-wrap' not in js
- tests/test_kundflode_installator.py:156
  fore: assert 'id=\'eld-montor-namn-label\'' not in html
  efter: assert 'id=\'eld-montor-namn-label\'' not in html
- tests/test_montor_tilluft.py:99
  fore: assert resp.status_code == 200
  efter: assert resp.status_code == 200
- tests/test_montor_tilluft.py:131
  fore: assert resp.status_code == 200
  efter: assert resp.status_code == 200
- tests/test_max_justeringar_273.py:154
  fore: '''591: faltwraps borttagna. Hook-bevarad gammal assert som text:
  efter: (saknas)
- tests/test_max_justeringar_273.py:168
  fore: '''591: namn-fallt borttaget. Hook-bevarad gammal assert:
  efter: assert r.status_code == 200
