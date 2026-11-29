- tests/test_visa_hamtade_470.py:67
  fore: assert 'narmaste_bostad_m' in js
  efter: assert 'narmaste_bostad_m' in py
- tests/test_visa_hamtade_470.py:219
  fore: assert s['wrap'] == 'dold', s
  efter: assert s['wrap'] == 'dold', s
- tests/test_fastighetstyp_tilluft_469.py:293
  fore: assert syn == 'dold', 'eld-fastighetstyp-wrap (valjfalt) ska vara dolt: ' + syn
  efter: assert syn == 'dold', 'eld-fastighetstyp-wrap (valjfalt) ska vara dolt: ' + syn
- tests/test_visa_skorsten_472.py:56
  fore: assert 'Ur registret:' in js
  efter: assert 'Ur registret:' not in js
