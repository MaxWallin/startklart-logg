# Kort granskning session 179

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-17T15:57:45Z exit=1 wc -l /Users/max/StartKlart/startklart/routes/eldstad.py /Users/max/StartKlart/startklart/data/lm_client.py
- 2026-10-17T16:14:18Z exit=127 py-spy dump --pid 18554
- 2026-10-17T16:20:31Z exit=1 python3 -m pytest tests/test_eldstad_wizard.py tests/test_eldstad_bristlista.py tests/test_eldstad_produkt_id.py -q
- 2026-10-17T16:20:51Z exit=1 python3 -m pytest tests/test_eldstad_bristlista.py::test_placement_saknas_ger_400 -q
- 2026-10-17T16:22:18Z exit=1 python3 -m pytest tests/test_eldstad_bristlista.py -q
- 2026-10-17T16:33:22Z exit=1 cat /Users/max/StartKlart/output/e2e_179/jamforelse_zip.txt
- 2026-10-17T16:54:30Z exit=1 lsof -i :8000
- 2026-10-17T16:54:36Z exit=2 python3 /Users/max/StartKlart/scripts/granska.py --session 179
- 2026-10-17T16:54:54Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-17T16:12:11Z  2220 passed, 1 skipped, 54 warnings in 922.68s (0:15:22)
- 2026-10-17T16:14:50Z  2228 passed, 1 skipped, 54 warnings in 1025.44s (0:17:05)
- 2026-10-17T16:15:37Z  2228 passed, 1 skipped, 54 warnings in 1025.44s (0:17:05)
- 2026-10-17T16:45:00Z  2237 passed, 1 skipped, 54 warnings in 1033.13s (0:17:13)
- 2026-10-17T16:51:15Z  2237 passed, 1 skipped, 54 warnings in 1033.13s (0:17:13)

## TESTANDRINGAR
- Write tests/test_cache_fastighet.py (ny)
- Write tests/test_forvarm_179.py (ny)
- Edit tests/test_forvarm_179.py (ny)
  + ny: assert r.status_code == 202

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
(inga)

## FORSLAG
1. Deploya session 178 + 179 tillsammans och mat generate-tiden i produktion
for att bekrafta forvarm-vinsten. Fler mojliga kommuner (0162, 0188) som
stresstest fore pilotstart.
2. Lagg till `fetch_ortofoto`-cache pa disk (TIFF + transform.json per bbox,
TTL 24 h) sa cachen overlever processomstart. Spar `_ortofoto` aven
forsta generate efter deploy. Risk: diskutrymme — en TIFF per fastighet
ar ca 500 kB.
3. Spara forvarms-latensen i `logs/forvarm.log` (timestamp + ms per del) sa
man ser nar forvarm hinner klart innan generate anropas. Risk: extra I/O.
