- tests/test_skordare_621.py:494
  fore: self.assertEqual(pdf_count, 1)
  efter: self.assertTrue(any(r.get('url', '').endswith('Kontrollplan.pdf')
