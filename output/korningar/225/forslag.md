Lagg till scripts/kor_svit.py som pre-importerar playwright.sync_api + startklart.db + startklart.storage + startklart.dop.parser innan pytest.main() — upprepat fran session 223.
test_stada_modellnamn.py:18 och test_skapa_permeter_rader.py:20 anvander sys.modules.setdefault('startklart.db', _dummy_db) — flytta till pytest-fixture sa sys.modules inte poisonas.
Stada scripts/kontroll_rokror_213.py — osparad sedan session 213 (upprepat fran session 222-224).
