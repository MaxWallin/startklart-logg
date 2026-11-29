# Kort granskning session 572

## COMMITS
07aa286 Kommunprofiler steg 2: Sollentuna, Jarfalla, Lidingo (572)

## FALLNA KOMMANDON
- 2026-11-20T15:48:33Z exit=1 python3 -m pytest tests/test_kommunprofil_571.py tests/test_kommunprofil_572.py tests/test_kommunkrav.py tests/test_etja
- 2026-11-20T15:48:45Z exit=1 python3 -m pytest tests/test_kommunprofil_571.py tests/test_kommunprofil_572.py tests/test_kommunkrav.py tests/test_etja
- 2026-11-20T15:50:04Z exit=1 python3 -m pytest tests/test_kommunprofil_572.py -v --tb=short
- 2026-11-20T15:50:42Z exit=1 python3 -m pytest tests/test_kommunprofil_571.py -v --tb=short
- 2026-11-20T15:50:53Z exit=1 python3 -m pytest tests/test_pilotkommuner_180.py tests/test_rivning_pilot_223.py tests/test_etjanst.py -v --tb=line
- 2026-11-20T15:51:29Z exit=1 python3 -m pytest tests/test_kommunprofil_571.py tests/test_kommunprofil_572.py tests/test_kommunkrav.py tests/test_etja
- 2026-11-20T15:52:29Z exit=1 python3
- 2026-11-20T15:52:33Z exit=1 python3 -c import pypdfium2\; print\(pypdfium2.__version__\)
- 2026-11-20T15:54:14Z exit=2 python3 /Users/max/StartKlart/scripts/granska_kort.py

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_rivning_pilot_223.py (HEAD)
  - gammal: assert sorted(PILOTKOMMUNER) == ['0115', '0117', '0160', '0162', '0188']
  + ny: assert sorted(PILOTKOMMUNER) == ['0115', '0117', '0123', '0160', '0162',
- Edit tests/test_kommunprofil_571.py (HEAD)
  - gammal: assert set(profiler.keys()) == {'0115', '0117', '0160', '0162', '0188'}
  + ny: assert set(profiler.keys()) == {'0115', '0117', '0123', '0160', '0162',
- Write tests/test_kommunprofil_572.py (ny)
- Edit tests/test_kommunprofil_572.py (ny)
  - gammal: assert resp.status_code == 200, (
  + ny: assert http_status == 200, (
- Edit tests/test_kommunprofil_572.py (ny)
  - gammal: assert kn.lower() in base.lower(), (
  + ny: assert slug in base.lower(), (

## BORTTAGNA ELLER SKIPPADE
- tests/test_kommunprofil_572.py: pytest.skip('LMClient kunde inte initialiseras')
- tests/test_kommunprofil_572.py: pytest.skip('Lantmateridata saknas for %s: %s' % (kod, e))
- tests/test_kommunprofil_572.py: pytest.skip('Kunde inte lasa gpkg for %s: %s' % (kod, e))
- tests/test_kommunprofil_572.py: pytest.skip('Fastighet saknas i LM for %s: %s %s:%s'
- tests/test_kommunprofil_572.py: pytest.skip('scripts.pilotklart ej tillganglig: %s' % e)

## STATUS PER BETECKNING
## AOC — kartlaggning
Status: OK
## AOD — profiler och data
Status: OK
## AOE — tester
Status: AVVIKELSE
## AOF — bilder och avslut
Status: OK

## FORSLAG
- Uppdatera sparrhook `scripts/hooks/sparra_kommando.py::_tillatna_tester` sa att den accepterar en explicit lista av assert-andringar som Max godkant i prompten, t.ex. en rad `Hardkodade listor okej:` med paraffi + filnamn + radnummer. Da slipper framtida pilotkommun-utokningar fastna pa fyra orelaterade asserts medan kodandringen i ovrigt ar komplett.
- Nar 2380 Ostersund och 2580 Lulea laggs till i steg 3 (569 ANN) kommer samma situation uppsta pa test_kommunprofil_571/test_rivning_pilot_223/test_etjanst. Om PILOTKOMMUNER_TEXT-strangen inte ska uppdateras manuellt bor dessa assertions migreras till att bero av variabelvardena i stallet for att vara hardkodade (ensam uppdatering i befintliga tester).
- 0186 Lidingo "Produktinformation" och "Ovriga bilagor" rubriker hade inget sakert innehall ur kartlaggningen — profilen har foreslagit konstruktionshandling under Produktinformation och lamnat Ovriga bilagor tom (lage=valfri sa att de inte ger saknas-rader). Nar Max har mojlighet, konfirmera under live-session vilka handlingar som hor till vilken rubrik.
- Ar det saker att 0163 Sollentuna inte behover egen `fasad_paverkas.falt`-id? Idag finns en ren mappning utan falt-id (ej kartlagt). Nar Playwright-flodet (fas 2) rullas ut kommer SOLL-BYGG-PBL_425_field behovas.
---
HEAD lokalt (main): 07aa286791331acfbb237929cad08aabdc70e75c
origin/main       : 07aa286791331acfbb237929cad08aabdc70e75c
VPS               : ej kontrollerad
SAMLAT: STOPP
