- tests/test_frontend_eldstad_behavior.py:300
  fore: assert _kh_synlig(page), 'KH ska synas: tung + invändig'
  efter: assert _vanta_kh(page, True), 'KH ska synas: tung + invändig'
- tests/test_frontend_eldstad_behavior.py:344
  fore: assert _kh_synlig(page), 'KH ska synas: 450 kg > 400 kg'
  efter: assert _vanta_kh(page, True), 'KH ska synas: 450 kg > 400 kg'
