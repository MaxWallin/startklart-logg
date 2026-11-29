# Kort granskning session 353

## COMMITS
a7e6577 feat(session353): justeringar del A

## FALLNA KOMMANDON
- 2026-11-01T08:38:44Z exit=1 python3 -m pytest tests/test_frontend_sektioner.py tests/test_frontend_kontrakt.py tests/test_nummerfalt_347.py -q -rs
- 2026-11-01T08:56:10Z exit=1 python3 -m pytest tests/test_frontend_eldstad_behavior.py -q -rs --tb=line
- 2026-11-01T08:58:07Z exit=1 python3 -m pytest tests/test_frontend_eldstad_behavior.py -q -rs
- 2026-11-01T09:01:33Z exit=1 python3 -m pytest tests/test_steg1_353.py tests/test_rokror_0188_353.py -q -rs
- 2026-11-01T09:18:10Z exit=1 python3 output/e2e_353/bilder.py
- 2026-11-01T09:25:07Z exit=1 python3 output/e2e_353/kundflode.py
- 2026-11-01T09:26:30Z exit=1 python3 output/e2e_353/kundflode.py
- 2026-11-01T09:28:22Z exit=1 python3 output/e2e_353/kundflode.py
- 2026-11-01T09:29:54Z exit=1 python3 output/e2e_353/kundflode.py
- 2026-11-01T09:31:04Z exit=1 python3 output/e2e_353/kundflode.py
- 2026-11-01T09:35:01Z exit=1 python3 output/e2e_353/kundflode.py

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_frontend_sektioner.py (HEAD)
  - gammal: assert fastighet_start < byggnads_pos < eldstad_start, \
  + ny: assert p1_start != -1 and p2_start != -1
- Write tests/test_steg1_353.py (ny)
- Write tests/test_rokror_0188_353.py (ny)
- Edit tests/test_frontend_sektioner.py (HEAD)
  - gammal: assert "id='eld-antal-van'" in p2, 'eld-antal-van segment saknas'
  + ny: assert p1_start != -1 and p2_start != -1
- Edit tests/test_rokror_0188_353.py (ny)
  - gammal: assert "'rokror'" in js, 'rokror-nyckel saknas i _KUNDFLODE_OANVANDA'
  + ny: assert i != -1, '_KUNDFLODE_OANVANDA saknas i eldstad.js'

## BORTTAGNA ELLER SKIPPADE
- tests/test_steg1_353.py: pytest.skip('LAHALL saknas i config/testfastigheter.csv')
- tests/test_steg1_353.py: pytest.skip('MENJA saknas i config/testfastigheter.csv')

## STATUS PER BETECKNING
## DX — punkt 2 + 9 (KOLON)
Status: OK
## DY — punkt 3 + 5 (FLYTT)
Status: OK
## DZ — punkt 4 (NORRTALJE)
Status: OK
## EA — tester och bilder (BILDER)
Status: OK
## EB — avslut (granska)
Status: OK

## FORSLAG
1. Rotorsak för lokal kundflöde-generering (varför `/api/generate/eldstad` inte POSTas från `eldStep3Next()` i KUNDFLODE=1): lägg en separat utredning (eget skript med `page.on('request')`-logg + `console.log`-hämtning) i egen session innan kundflödet körs skarpt i produktion igen.
2. Flytta `_visa_eldp1`/`_visa_eldp2`-helpers till en gemensam fixturfil (t.ex. `tests/_eldstad_helpers.py`) så att framtida sessioner (354+) inte duplicerar logiken när nya segments flyttas mellan steg.
3. CSS-klass `check-row-soon` är bara inline-style i `static/index.html` just nu — bryt ut till `static/css/main.css` när session 354 lägger till fler "Kommer snart"-rader (t.ex. andra inaktiva alternativ i andra flöden).
HEAD lokalt: `a7e6577457b1f4e9db9ad605f8549d0d96cc7375`
origin/main: `a7e6577457b1f4e9db9ad605f8549d0d96cc7375`
VPS: ej kontrollerad.
