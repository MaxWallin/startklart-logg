# Kort granskning session 236

## COMMITS
8e5c7cd feat(session236): rivningens karta anvander Lantmateriets ortofoto (OSM borttagen)

## FALLNA KOMMANDON
- 2026-10-21T10:35:20Z exit=2 python3 scripts/baslinje.py
- 2026-10-21T10:35:53Z exit=2 grep -ln L\\.map\\\|L\\.tileLayer\\\|L\\.polygon\\\|tileLayer /Users/max/StartKlart/static/js /Users/max/StartKlart/temp
- 2026-10-21T11:16:32Z exit=1 python3 -m pytest tests/test_rivning_karta_236.py -v
- 2026-10-21T11:17:36Z exit=1 python3 -m pytest tests/test_rivning_karta_236.py -v
- 2026-10-21T11:25:39Z exit=1 ps -eo pid\,etime\,cmd
- 2026-10-21T11:51:41Z exit=1 bash -c ps -p 25487 -o pid\,etime 2\>\&1
- 2026-10-21T11:52:08Z exit=1 python3 -m pytest tests/test_rivning_karta_236.py::test_rivning_kartsteg_laddar_utan_osm -v
- 2026-10-21T11:53:25Z exit=1 python3 -m pytest tests/test_rivning_karta_236.py::test_rivning_kartsteg_laddar_utan_osm -v
- 2026-10-21T12:29:01Z exit=1 bash -c ps -p 29348 -o pid\,etime 2\>\&1

## SVITEN
- 2026-10-21T11:51:40Z  1 skipped (hel svit)
- 2026-10-21T11:51:47Z  1 skipped (hel svit)
- 2026-10-21T11:51:53Z  1 skipped (hel svit)
- 2026-10-21T11:51:59Z  1 skipped (hel svit)
- 2026-10-21T12:29:00Z  2471 passed, 1 skipped, 54 warnings in 1843.11s (0:30:43)

## TESTANDRINGAR
- Write tests/test_rivning_karta_236.py (ny)
- Edit tests/test_rivning_karta_236.py (ny)
  + ny: assert res['polygonFinns'] > 0, 'Inga polygoner ritade'
- Edit tests/test_rivning_karta_236.py (ny)
  - gammal: assert res['karta'], 'Leaflet-containern renderades inte'
  - gammal: assert res['polygonFinns'] > 0, 'Inga polygoner ritade'
  + ny: assert res['rvDataFinns'], 'rvData laddades inte'

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## NI — baslinje och kartläggning
## NJ — byte
## NK — kontroll i webbläsaren
## NL — avslut

## FORSLAG
1. **Byt attefalls `kbInitMap` till samma Lantmäteri-ortofoto** (S, Max avgör): för att helt bli av med OSM i statiska filer och i `tests/conftest.py:40`-undantaget. Återanvänd `_rvHamtaOrtofoto`-mönstret men från `kbData`. Nytta: entydig regel ("ingen OSM i appen"), ingen 404-risk om OSM blockerar. Risk: minimal, byggnadsvalet är enklare i attefall än i rivning.
2. **Dela ut `_rvHamtaOrtofoto` till en modul `static/js/karta_lm.js`** (S, Claude): om kbInitMap ska byggas om också blir det en gemensam funktion `laddaKartaLm(elementId, data)` i stället för två kopior. Nytta: en kodväg för kartbakgrund i hela appen.
3. **Unikt filnamn per fastighet för `/files/_ortofoto.png`** (S, Claude): endpointen skriver i dag till en delad fil — race-läge mellan parallella användare. Byt till `_ortofoto_<kommun_kod>_<trakt>_<block>_<enhet>.png` eller sha256-nycklat. Nytta: pilotstart tål fler samtidiga användare.
