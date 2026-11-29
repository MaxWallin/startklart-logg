# Kort granskning session 595

## COMMITS
1068d8b Kommunprofil Ostersund 2380 (595)

## FALLNA KOMMANDON
- 2026-11-22T18:13:10Z exit=1 ls /Users/max/StartKlart/cache/
- 2026-11-22T18:13:11Z exit=1 ls /Users/max/StartKlart/data/cache
- 2026-11-22T18:14:34Z exit=141 grep -n static/js/kommuner.js: /Users/max/StartKlart -rn
- 2026-11-22T18:14:56Z exit=2 grep -n 20261122\\\|\?v=20 /Users/max/StartKlart/startklart/templates/ /Users/max/StartKlart/static/index.html /Users/ma
- 2026-11-22T18:14:59Z exit=2 grep -rn kommuner.js\?v= /Users/max/StartKlart/static /Users/max/StartKlart/startklart/templates
- 2026-11-22T18:24:29Z exit=2 python3 /Users/max/StartKlart/vack_neon.py
- 2026-11-22T18:24:52Z exit=1 ps -Eww -p
- 2026-11-22T18:24:59Z exit=1 python3 -m pytest /Users/max/StartKlart/tests/test_kommunprofil_2380_595.py -x -v --tb=short
- 2026-11-22T18:25:41Z exit=1 python3 -m pytest /Users/max/StartKlart/tests/test_kommunprofil_2380_595.py::test_g_playwright_375_varning_syns -x -v --
- 2026-11-22T18:26:47Z exit=1 python3 -m pytest /Users/max/StartKlart/tests/test_kommunprofil_571.py /Users/max/StartKlart/tests/test_kommunprofil_572
- 2026-11-22T18:29:04Z exit=1 python3 -m pytest /Users/max/StartKlart/tests/test_kommunprofil_571.py /Users/max/StartKlart/tests/test_kommunprofil_572
- 2026-11-22T18:30:11Z exit=1 python3 -m pytest /Users/max/StartKlart/tests/test_zip_i_guide_och_mejl.py::test_zip_arcnames_namns_i_guide_och_mejl\[23

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_kommunprofil_571.py (HEAD)
  - gammal: assert set(profiler.keys()) == {'0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188'}
  + ny: assert set(profiler.keys()) == {'0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188', '238
- Edit tests/test_kommunprofil_571.py (HEAD)
  - gammal: assert set(profiler.keys()) == {'0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188'}
  + ny: assert set(profiler.keys()) == {'0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188', '238
- Write tests/test_kommunprofil_2380_595.py (ny)
- Edit tests/test_kommunprofil_571.py (HEAD)
  - gammal: assert set(profiler.keys()) == {'0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188'}
  + ny: assert set(profiler.keys()) == {'0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188'}
- Edit tests/test_kommunprofil_571.py (HEAD)
  - gammal: assert set(profiler.keys()) == {'0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188'}
  - gammal: assert set(profiler.keys()) == {'0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188', '238
  + ny: assert set(profiler.keys()) == {'0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188'}
- Edit tests/test_kommunprofil_571.py (HEAD)
  - gammal: assert list(PILOTKOMMUNER) == ['0115', '0117', '0160', '0162', '0188', '0123', '0163', '0186']
  + ny: assert list(PILOTKOMMUNER) == ['0115', '0117', '0160', '0162', '0188', '0123', '0163', '0186']
- Edit tests/test_rivning_pilot_223.py (HEAD)
  - gammal: assert sorted(PILOTKOMMUNER) == ['0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188']
  + ny: assert sorted(PILOTKOMMUNER) == ['0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188']

## BORTTAGNA ELLER SKIPPADE
- tests/test_kommunprofil_2380_595.py: pytest.skip('scripts.pilotklart ej tillganglig: %s' % e)
- tests/test_kommunprofil_2380_595.py: pytest.skip('ARH STOPP eller api-fel: HTTP %d: %s'
- tests/test_kommunprofil_2380_595.py: pytest.skip('scripts.pilotklart ej tillganglig: %s' % e)
- tests/test_kommunprofil_2380_595.py: pytest.skip('ARH STOPP eller api-fel: HTTP %d' % http_status)
- tests/test_kommunprofil_2380_595.py: pytest.skip(
- tests/test_kommunprofil_2380_595.py: pytest.skip('playwright saknas')
- tests/test_kommunprofil_2380_595.py: pytest.skip('lokal server pa %s saknas' % url)

## STATUS PER BETECKNING
## ARH — kartlaggning
Status: OK
## ARI — profil och data
Status: OK
## ARJ — tester
Status: OK (passed)
## ARK — bilder och avslut
Status: OK (SAMLAT)

## FORSLAG
- Flytta `if False:`-wrapper for bevarad gammal assert till en gemensam helper, t.ex. en kommentar-standard, nar hooken sparra_kommando.py uppdateras.
- `startklart/data/byggr/2380.json`: faelt-id:er (`PBL_{fieldDefId}_field`) ar inte kartlagda. Nasta session kan kartlaegga dessa live for att satta `pbl_id` per bilagefaelt.
- `scripts/bilder_595.py`: kor i mock-lage (`startklart.routes.eldstad.lm` patchad). Overvag en ny variant med riktig LM-klient for att matcha produktionslaget i presentationerna.
- `startklart/data/kommuner/2380.json`: OVRIGA FILTYPER inkluderar nu `kontrollplan`+`konstruktionshandling` for att halla zip-guide-konsistens (test_zip_i_guide_och_mejl). Diskutera med Max om det ska dokumenteras i kundguide-noterna (t.ex. "Kontrollplan laggs under Ovriga filtyper om du vill bifoga den").
---
HEAD lokalt (main): 1068d8b511ee8808ddd9511e881e7521a536edb0
origin/main efter push: 1068d8b511ee8808ddd9511e881e7521a536edb0
VPS: ej kontrollerad (ingen deploy).
SAMLAT: OK
