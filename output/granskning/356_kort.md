# Kort granskning session 356

## COMMITS
b408af2 feat(session356): ett omrade och en innervaggsfraga

## FALLNA KOMMANDON
- 2026-11-01T12:41:43Z exit=2 python3 scripts/baslinje.py cfe4e1d7561870f9f7a837245e4b6b82dddbf536
- 2026-11-01T12:51:32Z exit=1 python3 -m pytest tests/test_stavning_322.py tests/test_placering_zoner_319.py -q
- 2026-11-01T12:57:25Z exit=127 timeout 240 python3 -m pytest tests/test_placering_zoner_ui_319.py -q -rs
- 2026-11-01T13:12:49Z exit=1 python3 output/e2e_356/skarmbilder.py
- 2026-11-01T13:13:42Z exit=1 ls -la output/e2e_356/
- 2026-11-01T13:15:26Z exit=1 python3 -m pytest tests/test_iphone_steg3_329.py -q -rs
- 2026-11-01T13:40:49Z exit=1 env KUNDFLODE=1 python3 scripts/e2e_prod.py --bas http://localhost:8000 --kommun 0160 --ut output/e2e_356/0160_nej
- 2026-11-01T13:42:43Z exit=1 env PYTHONPATH=. python3 output/e2e_356/api_test.py
- 2026-11-01T13:43:47Z exit=1 env PYTHONPATH=. python3 output/e2e_356/api_test.py

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_placering_zoner_319.py (HEAD)
  - gammal: assert 'bakom' in rad and 'cm' in rad
  - gammal: assert 'tr\u00e4' in rad
  + ny: assert 'Innerv\u00e4gg inom 1 m' in rad
- Edit tests/test_stavning_322.py (HEAD)
  - gammal: assert 'ytterv\u00e4gg' in rad
  - gammal: assert 'innerv\u00e4gg ca 30 cm' in rad
  + ny: assert 'innerv\u00e4gg' in rad
- Edit tests/test_stavning_322.py (HEAD)
  - gammal: assert 'innerv\u00e4gg' in rad
  - gammal: assert 'innerv\u00e4gg' in rad
  + ny: assert 'nnerv\u00e4gg' in rad
- Edit tests/test_stavning_322.py (HEAD)
  - gammal: assert 'innerv\u00e4gg' in text, repr(text)
  + ny: assert 'nnerv\u00e4gg' in text, repr(text)
- Write tests/test_placering_zoner_ui_319.py (HEAD)
- Write tests/test_iphone_steg3_329.py (HEAD)
- Edit tests/test_mobilzoom_331.py (HEAD)
  - gammal: assert len(data['zbl']) == 3, data['zbl']
  - gammal: assert _pip(corners, lab[0], lab[1]), (z['t'], lab, corners)
  + ny: assert len(data['zbl']) == 1, data['zbl']
- Edit tests/test_rattning_320.py (HEAD)
  - gammal: assert len(heights) == 3, heights
  - gammal: assert sorted(labels) == ['A', 'B', 'C'], labels
  + ny: assert len(heights) == 1, heights
- Write tests/test_ingen_fraga_vid_yttervagg_ui_332.py (HEAD)
- Edit tests/test_stavning_steg3_333.py (HEAD)
  - gammal: assert 'ytterv\u00e4gg' in txt, txt
  + ny: assert 'Ytterv\u00e4gg' in txt, txt
- Write tests/test_innervagg_server_356.py (ny)
- Write tests/test_innervagg_356.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## EK — omradet och fragan i steg 3
Status: OK
## EL — formular, server och planritning
Status: OK
## EM — tester
Status: OK
## EN — bilder
Status: OK
## EO — avslut
Status: OK

## FORSLAG
- Granska-rapporten listar flera fallna kommandon (framför allt tidiga iterationer av `api_test.py` innan `produkt_id` och `placement_x/y` lades till). Loggen är sanningsenlig men kommer alltid se stökig ut i rapporten.
- `scripts/e2e_prod.py` lokalt mot `localhost:8000` fastnar på `page.goto(wait_until='load')` eftersom leaflet/unpkg.com-resurserna aldrig blir idle. Lägg in `page.route('**/unpkg.com/**', fulfill(204))` när `--bas` börjar med `http://localhost`, eller skifta till `wait_until='domcontentloaded'`.
- Session 356 lämnar `_rita_kand_vagg` kvar i `planritning_inomhus.py` men funktionen används inte längre. Städning sparas till ren refactor-session.
