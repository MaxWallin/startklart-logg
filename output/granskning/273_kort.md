# Kort granskning session 273

## COMMITS
2532c69 feat(session273): mindre komplementbyggnad-symbol + rokror bara nar uppgift saknas + tilluft bort + entreprenor bara foretagsnamn i kundflode

## FALLNA KOMMANDON
- 2026-10-25T06:14:19Z exit=1 ls /Users/max/StartKlart/data/lantmateriet
- 2026-10-25T06:15:04Z exit=1 python3 -c $'\nfrom startklart.api.lantmateriet import LantmaterietAPI\nlm = LantmaterietAPI()\nr = lm.find_fastighet_by
- 2026-10-25T06:20:39Z exit=2 grep -rn tilluftsintag\\\|_AUTO_NEJ\\\|narmaste_bostad /Users/max/StartKlart/startklart/generators /Users/max/StartKlart
- 2026-10-25T06:28:28Z exit=1 python3 -m pytest tests/test_montor_tilluft.py tests/test_frontend_sektioner.py tests/test_kundflode_falt.py tests/test_
- 2026-10-25T07:09:15Z exit=1 python3 -m pytest tests/test_frontend_kontrakt.py::test_alle_eldstad_params_i_js tests/test_pilotklart.py::test_kontroll
- 2026-10-25T07:09:32Z exit=1 python3 -m pytest tests/test_pilotklart.py::test_kontroll_pass_per_kommun\[0160\] -x
- 2026-10-25T07:09:42Z exit=2 grep -n forvantade\\\|falt_id\\\|tilluft /Users/max/StartKlart/startklart/pilotklart.py /Users/max/StartKlart/scripts/pi
- 2026-10-25T07:10:32Z exit=1 python3 -m pytest tests/test_frontend_eldstad_behavior.py::test_seg_rokror_klick_130_sedan_150 tests/test_frontend_eldst
- 2026-10-25T07:12:44Z exit=1 python3 -m pytest tests/test_pilotklart.py tests/test_frontend_kontrakt.py -q
- 2026-10-25T07:47:43Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-25T07:00:45Z  5 skipped (hel svit)
- 2026-10-25T07:09:09Z  5 skipped (hel svit)
- 2026-10-25T07:47:33Z  2633 passed, 5 skipped, 57 warnings in 1838.36s (0:30:38)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Edit tests/test_montor_tilluft.py (HEAD)
  - gammal: assert tilluft[0]['varde'] == 'Ja'
  - gammal: assert tilluft[0]['varde'] == 'Ja, 5 m bort'
- Edit tests/test_montor_tilluft.py (HEAD)
  - gammal: assert resp.status_code == 400
  - gammal: assert 'tilluftsintag' in resp.json().get('detail', '').lower()
  + ny: assert len(tilluft) == 0
- Edit tests/test_frontend_sektioner.py (HEAD)
  - gammal: assert rokkanal_start < tillufts_pos < entrepreneur_start, \
- Edit tests/test_kundflode_installator.py (HEAD)
  - gammal: assert 'Installat\\u00f6r' in js
  - gammal: assert 'Valfritt' in js
  + ny: assert 'eld-montor-kontakt-wrap' in js
- Edit tests/test_kundflode_installator.py (HEAD)
  - gammal: assert 'Fr\u00e5gor? Kontakta Testfirma AB' in t
- Write tests/test_max_justeringar_273.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## TC — baslinje
## TD — mindre symbol for komplementbyggnad
## TE — rokrorsdiameter bara nar uppgift saknas
## TF — tilluftsintag hos grannar bort
## TG — entreprenor bara foretagsnamn
## TH — avslut

## FORSLAG
- Playwright-smoke-test som gar hela eldstad-flodet (start -> steg 3) och verifierar att rokror-rutan visas/doljs enligt reglerna; skulle ha fangat test_seg_rokror_klick_130_sedan_150-regressionen tidigare.
- scripts/pilotklart.py har flera brittle beroenden pa mockade LM-returvarden; dokumentera i docs/ref/ vilken mock-setup som matrikens etjanst_falt_med_id hangar pa, eller flytta till en konfig-fil per kommun.
- Gemensam helper fdAppendMontor(fd, kundflode) sa att eldGenerate och _byggFormData delar logiken for vilka montor-falt som skickas; nu dubbleras if (_KUNDFLODE !== true) pa tva stallen.
