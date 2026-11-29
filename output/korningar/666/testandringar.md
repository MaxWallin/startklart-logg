- tests/test_fasad_nvi3000_408.py:158
  fore: assert 'nvi_fall' in s
  efter: assert 'nvi_fall' in s
- tests/test_befintlig_skorsten_424.py:223
  fore: assert 'Skorstenen uppfyller inte kravet' in norm
  efter: assert varning and 'Skorstenen uppfyller inte kravet' in varning
