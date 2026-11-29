# Kort granskning session 596

## COMMITS
54b60f7 Kommunprofil Lulea 2580 (596)

## FALLNA KOMMANDON
- 2026-11-22T19:27:33Z exit=2 grep -rn 2380 /Users/max/StartKlart/web/ /Users/max/StartKlart/static/
- 2026-11-22T19:46:39Z exit=1 python3 -m pytest tests/test_kommunprofil_571.py tests/test_kommunprofil_2380_595.py tests/test_officiellt_namn_595b.py 

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_rivning_pilot_223.py (HEAD)
  - gammal: assert sorted(PILOTKOMMUNER) == ['0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188', '23
  + ny: assert sorted(PILOTKOMMUNER) == ['0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188', '23
- Edit tests/test_rivning_pilot_223.py (HEAD)
  - gammal: assert sorted(PILOTKOMMUNER) == ['0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188', '23
  + ny: assert sorted(PILOTKOMMUNER) == ['0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188', '23
- Edit tests/test_kommunprofil_571.py (HEAD)
  - gammal: assert set(profiler.keys()) == {'0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188', '238
  + ny: assert set(profiler.keys()) == {'0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188', '238
- Edit tests/test_kommunprofil_571.py (HEAD)
  - gammal: assert list(PILOTKOMMUNER) == ['0115', '0117', '0160', '0162', '0188', '0123', '0163', '0186', '2380
  + ny: assert list(PILOTKOMMUNER) == ['0115', '0117', '0160', '0162', '0188', '0123', '0163', '0186', '2380
- Write tests/test_kommunprofil_2580_596.py (ny)
- Edit tests/test_kommunprofil_2580_596.py (ny)
  - gammal: assert meta.get('skala_blad1') == 100 or 100 in (
  + ny: assert meta.get('skala_blad_1') == 100, (
- Edit tests/test_kommunprofil_2580_596.py (ny)
  - gammal: assert meta.get('skala_blad1') in (50, 100), meta
  + ny: assert meta.get('skala_blad_1') in (50, 100), meta

## BORTTAGNA ELLER SKIPPADE
- tests/test_kommunprofil_2580_596.py: pytest.skip('scripts.pilotklart ej tillganglig: %s' % e)
- tests/test_kommunprofil_2580_596.py: pytest.skip('ARL STOPP eller api-fel: HTTP %d: %s'

## STATUS PER BETECKNING
## ARL — kartlaggning
Status: OK. Nyckelord: kartlaggning_2580.
## ARM — profil och data
Status: OK. Nyckelord: fasad_skala.
## ARN — tester
Status: OK. Nyckelord: passed.
## ARO — bilder och avslut
Status: OK. Nyckelord: SAMLAT.

## FORSLAG
- Flytta kontrollplan-genereringen bakom en kommunspecifik gate: 2580 ber inte om kontrollplan i e-tjansten (`Ingen kontrollplan`), men StartKlart genererar den alltid och lagger den som `5_Kontrollplan.pdf` via fallback i `_plan_zip_entries`. Det ar harmlost, men den syns inte i Luleås kundguide och kan forvirra kunden. Enklast: profil-faltet `genererar_kontrollplan=false`.
- `_plan_zip_entries` fallback-loopen ar en risk for nya kommuner — den stoppar in alla StartKlart-genererade filer i zip:en aven nar kommunens profil inte har falt for dem. Overvag att endast falla tillbaka vid explicit "ovriga"-falt eller logga en varning.
- `_fasad_krav`-gaten pa uppladdade fasadfiler var en bug (eldstad.py rad 1098). Den slangde uppladdad fasad for kommuner dar fasadritning ar `valfri`. Fixen ingar i 596 men bor regressionstestas i 597.
- Luleås officiella sida heter `www.lulea.se/eldstad`. Spara URL:en i profilen/byggr._meta ar sjalvservice.lulea.se/eldstad (kort form fran kartlaggningen); long form `/oversikt/overview/2625` ar sparad separat for Playwright. Prova i manuell BankID-session i nasta runda for att verifiera stabila falt-id:n.
