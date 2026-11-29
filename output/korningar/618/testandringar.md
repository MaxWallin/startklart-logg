- tests/test_kommunprofil_2380_595.py:160
  fore: assert any('n\u00e5r skorstenen inte upp till nock' in w for w in warnings)
  efter: assert any('Kommunen kan beg\u00e4ra komplettering' in w
- tests/test_entreprenor_bara_namn_591.py:53
  fore: assert '?v=20261123b' in HTML
  efter: assert '?v=20261123c' in HTML
