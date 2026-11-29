# Kort granskning session 128

## COMMITS
dc973d9 docs: uppdatera CLAUDE.md och STATUS.md
69cdb72 feat(fixtures+granska+danderyd+pilotklart+kundflode): testfilerna till tests/fixtures/dop_pdfs, SKIPPADE pa sista hela sviten, ej_tillamplig_text for 0162, befintlig fasad for 0160 pilotklart, du-texter via KUNDFLODE=1

## FALLNA KOMMANDON
- 2026-10-12T14:00:58Z exit=1 grep -n -E kunden\|kundens\|fastighets.garen\|mont.ren\|installat.ren\|din mont.r /Users/max/StartKlart/startklart/mejl/
- 2026-10-12T14:03:55Z exit=1 grep -rn kundens anm\\\|Steg f.r steg f.r kunden\\\|Handlingar till kundens /Users/max/StartKlart/tests
- 2026-10-12T14:07:14Z exit=1 python3 -m pytest tests/test_v6_du_texter.py -q
- 2026-10-12T14:07:51Z exit=2 python3 scripts/e2e_prod.py --kommun 0160 --rokkanal befintlig --ut output/e2e_128/0160
- 2026-10-12T14:13:07Z exit=1 diff output/e2e_120/lokalt_0160/resultatsida_text.txt output/e2e_128/montor_0160/resultatsida_text.txt
- 2026-10-12T14:13:16Z exit=2 grep -o rokkanal.\*\[a-z\] output/e2e_120/lokalt_0160/resultatsida_text.txt output/e2e_120/lokalt_0160/falt_steg2.txt
- 2026-10-12T14:13:29Z exit=1 python3 -m pytest tests/ -q
- 2026-10-12T14:21:33Z exit=1 python3 -m pytest tests/test_frontend_eldstad_behavior.py -q
- 2026-10-12T14:23:35Z exit=1 python3 -m pytest tests/ -q
- 2026-10-12T14:31:41Z exit=1 grep -c ANVAND INTE PRODUKTIONS-DB UNDER TESTER logs/k.log

## SVITEN
- 2026-10-12T14:13:29Z  1 skipped (hel svit)
- 2026-10-12T14:23:35Z  1 skipped (hel svit)

## TESTANDRINGAR
- Edit tests/test_granska.py (HEAD)
  + ny: assert 'INGEN HEL SVIT' not in text
- Edit tests/test_pilotklart.py (HEAD)
  - gammal: assert 'befintlig' not in MATRIS['0160']['fasad_rokkanal_typer']
  + ny: assert 'befintlig' in MATRIS[kod]['fasad_rokkanal_typer'], (
- Write tests/test_v6_du_texter.py (ny)
- Edit tests/test_v6_du_texter.py (ny)
  - gammal: assert 'Steg f\u00f6r steg f\u00f6r dig' in js
  + ny: assert 'Steg f\\u00f6r steg f\\u00f6r dig' in js

## BORTTAGNA ELLER SKIPPADE
- bash: bash scripts/k.sh mkdir -p /Users/max/StartKlart/tests/fixtures/dop_pdfs && bash scripts/k.sh bash -c "mv /Users/max/Sta

## STATUS PER BETECKNING
## V1 — BASLINJE
## V2 — fixtures
## V3 — SKIPPADE
## V4 — e-tjänst
## V5 — befintlig
## V6 — texter
## V7 — passed
OK : Parserns nummer matchar registret dar formatet ar giltigt
## V8 — origin

## FORSLAG
- Flakigheten i `test_a7_0115_hacksta_wizard_http200_och_nedladdninglankar` ger falsk FAIL i full svit. Oka vantetiden eller lagg en explicit `page.wait_for_function` pa `#eldp4.active` innan assertionen -- bytet skulle vara en rad i testet men ligger utanfor spec.
- `tests/fixtures/dop_pdfs/` ar gitignorerad men filerna maste finnas pa disk for pytest. Lagg till en `conftest.py`-hook som auto-kor `scripts/hamta_test_dop.py` nar mappen ar tom -- da slipper nya utvecklare manuell halvt-dold forberedelse.
