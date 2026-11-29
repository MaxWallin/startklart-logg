- tests/test_visa_skorsten_472.py:246
  fore: assert 'Krav (BFS 2024:7 4 kap. 16 \\u00a7): minst ' in js
  efter: assert t['bfs_krav_befintlig'] and 'Krav (BFS 2024:7 4 kap. 16 \u00a7): minst ' in t['bfs_krav_befintlig']
