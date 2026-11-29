- tests/test_frontend_sektioner.py:90
  fore: assert 'ELD_TUNG_ELDSTAD_KG' in js, 'Tröskel ska använda ELD_TUNG_ELDSTAD_KG, inte literal'
  efter: assert "fetch(API + '/api/eldstad/konstruktionshandling'" in js, \
- tests/test_frontend_eldstad_behavior.py:105
  fore: assert _kh_synlig(page), 'KH ska synas: lätt + utanpåliggande'
  efter: assert _vanta_kh(page, True), 'KH ska synas: lätt + utanpåliggande'
- tests/test_frontend_eldstad_behavior.py:105
  fore: assert _kh_synlig(page)
  efter: assert _vanta_kh(page, True)
- tests/test_frontend_eldstad_behavior.py:105
  fore: assert _kh_synlig(page)
  efter: assert _vanta_kh(page, True)
