# Kort granskning session 316

## COMMITS
1ba4f4a feat(session316): planritning med inre linje 0,3 m, rumsnamn och rum pa overvaningen

## FALLNA KOMMANDON
- 2026-10-29T09:18:52Z exit=1 python3 -m pytest tests/test_planritning_rum_316.py -v
- 2026-10-29T09:20:46Z exit=2 grep -l data\\\|\'rum\'\\\|data\\\[\'rum\\\|\'rum\' /Users/max/StartKlart/tests
- 2026-10-29T09:28:43Z exit=1 python3 scripts/e2e_316.py
- 2026-10-29T09:29:48Z exit=1 python3 scripts/e2e_316.py
- 2026-10-29T09:32:27Z exit=1 python3 scripts/e2e_316.py
- 2026-10-29T09:33:58Z exit=1 python3 scripts/e2e_316.py
- 2026-10-29T09:35:46Z exit=1 python3 scripts/e2e_316.py
- 2026-10-29T09:38:52Z exit=2 grep -n fasadritning_niva /Users/max/StartKlart/data/byggr/0117.json /Users/max/StartKlart/data/byggr/0160.json
- 2026-10-29T09:38:56Z exit=1 ls /Users/max/StartKlart/data/byggr/
- 2026-10-29T09:39:44Z exit=1 python3 scripts/e2e_316.py
- 2026-10-29T09:41:38Z exit=1 python3 scripts/e2e_316.py
- 2026-10-29T09:44:54Z exit=1 python3 scripts/e2e_316.py
- 2026-10-29T09:52:52Z exit=1 lsof -i:8000

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_avstand_yttervagg.py (HEAD)
  - gammal: assert r == {'x_cm': 30, 'y_cm': 50, 'nara': True}
  - gammal: assert r == {'x_cm': 20, 'y_cm': 15, 'nara': False}
  + ny: assert r == {'x_cm': 0, 'y_cm': 50, 'nara': True}
- Edit tests/test_steg3_nara_yttervagg.py (HEAD)
  - gammal: assert '30 cm' in v['text'], v
  + ny: assert '0 cm' in v['text'], v
- Write tests/test_planritning_rum_316.py (ny)
- Write tests/test_planritning_rum_ui_316.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ZK — baslinje
## ZL — backend
## ZM — frontend
## ZN — bevis
## ZO — avslut

## FORSLAG
1. **Hook mot direkt API-fastighetssokning utan testfastigheter.csv-rad** (nytta: skydd for persondata; risk: ingen) — `scripts/hooks/sparra_kommando.py` kan blockera Bash-kommandon med `curl .*fastighet/search` eller `playwright.*fill.*#eld-(trakt|block|enhet)` nar fastighet inte matchar en rad i `config/testfastigheter.csv`.
2. **Inre linjen i planritningens legend** (nytta: handlaggaren forstar vad streckade linjen betyder; risk: liten) — lagg till en forklarande text under skalan i PDF:en: `Streckad linje = ytterväggens insida (0,3 m)`.
3. **Rum-pickern mobila layout** (nytta: 390 px kan ha segment-knappar som bryter rad snyggare; risk: liten) — overvanings-pickern delar struktur med rum-pickern; en skarmbild (`steg3_iphone.png`) i 390 px kan verifiera att knapp-raden `Vardagsrum / Kok / Sovrum / Hall / Annat` ryms utan sidledes rullning for bade rum och rum-pa-overvaningen.
